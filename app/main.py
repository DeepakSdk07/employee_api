from fastapi import FastAPI, Depends, status
from sqlalchemy.orm import Session
from typing import List, Optional
from fastapi import HTTPException


from .database import Base, engine, SessionLocal
from .models import Employee
from .schemas import EmployeeCreate, EmployeeUpdate, EmployeeResponse
from .crud import create_employee
from .auth import create_access_token
from .dependencies import get_current_user

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Employee Management API")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/token")
def login():
    return {"access_token": create_access_token({"user": "admin"}), "token_type": "bearer"}

@app.post("/api/employees/", response_model=EmployeeResponse, status_code=201)
def add_employee(
    emp: EmployeeCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return create_employee(db, emp)

@app.get("/api/employees/", response_model=List[EmployeeResponse])
def list_employees(
    page: int = 1,
    department: Optional[str] = None,
    role: Optional[str] = None,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    query = db.query(Employee)
    if department:
        query = query.filter(Employee.department == department)
    if role:
        query = query.filter(Employee.role == role)

    return query.offset((page - 1) * 10).limit(10).all()

@app.get("/api/employees/{id}", response_model=EmployeeResponse)
def get_employee(id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    emp = db.query(Employee).get(id)
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    return emp

@app.put("/api/employees/{id}", response_model=EmployeeResponse)
def update_employee(
    id: int,
    data: EmployeeUpdate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    emp = db.query(Employee).get(id)
    if not emp:
        raise HTTPException(status_code=404)

    for key, value in data.dict(exclude_unset=True).items():
        setattr(emp, key, value)

    db.commit()
    db.refresh(emp)
    return emp

@app.delete("/api/employees/{id}", status_code=204)
def delete_employee(id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    emp = db.query(Employee).get(id)
    if not emp:
        raise HTTPException(status_code=404)
    db.delete(emp)
    db.commit()
