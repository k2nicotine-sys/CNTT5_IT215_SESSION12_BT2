from fastapi import FastAPI

from database import Base, engine
from routers.customer import router as customer_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(customer_router)