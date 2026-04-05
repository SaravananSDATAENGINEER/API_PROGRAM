from fastapi import FastAPI
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

app = FastAPI()


DATABASE_URL = "postgresql://postgres:Password%40123@localhost:5434/employees_db"

engine       = create_engine(DATABASE_URL)
Base         = declarative_base()
SessionLocal = sessionmaker(bind=engine)


# Table structure
class EmployeeTable(Base):
    __tablename__ = "employees"

    id         = Column(Integer, primary_key=True, index=True)
    name       = Column(String)
    department = Column(String)
    salary     = Column(Float)


# Create table automatically
Base.metadata.create_all(engine)


# Pydantic model
class Employee(BaseModel):
    name:       str
    department: str
    salary:     float


# GET — read all employees
@app.get("/employees")
def get_employees():
    db        = SessionLocal()
    employees = db.query(EmployeeTable).all()
    db.close()
    return employees


# POST — save new employee
@app.post("/add-employee")
def add_employee(employee: Employee):
    db           = SessionLocal()
    new_employee = EmployeeTable(
        name       = employee.name,
        department = employee.department,
        salary     = employee.salary
    )
    db.add(new_employee)
    db.commit()
    db.close()
    return {
        "message"   : "Employee saved to PostgreSQL database!",
        "name"      : employee.name,
        "department": employee.department,
        "salary"    : employee.salary
    }