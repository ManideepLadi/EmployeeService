class EmployeeNotFoundException(Exception):
    
    def __init__(self, employee_id: int):
        self.employee_id = employee_id