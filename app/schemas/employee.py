from pydantic import BaseModel, EmailStr, Field

class EmployeeCreate(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    email: EmailStr
    department: str = Field(min_length=2)


class EmployeeResponse(EmployeeCreate):
    id: int

    model_config = {
        "from_attributes": True
    }