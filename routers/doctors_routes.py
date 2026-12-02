from fastapi import APIRouter, Depends, HTTPException
from routers.dependecies import get_session
from models import Doctor
from main import bcrypt_context
from schemas import DoctorSchema



doctors_router = APIRouter(prefix="/doctors", tags =["doctors"])

@doctors_router.get("/")
async def lista_medicos():
        """
        Retorna a quantidade de médicos no departamento
        """
        return {"mensagem": "Lista de Médicos na clínica"}

@doctors_router.post("/create_account", status_code= 201)
async def create_account(Doctor_data: DoctorSchema, session= Depends(get_session)):
    """
    Criação da conta de conta de médico
    """

    doctor_by_email = session.query(Doctor).filter(Doctor.email==Doctor_data.email).first()
    #verifica se já existe um doutor com esse email
    if doctor_by_email:
          raise HTTPException(status_code=400, detail="Email de médico já cadastrado")
    doctor_by_cpf = session.query(Doctor).filter(Doctor.cpf==Doctor_data.cpf).first()
    if doctor_by_cpf:
        raise HTTPException(status_code=400, detail="Dados inválidos")
    else:
        password_hash = bcrypt_context.hash(Doctor_data.password)
        new_doctor = Doctor(Doctor_data.name, Doctor_data.email, password_hash, Doctor_data.phone, Doctor_data.cpf, Doctor_data.role)
        session.add(new_doctor)
        session.commit()
        return{"mensagem": f"Médico criado com sucesso. Seja bem vindo {Doctor_data.name}"}