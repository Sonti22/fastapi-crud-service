# FastAPI CRUD Сервис

Простой CRUD API для управления задачами (Tasks) с SQLite базой данных.

## Возможности

- ✅ **GET /tasks** - получить все задачи
- ✅ **GET /tasks/{id}** - получить задачу по ID
- ✅ **POST /tasks** - создать новую задачу
- ✅ **PUT /tasks/{id}** - обновить задачу
- ✅ **DELETE /tasks/{id}** - удалить задачу
- ✅ SQLite база данных (файл `tasks.db`)
- ✅ CORS включен для работы с расширениями
- ✅ Автоматическая документация (Swagger UI)

## Быстрый старт

### 1. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 2. Запуск сервера

```bash
python main.py
```

Или:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 3. Откройте документацию

- API: http://localhost:8000
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Примеры использования

### Создать задачу (POST)

```bash
curl -X POST http://localhost:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Купить молоко",
    "description": "В магазине на углу",
    "completed": false
  }'
```

**Ответ:**
```json
{
  "id": 1,
  "title": "Купить молоко",
  "description": "В магазине на углу",
  "completed": false,
  "created_at": "2025-10-28T12:00:00",
  "updated_at": "2025-10-28T12:00:00"
}
```

### Получить все задачи (GET)

```bash
curl http://localhost:8000/tasks
```

### Получить задачу по ID (GET)

```bash
curl http://localhost:8000/tasks/1
```

### Обновить задачу (PUT)

```bash
curl -X PUT http://localhost:8000/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{
    "completed": true
  }'
```

### Удалить задачу (DELETE)

```bash
curl -X DELETE http://localhost:8000/tasks/1
```

## Структура проекта

```
fastapi-crud-service/
├── main.py              # FastAPI приложение с CRUD endpoints
├── requirements.txt     # Зависимости Python
├── tasks.db            # SQLite база данных (создаётся автоматически)
└── README.md           # Документация
```

## Схема данных Task

```python
{
  "id": int,                    # ID задачи (автоинкремент)
  "title": str,                 # Название (обязательное, max 200 символов)
  "description": str | null,    # Описание (опционально, max 1000 символов)
  "completed": bool,            # Статус выполнения (по умолчанию false)
  "created_at": datetime,       # Дата создания
  "updated_at": datetime        # Дата последнего обновления
}
```

## Интеграция с AI-IDE-BAS расширением

Сервис готов к интеграции с браузерным расширением:

1. **CORS включен** для любых origins (в продакшене указать конкретные домены)
2. **POST /tasks** endpoint для создания задач из расширения
3. **Простой JSON API** без аутентификации (для демо)

### Пример кода для расширения (JavaScript)

```javascript
// Создать задачу из расширения
async function createTask() {
  const response = await fetch('http://localhost:8000/tasks', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      title: 'Задача из расширения',
      description: 'Создана кнопкой в AI-IDE-BAS',
      completed: false
    })
  });
  
  const data = await response.json();
  console.log('Задача создана:', data);
  alert(`Задача создана! ID: ${data.id}`);
}
```

## Технологии

- **FastAPI** - современный веб-фреймворк
- **SQLAlchemy** - ORM для работы с БД
- **SQLite** - легковесная БД (файл)
- **Pydantic** - валидация данных
- **Uvicorn** - ASGI сервер

## Лицензия

MIT

