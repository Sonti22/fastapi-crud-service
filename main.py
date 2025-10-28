"""
FastAPI CRUD сервис для управления задачами (Tasks).

Endpoints:
    GET /tasks - получить все задачи
    GET /tasks/{id} - получить задачу по ID
    POST /tasks - создать новую задачу
    PUT /tasks/{id} - обновить задачу
    DELETE /tasks/{id} - удалить задачу
"""

from typing import List, Optional
from datetime import datetime

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, Column, Integer, String, Boolean, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session

# ============ Конфигурация БД ============
DATABASE_URL = "sqlite:///./tasks.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


# ============ ORM Модель ============
class TaskDB(Base):
    """Модель задачи в БД."""
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(String(1000), nullable=True)
    completed = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


# Создать таблицы
Base.metadata.create_all(bind=engine)


# ============ Pydantic Схемы ============
class TaskCreate(BaseModel):
    """Схема для создания задачи."""
    title: str = Field(..., min_length=1, max_length=200, description="Название задачи")
    description: Optional[str] = Field(None, max_length=1000, description="Описание задачи")
    completed: bool = Field(default=False, description="Статус выполнения")


class TaskUpdate(BaseModel):
    """Схема для обновления задачи."""
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=1000)
    completed: Optional[bool] = None


class TaskResponse(BaseModel):
    """Схема ответа с задачей."""
    id: int
    title: str
    description: Optional[str]
    completed: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# ============ Dependency для получения БД сессии ============
def get_db():
    """Получить сессию БД."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ============ FastAPI приложение ============
app = FastAPI(
    title="Tasks CRUD API",
    description="Простой CRUD API для управления задачами",
    version="1.0.0"
)

# CORS для работы с расширением
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # В продакшене указать конкретные домены
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============ CRUD Endpoints ============

@app.get("/", tags=["Root"])
def read_root():
    """Главная страница API."""
    return {
        "message": "Tasks CRUD API",
        "endpoints": {
            "GET /tasks": "Получить все задачи",
            "GET /tasks/{id}": "Получить задачу по ID",
            "POST /tasks": "Создать задачу",
            "PUT /tasks/{id}": "Обновить задачу",
            "DELETE /tasks/{id}": "Удалить задачу"
        },
        "docs": "/docs"
    }


@app.get("/tasks", response_model=List[TaskResponse], tags=["Tasks"])
def get_all_tasks(db: Session = Depends(get_db)):
    """Получить все задачи."""
    tasks = db.query(TaskDB).all()
    return tasks


@app.get("/tasks/{task_id}", response_model=TaskResponse, tags=["Tasks"])
def get_task(task_id: int, db: Session = Depends(get_db)):
    """Получить задачу по ID."""
    task = db.query(TaskDB).filter(TaskDB.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail=f"Задача с ID {task_id} не найдена")
    return task


@app.post("/tasks", response_model=TaskResponse, status_code=201, tags=["Tasks"])
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    """Создать новую задачу."""
    db_task = TaskDB(
        title=task.title,
        description=task.description,
        completed=task.completed
    )
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task


@app.put("/tasks/{task_id}", response_model=TaskResponse, tags=["Tasks"])
def update_task(task_id: int, task: TaskUpdate, db: Session = Depends(get_db)):
    """Обновить задачу."""
    db_task = db.query(TaskDB).filter(TaskDB.id == task_id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail=f"Задача с ID {task_id} не найдена")
    
    # Обновить только переданные поля
    if task.title is not None:
        db_task.title = task.title
    if task.description is not None:
        db_task.description = task.description
    if task.completed is not None:
        db_task.completed = task.completed
    
    db_task.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(db_task)
    return db_task


@app.delete("/tasks/{task_id}", tags=["Tasks"])
def delete_task(task_id: int, db: Session = Depends(get_db)):
    """Удалить задачу."""
    db_task = db.query(TaskDB).filter(TaskDB.id == task_id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail=f"Задача с ID {task_id} не найдена")
    
    db.delete(db_task)
    db.commit()
    return {"message": f"Задача {task_id} успешно удалена", "deleted_id": task_id}


# ============ Запуск ============
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

