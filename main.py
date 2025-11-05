from typing import Union

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}

@app.get("/academy")
def read_academy():
    return "Patras Software Academy!"

# Employees mocking 
class Employee(BaseModel):
    id: int
    firstName: str
    lastName: str
    email: str

all_employees = [Employee(id=1, firstName="George", lastName="Mammos", email="giorgos.mammos@pwcacademy.gr"),
            Employee(id =2, firstName="Stella", lastName="Vlassi", email="stella.vlassi@pwcacademy.gr")]


# `/api/v1/employees GET`
@app.get("/api/v1/employees") 
def get_employees() -> list[Employee]:
    return all_employees


# `/api/v1/employees POST`
@app.post("/api/v1/employees")
def post_employees(employee: Employee):
    all_employees.append(employee)


# `/api/v1/employees/{id} GET`
@app.get("/api/v1/employees/{id}")
def get_employee_by_id(id:int) -> Employee:
    for employee in all_employees:
        if employee.id == id:
            return employee

# `/api/v1/employees/{id} PUT`
@app.put("/api/v1/employees/{id}")
def put_employee_by_id(new_employee_data: Employee) -> Employee:
    for employee in all_employees:
        if employee.id == new_employee_data.id:
            employee.firstName = new_employee_data.firstName
            employee.lastName = new_employee_data.lastName
            employee.email = new_employee_data.email
            return employee

# `/api/v1/employees/{id} DELETE`
@app.delete("/api/v1/employees/{id}")
def delete_employee_by_id(id:int) :
    for index, employee  in enumerate(all_employees):
        if employee.id == id:
            index_of_employee_to_delete = index
    
    del(all_employees[index_of_employee_to_delete])
