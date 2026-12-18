from fastapi import FastAPI
from customerManagement import router as customerAPI
from productsManagement import router as productsApi


app=FastAPI()

app.include_router(customerAPI)
app.include_router(productsApi)