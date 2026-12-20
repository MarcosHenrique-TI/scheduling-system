from pydantic import BaseModel, field_validator
from typing import Optional
from validators import normalize_and_validate_cpf, normalize_and_validate_email
from datetime import date, datetime


class UserSchema(BaseModel):
    name:str
    email:str
    password:str
    phone:str
    cpf:str
    role: Optional[str]
        
    class Config:
        from_attributes = True
        
    @field_validator("email")
    @classmethod
    def validate_email(cls, value: str) -> str:
        return normalize_and_validate_email(value)

    @field_validator("cpf")
    @classmethod
    def validate_cpf(cls, value: str) -> str:
        return normalize_and_validate_cpf(value)


class DoctorSchema(BaseModel):
    name:str
    email:str
    password:str
    phone:str
    cpf:str
    role : Optional[str]

    class Config:
            from_attributes = True

    @field_validator("email")
    @classmethod
    def validate_email(cls, value: str) -> str:
        return normalize_and_validate_email(value)
    
    @field_validator("cpf")
    @classmethod
    def validate_cpf(cls, value: str) -> str:
        return normalize_and_validate_cpf(value)

class AppointmentSchema(BaseModel):
    id_user: int
    id_doctor: int
    id_service: int
    date_time: datetime
    reason: Optional[str]
    status: Optional[str] = "AGENDADA"
    duration_minutes: Optional[int]
    
    class Config:
        from_attributes = True

class ServiceSchema(BaseModel):
    id_service: int
    name: str
    description: Optional[str]
    duration_minutes: Optional[int]

    class Config:
         from_attributes = True

class ServiceCreateSchema(BaseModel):
    name: str
    description: Optional[str]
    duration_minutes: Optional[int]

    class Config:
         from_attributes = True


class UserLogin(BaseModel):
    password: str
    email:str

    class Config:
            from_attributes = True

class DoctorLogin(BaseModel):
    password: str
    email:str
     
    class Config:
        from_attributes = True
