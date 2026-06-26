from sqlalchemy.orm import Session

from app.repositories.employee_repository import EmployeeRepository
from app.schemas.employee import EmployeeCreate
from app.utils.exceptions import EmployeeNotFoundException

import json

from app.cache import redis_client
from app.logger import logger


class EmployeeService:

    def __init__(self):
        self.repository = EmployeeRepository()

    def create_employee(
        self,
        db: Session,
        employee: EmployeeCreate,
    ):
        return self.repository.create_employee(
            db,
            employee,
        )

    def get_employee(
        self,
        db: Session,
        employee_id: int,
    ):
        cache_key = f"employee:{employee_id}"

        cached = redis_client.get(cache_key)

        if cached:
            logger.info("Cache HIT for employee %s", employee_id)
            return json.loads(cached)
        
        logger.info("Cache MISS for employee %s", employee_id)

        employee = self.repository.get_employee_by_id(
            db,
            employee_id,
        )

        if employee is None:
            raise EmployeeNotFoundException(employee_id)

        redis_client.set(
            cache_key,
            json.dumps({
                "id": employee.id,
                "name": employee.name,
                "email": employee.email,
                "department": employee.department,
            }),
            ex=300,  # 5 minutes
        )

        return employee

    def get_all_employees(
        self,
        db: Session,
    ):
        return self.repository.get_all_employees(db)
