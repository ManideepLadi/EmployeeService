from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config import get_settings
from app.logger import logger
from app.routers.health import router as health_router
from app.routers.employee import router as employee_router

from app.utils.exceptions import EmployeeNotFoundException
from fastapi import Request
from fastapi.responses import JSONResponse

from app.models.employee import Employee
from app.database import Base, engine

from app.middleware.logging_middleware import LoggingMiddleware
from prometheus_fastapi_instrumentator import Instrumentator

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Employee Service Started")
    Base.metadata.create_all(bind=engine)
    logger.info("Database created")
    yield
    logger.info("Employee Service Stopped")


app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(health_router)

app.include_router(employee_router)


app.add_middleware(LoggingMiddleware)
Instrumentator().instrument(app).expose(app)

@app.exception_handler(EmployeeNotFoundException)
async def employee_not_found_handler(
    request: Request,
    exc: EmployeeNotFoundException,
):
    return JSONResponse(
        status_code=404,
        content={
            "message": f"Employee {exc.employee_id} not found"
        },
    )

@app.get("/")
async def root():
    logger.info("Root endpoint called")

    return {
        "message": "Employee Service is running"
    }