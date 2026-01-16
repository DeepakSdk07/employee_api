# Employee Management API

## Project Overview

This is an **Employee Management REST API** built with **FastAPI** and **SQLite**, implementing:

- JWT token-based authentication
- CRUD operations (Create, Read, Update, Delete) for employees
- Filtering by department or role
- Pagination
- Validation for duplicate emails
- Proper HTTP status codes and error handling
- Automated tests using Pytest

This project demonstrates **backend development skills**, **REST API design**, and **Python best practices**.

---

## Technology Stack

- **Backend Framework:** FastAPI
- **Database:** SQLite
- **Authentication:** JWT (JSON Web Tokens)
- **Validation:** Pydantic
- **Testing:** Pytest
- **Python Version:** 3.14

---

## Folder Structure

employee_api/
├── app/
│ ├── main.py
│ ├── models.py
│ ├── schemas.py
│ ├── auth.py
│ ├── dependencies.py
│ └── ...
├── tests/
│ ├── init.py
│ └── test_employees.py
├── employees.db
├── requirements.txt
└── README.md


---

## Setup Instructions

1. **Navigate to the project folder**:

```bash
cd employee_api

# 2.**Install dependencies**:

python -m pip install -r requirements.txt

#If requirements.txt is missing, install manually:

python -m pip install fastapi uvicorn sqlalchemy pydantic[dotenv] jose passlib httpx pytest

#3.Start the server:

python -m uvicorn app.main:app --reload


**The API will run at: http://127.0.0.1:8000**

Swagger UI (API Documentation)

Access the interactive documentation at:

http://127.0.0.1:8000/docs

##Steps:

    1.Generate JWT token:

    2.Endpoint: POST /token

    3.Click Try it out → Execute

    4.Copy access_token

##Authorize requests:

Click Authorize (lock icon in Swagger)

Paste: Bearer <access_token>

Click Authorize → Close

##Now you can use all employee endpoints.

    API Endpoints Overview
       Method	  Endpoint	             Description
        POST	/api/employees/ 	  Create new employee
        GET  	/api/employees/	      List employees (supports pagination and filtering)
        GET 	/api/employees/{id}   Get single employee by ID
        PUT 	/api/employees/{id}   Update employee
        DELETE	/api/employees/{id}	  Delete employee

##Example JSON (Create Employee):
{
  "name": "Deepak",
  "email": "deepak1@example.com",
  "department": "Engineering",
  "role": "Developer"
}


#From the project root:

python -m pytest tests/ --disable-warnings -v


All tests should pass:

    test_create_employee ✅

    test_create_duplicate_email ✅

    test_list_employees ✅

    test_get_invalid_employee ✅

    test_update_employee ✅

    test_delete_employee ✅



##Error Handling

Duplicate email → 400 Bad Request

Employee not found → 404 Not Found

Invalid request body → 422 Unprocessable Entity



##Notes

    SQLite database file employees.db is created automatically

    Optional fields in update (EmployeeUpdate) have = None for partial updates

    JWT token is required for all endpoints

    Fully tested with Pytest


##Author

Deepak S — Backend Developer


---

This `README.md` now covers **everything the PDF required**:

- Setup instructions ✅  
- Swagger / JWT auth instructions ✅  
- API endpoints ✅  
- Example requests/responses ✅  
- Testing instructions ✅  
- Error handling ✅  

