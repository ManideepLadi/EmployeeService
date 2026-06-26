from sqlalchemy.orm import Session
from typing import Optional
from app.models.employee import Employee
from app.schemas.employee import EmployeeCreate



class EmployeeRepository:

    def create_employee(
        self,
        db: Session,
        employee: EmployeeCreate,
    ) -> Employee:

        db_employee = Employee(
            name=employee.name,
            email=employee.email,
            department=employee.department,
        )

        db.add(db_employee)
        db.commit()
        db.refresh(db_employee)

        return db_employee
    
    def get_employee_by_id(
        self,
        db: Session,
        employee_id: int,
    ) -> Optional[Employee]:

        return (
            db.query(Employee)
            .filter(Employee.id == employee_id)
            .first()
        )

    def get_all_employees(
        self,
        db: Session,
    ):

        return db.query(Employee).all()