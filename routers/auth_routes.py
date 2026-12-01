from fastapi import APIRouter, Depends, HTTPException
from routers.dependecies import get_session
from models import User, Doctor
from main import bcrypt_context
from schemas import UserSchema, DoctorSchema

auth_router = APIRouter(prefix = "/auth", tags =["auth"]) #definição do do roteador, com seu prefixo e tags (para o docs)     


@auth_router.get("/")
async def home():
    """
    Rota padrão de autenticação de usuários
    """
    return{"mesangem":"Rota de autenticacao", "auntenticado": False}


@auth_router.post("/create_account", status_code= 201)
async def create_account(User_data: UserSchema, session= Depends(get_session)):
    """
    Criação da conta de usuário
    """

    user_by_email = session.query(User).filter(User.email==User_data.email).first()
    if user_by_email:
        #já existe um usuário
        raise HTTPException(status_code=400, detail="Email de Usuário já cadastrado")
    user_by_cpf = session.query(User).filter(User.cpf==User_data.cpf).first()
    if user_by_cpf:
        #já existe um usuário
        raise HTTPException(status_code=400, detail="Dados inválidos")
    else:
        #não existe um usuário com esse email
        password_hash = bcrypt_context.hash(User_data.password)
        new_user = User(User_data.name, User_data.email, password_hash, User_data.phone, User_data.cpf, User_data.role)
        session.add(new_user)
        session.commit()
        return{"mesagem":f"Usuário cadastrado com sucesso ({User_data.name})"}


    