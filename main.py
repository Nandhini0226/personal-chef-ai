from fastapi import FastAPI
from app.routes.chef_route import router

app = FastAPI(title="Personal Chef AI")

app.include_router(router)