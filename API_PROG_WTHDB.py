from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

employees =[]



class Employee(BaseModel):
    employee_id: int
    name: str
    department: str
    salary: float





@app.post("/add-employee")
def add_employee(employee: Employee):
    employees.append(employee)   # saves into the list
    return {
        "message": "Employee added successfully!",
        "total_employees": len(employees)
    }

@app.get("/employees")
def get_employees():
    return employees

