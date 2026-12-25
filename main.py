
from fastapi import FastAPI
from Endpoints.humidity_endpoints import router

app = FastAPI(title="Inside Humidity API")

app.include_router(router)
