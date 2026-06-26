from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.employee import EmployeeCreate, EmployeeResponse
from app.services.employee_service import EmployeeService

router = APIRouter(
    prefix="/employees",
    tags=["Employees"],
)

employee_service = EmployeeService()

from fastapi import BackgroundTasks
from app.logger import logger

def send_welcome_email(name: str):
    logger.info("Sending welcome email to %s", name)

@router.post(
    "/",
    response_model=EmployeeResponse,
    status_code=201,
)
def create_employee(
    employee: EmployeeCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
):
    emp = employee_service.create_employee(db, employee)

    background_tasks.add_task(
        send_welcome_email,
        emp.name,
    )

    return emp

@router.get(
    "/",
    response_model=list[EmployeeResponse],
)
def get_all_employees(
    db: Session = Depends(get_db),
):

    return employee_service.get_all_employees(db)


@router.get(
    "/{employee_id}",
    response_model=EmployeeResponse,
)
def get_employee(
    employee_id: int,
    db: Session = Depends(get_db),
):

    return employee_service.get_employee(
        db,
        employee_id,
    )