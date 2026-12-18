from fastapi import APIRouter,HTTPException,status
from database import productsDB
from pydantic import BaseModel

router=APIRouter(prefix="/products",tags=["products"])


class Products(BaseModel):
    product_id:int
    product_name:str
    prize:int



# display all products
@router.get("/displayProducts")
def display_products():
    return productsDB

#searching the product 
@router.get("/search/{id}")
def searchProduct(id:int):
    for item in productsDB:
        if item["product_id"]==id:
            return item
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Not Found")

#filtering
@router.get("/filter/{prize}")
def filterProduct(prize:int):
    for products in productsDB:
        if products["prize"]==prize:
            return products
    raise HTTPException(
        status.HTTP_404_NOT_FOUND,
        detail="There is product in this price"
    )
#creating a product
@router.post("/create")
def adding(product:Products):
    productsDB.append(product.model_dump())
    return f"{product} \n Added Successfully"


#update product
@router.put("/update/{product_id}/{updated_prize}")
def updateProduct(product_id:int,updated_prize:int):
    for product in productsDB:
        if product["product_id"]==product_id:
            product["prize"]=updated_prize
            return "Updated Successfully"
    raise HTTPException(
            status.HTTP_404_NOT_FOUND,
            detail="There is product in this price"
        )


#deleteProduct
@router.delete("/delete/{id}")
def deleteProduct(id:int):
    for product in productsDB:
        if product["product_id"]==id:
            productsDB.remove(product)
            return "Deleted SuccessFully"
    raise HTTPException(
                status.HTTP_404_NOT_FOUND,
                detail="There is product in this price"
            )
    

        

        





