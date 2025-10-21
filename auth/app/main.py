from fastapi import FastAPI
from .database import connect_to_mongo, close_mongo_connection
from .routers.auth import router

app = FastAPI(
    title="OpenQUIZ-Auth",
    description="Secure authentication system with cookie-based sessions",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

app.include_router(router)

@app.on_event("startup")
async def startup_event():
    await connect_to_mongo()

@app.on_event("shutdown")
async def shutdown_event():
    await close_mongo_connection()
