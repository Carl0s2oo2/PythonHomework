from pydantic import BaseModel, Field, EmailStr
from datetime import date
from typing import Literal


class Employee(BaseModel):
    emp_id: int
    emp_name: str = Field(..., alias="emp_name")
    email: EmailStr
    status: Literal['active', 'inactive']
    hire_date: date

    class Config:
        from_attributes = True
        populate_by_name = True
