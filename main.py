from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
     return {"Hello": "World"}

@app.get("/hello")
def hello():
     return {"Hello": "World"}

@app.get("/employee")
def employee():
    return {"Employee Name":"Saravanan",
            "Employee ID":"1",
            "Employee Department":"ETL"
           }


