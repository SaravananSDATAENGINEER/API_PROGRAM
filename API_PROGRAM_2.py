from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello World"}

@app.get("/employee")
def employee():
     return{"employee_id": "1",
            "employee_name": "Saravanan"
            }

@app.post("/employee")
def employee():
    return{"employee_id": "1",
           "employee_name": "Saravanan"
           }