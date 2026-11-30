from fastapi import APIRouter, Depends, HTTPException
from routers.dependecies import get_session
from models import User, Doctor
from main import bcrypt_context

auth_router = APIRouter(prefix = "/auth", tags =["auth"]) #definição do do roteador, com seu prefixo e tags (para o docs)       

@auth_router.get("/")
async def home():
    """
    Rota padrão de autenticação de usuários
    """
    return{"mesangem":"Rota de autenticacao", "auntenticado": False}


@auth_router.post("/create_account", status_code= 201)
async def create_account(name: str, email:str, password:str, phone: str, cpf:str, role= "patient", session= Depends(get_session)):
    """
    Criação da conta de usuário
    """

    user_by_email = session.query(User).filter(User.email==email).first()
    if user_by_email:
        #já existe um usuário
        raise HTTPException(status_code=400, detail="Email de Usuário já cadastrado")
    user_by_cpf = session.query(User).filter(User.cpf==cpf).first()
    if user_by_cpf:
        #já existe um usuário
        raise HTTPException(status_code=400, detail="Dados inválidos")
    else:
        #não existe um usuário com esse email
        password_hash = bcrypt_context.hash(password)
        new_user = User(name, email, password_hash, phone, cpf, role= "patient")
        session.add(new_user)
        session.commit()
        return{"mesagem":f"Usuário cadastrado com sucesso ({name})"}


    