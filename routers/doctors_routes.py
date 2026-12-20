from fastapi import APIRouter, Depends, HTTPException
from routers.dependecies import get_session, token_verify_doc
from models import Doctor
from main import bcrypt_context, ALGORITHM, ACCESS_TOKEN_EXPIRED_MINUTES, SECRET_KEY
from schemas import DoctorSchema, DoctorLogin
from jose import jwt
from datetime import datetime, timedelta, timezone
from fastapi.security import OAuth2PasswordRequestForm



doctors_router = APIRouter(prefix="/doctors", tags =["doctors"])


# Autenticação criado por token JWT
def create_token(doctor_id: int, role: str, token_duration = timedelta(minutes= ACCESS_TOKEN_EXPIRED_MINUTES)):
    expire_date= datetime.now(timezone.utc) + token_duration
    dic_info = {"sub": str(doctor_id), 
                "role" : role, 
                "exp" : expire_date
    }
    encoded_jwt = jwt.encode(dic_info, SECRET_KEY, ALGORITHM)
    return encoded_jwt


def auth_doctor(email,password,session):
    doctor = session.query(Doctor).filter(Doctor.email==email).first()
    if not doctor:
        return False
    elif not bcrypt_context.verify(password, doctor.password):
        return False
    
    return doctor


@doctors_router.get("/")
async def lista_medicos():
        """
        Retorna a quantidade de médicos no departamento
        """
        return {"mensagem": "Lista de Médicos na clínica"}

@doctors_router.post("/create_account", status_code= 201)
async def doctor_create_account(Doctor_data: DoctorSchema, session= Depends(get_session)):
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


#criação da área de login de médico -> senha e email -> JWT -> valida com o JWT do usuário cadastrado
@doctors_router.post("/login")
async def login(login_schema: DoctorLogin, session= Depends(get_session)):
    doctor = auth_doctor(login_schema.email, login_schema.password, session)
    
    if not doctor:
        raise HTTPException(status_code=400, detail="Não foi possível fazer login. Verifique seu e-mail e sua senha.")
    else:
        role = doctor.role or "doctor"
        access_token = create_token(doctor_id=doctor.id, role=role)
        refresh_token = create_token(doctor_id=doctor.id, role=role, token_duration= timedelta(days= 7))
        return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "Bearer",
        "role": role,
    }

@doctors_router.post("/login-form")
async def loginform(request_form: OAuth2PasswordRequestForm = Depends(), session= Depends(get_session)):
    doctor = auth_doctor(request_form.username, request_form.password, session)
    if not doctor:
        raise HTTPException(status_code=400, detail="Não foi possível fazer login. Verifique seu e-mail e sua senha.")
    else:
        role = doctor.role or "doctor"
        access_token = create_token(doctor_id=doctor.id, role=role)
        return {
        "access_token": access_token,
        "token_type": "Bearer",
        "role": role,
    }

@doctors_router.get("/refresh")
async def doctor_refresh_token(doctor: Doctor = Depends(token_verify_doc)):
    #verificação de token
    role = doctor.role or "doctor"
    access_token = create_token(doctor_id= doctor.id, role=role)
    return {
            "access_token": access_token,
            "token_type": "Bearer",
            "role": role,
        }

