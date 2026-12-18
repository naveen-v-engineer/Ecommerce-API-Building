from fastapi import APIRouter,HTTPException,status
from database import customersDB
from pydantic import BaseModel

router=APIRouter(prefix="/customers",tags=["customers"])

class customers(BaseModel):
   customer_id: int
   customer_name: str
   phone: str


#display Customers
@router.get("/display")
def displayCustomers():
    return customersDB

#search customer
@router.get("/search/{id}")
def search(id:int):
    for customer in customersDB:
        if customer["customer_id"] == id:
            return customer
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Customer not availabe in this ID"
        )

#Register Customer

@router.post("/register")
def signup(customer:customers):
    customersDB.append(customer.model_dump())
    return "customer Added Successfully"


@router.delete("/delete/{customer_id}")
def deleteCustomer(customer_id:int,customer_name:str):
    for customer in customersDB:
        if customer["customer_id"] == customer_id and customer["customer_name"] == customer_name:
            customersDB.remove(customer)
            return "Deleted Successfuly"
    raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Customer not availabe in this ID"
            )
        

