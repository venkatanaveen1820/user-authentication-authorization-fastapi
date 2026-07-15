# User Authentication & Authorization using FastAPI

## Overview

This project is a RESTful API built using FastAPI that provides secure user authentication and user-specific task management using JWT Authentication.

## Features

### Authentication
- User Registration
- User Login
- Password Hashing (bcrypt)
- JWT Authentication
- Protected Routes
- Current User API

### Task Management
- Create Task
- Get All User Tasks
- Get Task by ID
- Update Task
- Delete Task

## Tech Stack

- FastAPI
- SQLite
- SQLAlchemy
- Pydantic
- Passlib (bcrypt)
- Python-JOSE (JWT)
- Uvicorn

## Project Structure

```text
app/
├── auth.py
├── crud.py
├── database.py
├── dependencies.py
├── main.py
├── models.py
├── oauth2.py
├── schemas.py
└── utils.py
```

## Installation

```bash
git clone <repository-url>
cd user-authentication-authorization-fastapi

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
```

## Run the Project

```bash
uvicorn app.main:app --reload
```

## Swagger Documentation

```
http://127.0.0.1:8000/docs
```

## Authentication Flow

1. Register a new user.
2. Login to receive a JWT access token.
3. Use the Authorize button in Swagger.
4. Access protected task endpoints.

## API Endpoints

### Authentication

- POST `/auth/signup`
- POST `/auth/login`
- GET `/auth/me`

### Tasks

- POST `/tasks`
- GET `/tasks`
- GET `/tasks/{task_id}`
- PUT `/tasks/{task_id}`
- DELETE `/tasks/{task_id}`

## Author

Venkata Naveen Guruvugari