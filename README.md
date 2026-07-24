# User Management System

A simple User Management System built using Python, Streamlit, and MySQL.  
The application demonstrates CRUD operations, user authentication, input validation, password hashing, database connectivity, and session management.

## Features

- User Signup
- User Login
- Username uniqueness validation
- Strong password validation
- Secure password hashing using bcrypt
- Update username and password
- Delete user account with confirmation
- Logout functionality
- Streamlit session management
- MySQL database integration
- Environment variable configuration using `.env`
- Error handling

## CRUD Operations

| Operation | Functionality |
|-----------|---------------|
| CREATE | Register a new user |
| READ | Retrieve user data for authentication |
| UPDATE | Update username and password |
| DELETE | Delete user account |

## Technologies Used

- Python
- Streamlit
- MySQL
- MySQL Connector for Python
- bcrypt
- python-dotenv

## Project Structure

```text
User Management System/
│
├── app.py
├── database.py
├── crud.py
├── validation.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
└── .env
```

> `.env` contains database credentials and should not be committed to GitHub.

## File Description

### `app.py`

Main Streamlit application responsible for:

- Signup interface
- Login interface
- Welcome page
- Update account interface
- Delete account interface
- Logout
- Session management

### `database.py`

Creates and manages the connection between Python and the MySQL database.

### `crud.py`

Contains database operations such as:

- `create_user()`
- `username_exists()`
- `login_user()`
- `update_user()`
- `delete_user()`

### `validation.py`

Contains validation logic for:

- Username length
- Password strength
- Password confirmation

## Database

Database name:

```sql
user_management_db
```

Users table:

```sql
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL
);
```

Passwords are not stored as plain text. They are hashed using `bcrypt` before being stored in MySQL.

## Password Requirements

A password must contain:

- Minimum 8 characters
- At least one uppercase letter
- At least one lowercase letter
- At least one digit
- At least one special character

## Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd "User Management System"
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Environment Configuration

Create a `.env` file in the project root.

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=user_management_db
```

Never commit your actual `.env` file to GitHub.

## Run the Application

Make sure MySQL is running and then execute:

```bash
streamlit run app.py
```

The application will normally be available at:

```text
http://localhost:8501
```

## Application Flow

```text
Signup
   ↓
Input Validation
   ↓
Password Hashing
   ↓
Store User in MySQL
   ↓
Login
   ↓
Credential Verification
   ↓
Welcome Page
   ↓
Update Account / Delete Account / Logout
```

## Security Features

- Parameterized SQL queries
- bcrypt password hashing
- Password strength validation
- Unique username validation
- Database credentials stored using environment variables
- `.env` excluded using `.gitignore`

## Learning Outcomes

This project demonstrates practical implementation of:

- Python application development
- Streamlit UI development
- MySQL database connectivity
- CRUD operations
- User authentication
- Password security
- Input validation
- Session management
- Environment variable management
- Error handling

## Author

**Digambar Dharak**
Junior Data Analyst | Junior Data Science | Python | Software Development | PowerBi | SQL | Excel |

##Linkedin Profile:-  www.linkedin.com/in/digambardharak

## Project Type

Simple python project for practice:-  User Management System
