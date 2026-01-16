from sqlalchemy.orm import Session
from fastapi import HTTPException
from .models import Employee
from .schemas import EmployeeCreate

def create_employee(db: Session, emp: EmployeeCreate):
    if db.query(Employee).filter(Employee.email == emp.email).first():
        raise HTTPException(status_code=400, detail="Email already exists")

    employee = Employee(**emp.dict())
    db.add(employee)
    db.commit()
    db.refresh(employee)
    return employee
