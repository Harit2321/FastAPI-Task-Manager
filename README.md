# ToDo FastAPI Application

A modern, RESTful API for managing tasks built with FastAPI, SQLAlchemy, and PostgreSQL.

## Features

- ✅ Create, read, update, and delete tasks
- ✅ Task status tracking (completed/incomplete)
- ✅ PostgreSQL database integration
- ✅ Automatic API documentation with Swagger UI
- ✅ Type-safe request/response validation with Pydantic
- ✅ RESTful API design

## Tech Stack

- **FastAPI** - Modern, fast web framework for building APIs
- **SQLAlchemy** - SQL toolkit and ORM
- **PostgreSQL** - Relational database
- **Pydantic** - Data validation using Python type annotations
- **Uvicorn** - ASGI server for running FastAPI applications
- **psycopg2-binary** - PostgreSQL adapter for Python

## Prerequisites

Before you begin, ensure you have the following installed:

- Python 3.7 or higher
- PostgreSQL database server
- pip (Python package installer)

## Installation

1. **Clone the repository**
   ```bash
   git clone <your-repository-url>
   cd TSC
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Database Setup

1. **Create a PostgreSQL database**
   ```sql
   CREATE DATABASE todoapp;
   ```

2. **Update database connection**
   
   Edit `database.py` and update the database URL with your credentials:
   ```python
   db_url = "postgresql://username:password@localhost/todoapp"
   ```

   Default configuration:
   - Host: localhost
   - Database: todoapp
   - Username: postgres
   - Password: strix

## Running the Application

1. **Start the FastAPI server**
   ```bash
   uvicorn main:app --reload
   ```

2. **Access the API**
   - API Base URL: `http://localhost:8000`
   - Interactive API Documentation (Swagger UI): `http://localhost:8000/docs`
   - Alternative API Documentation (ReDoc): `http://localhost:8000/redoc`

## API Endpoints

### Base Endpoint
- **GET** `/` - Welcome message

### Task Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/tasks` | Get all tasks |
| GET | `/tasks/{task_id}` | Get a specific task by ID |
| POST | `/tasks` | Create a new task |
| PUT | `/tasks/{task_id}` | Update an existing task |
| DELETE | `/tasks/{task_id}` | Delete a task |

### Request/Response Examples

**Create a Task (POST /tasks)**
```json
{
  "name": "Complete project documentation",
  "status": false
}
```

**Update a Task (PUT /tasks/{task_id})**
```json
{
  "name": "Complete project documentation",
  "status": true
}
```

**Task Response**
```json
{
  "id": 1,
  "name": "Complete project documentation",
  "status": false
}
```

## Project Structure

```
TSC/
├── main.py              # FastAPI application and route handlers
├── database.py          # Database connection and session configuration
├── database_models.py   # SQLAlchemy database models
├── models.py            # Pydantic models for request/response validation
├── requirements.txt     # Project dependencies
└── README.md           # Project documentation
```

## Usage Examples

### Using cURL

**Get all tasks**
```bash
curl http://localhost:8000/tasks
```

**Get a specific task**
```bash
curl http://localhost:8000/tasks/1
```

**Create a new task**
```bash
curl -X POST "http://localhost:8000/tasks" \
     -H "Content-Type: application/json" \
     -d '{"name": "New Task", "status": false}'
```

**Update a task**
```bash
curl -X PUT "http://localhost:8000/tasks/1" \
     -H "Content-Type: application/json" \
     -d '{"name": "Updated Task", "status": true}'
```

**Delete a task**
```bash
curl -X DELETE "http://localhost:8000/tasks/1"
```

### Using Python Requests

```python
import requests

# Get all tasks
response = requests.get("http://localhost:8000/tasks")
tasks = response.json()

# Create a new task
new_task = {"name": "Learn FastAPI", "status": False}
response = requests.post("http://localhost:8000/tasks", json=new_task)

# Update a task
updated_task = {"name": "Learn FastAPI", "status": True}
response = requests.put("http://localhost:8000/tasks/1", json=updated_task)

# Delete a task
response = requests.delete("http://localhost:8000/tasks/1")
```

## Database Initialization

The application automatically initializes the database with sample tasks on startup. The `init_db()` function creates 5 sample tasks if they don't already exist in the database.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the [MIT License](LICENSE).

## Author

Created as part of the TSC project.

---

For more information about FastAPI, visit the [official documentation](https://fastapi.tiangolo.com/).
