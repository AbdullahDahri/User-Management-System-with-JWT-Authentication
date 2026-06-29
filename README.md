# JWT Authentication API with FastAPI

## Overview

This project is a RESTful authentication API developed using FastAPI. It implements secure user authentication through JSON Web Tokens (JWT), password hashing with bcrypt, and complete user management using SQLAlchemy and MySQL.

The project follows standard REST API practices and demonstrates authentication, authorization, database integration, and secure password management.

## Features

- User registration
- User authentication using JWT
- Password hashing with bcrypt
- Protected routes using Bearer Token authentication
- Complete CRUD operations for users
- Duplicate email validation
- Secure password storage
- MySQL database integration
- SQLAlchemy ORM
- Request validation using Pydantic

## Technology Stack

- Python
- FastAPI
- SQLAlchemy
- MySQL
- PyMySQL
- python-jose
- Passlib (bcrypt)
- Pydantic
- Uvicorn

## Project Structure

```
.
├── main.py
├── database.py
├── models.py
├── schemas.py
├── token.py
├── utils.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/<username>/<repository>.git
```

Navigate to the project directory:

```bash
cd <repository>
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment.

macOS/Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```
## Database Configuration

Configure the database connection in `database.py`.

Example:

```python
DATABASE_URL = "mysql+pymysql://username:password@localhost/UserManagementSystem"
```

Create the database before running the application.


## Running the Application

Start the development server:

```bash
uvicorn main:app --reload
```

The application will be available at:

```
http://127.0.0.1:8000
```

Interactive API documentation:

```
http://127.0.0.1:8000/docs
```

Alternative API documentation:

```
http://127.0.0.1:8000/redoc
```
## API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/` | Home endpoint |
| POST | `/users` | Register a new user |
| GET | `/user` | Retrieve all users |
| GET | `/user/{id}` | Retrieve a user by ID |
| PUT | `/users/{id}` | Replace user information |
| PATCH | `/users/{id}` | Update selected user fields |
| DELETE | `/users/{id}` | Delete a user |
| POST | `/login` | Authenticate a user and generate a JWT |
| GET | `/profile` | Access a protected endpoint |

## Authentication

After successful authentication, the API returns a JWT access token.

Include the token in the `Authorization` header when accessing protected endpoints.

```
Authorization: Bearer <access_token>
```

## Security

- Passwords are securely hashed using bcrypt.
- Authentication is implemented using JWT.
- Protected routes require a valid access token.
- Password hashes are never returned in API responses.
- Duplicate email registration is prevented.

## Testing

The API was tested using:

- Swagger UI
- Postman

The following functionality has been verified:

- User registration
- User authentication
- Password hashing
- JWT generation and validation
- Protected routes
- CRUD operations
- Duplicate email handling
- Error handling

## Learning Outcomes

This project demonstrates practical experience with:

- REST API development
- FastAPI
- SQLAlchemy ORM
- JWT authentication
- Password hashing
- Dependency Injection
- Request validation
- MySQL integration
- API testing
- Exception handling
- 
## Author

**Abdullah Dahri**

Software Engineering Student

GitHub: https://github.com/<your-github-username>
