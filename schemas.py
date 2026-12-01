from pydantic import BaseModel, field_validator
from typing import Optional
from validators import normalize_and_validate_cpf, normalize_and_validate_email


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
    
