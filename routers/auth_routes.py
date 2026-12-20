from fastapi import APIRouter, Depends, HTTPException
from models import User
from routers.dependecies import get_session, token_verify
from main import bcrypt_context, ALGORITHM, ACCESS_TOKEN_EXPIRED_MINUTES, SECRET_KEY
from schemas import UserSchema, UserLogin
from jose import jwt, JWTError
from datetime import datetime, timedelta, timezone
from fastapi.security import OAuth2PasswordRequestForm


auth_router = APIRouter(prefix = "/auth", tags =["auth"]) #definição do do roteador, com seu prefixo e tags (para o docs)     


# Autenticação criado por token JWT
def create_token(user_id: int, role: str, token_duration = timedelta(minutes= ACCESS_TOKEN_EXPIRED_MINUTES)):
    expire_date= datetime.now(timezone.utc) + token_duration
    dic_info = {"sub": str(user_id), 
                "role" : role, 
                "exp" : expire_date
    }
    encoded_jwt = jwt.encode(dic_info, SECRET_KEY, ALGORITHM)
    return encoded_jwt


def auth_user(email,password,session):
    user = session.query(User).filter(User.email==email).first()
    if not user:
        return False
    elif not bcrypt_context.verify(password, user.password):
        return False
    
    return user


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

#criação da área de login de usuário -> senha e email -> JWT -> valida com o JWT do usuário cadastrado
@auth_router.post("/login")
async def login(login_schema: UserLogin, session= Depends(get_session)):
    user = auth_user(login_schema.email, login_schema.password, session)
    
    if not user:
        raise HTTPException(status_code=400, detail="Não foi possível fazer login. Verifique seu e-mail e sua senha.")
    else:
        role = user.role or "patient"
        access_token = create_token(user_id=user.id, role=role)
        refresh_token = create_token(user_id=user.id, role=role, token_duration= timedelta(days= 7))
        return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "Bearer",
        "role": role,
    }

@auth_router.post("/login-form")
async def loginform(request_form: OAuth2PasswordRequestForm = Depends(), session= Depends(get_session)):
    user = auth_user(request_form.username, request_form.password, session)
    if not user:
        raise HTTPException(status_code=400, detail="Não foi possível fazer login. Verifique seu e-mail e sua senha.")
    else:
        role = user.role or "patient"
        access_token = create_token(user_id=user.id, role=role)
        return {
        "access_token": access_token,
        "token_type": "Bearer",
        "role": role,
    }

@auth_router.get("/refresh")
async def user_refresh_token(user: User = Depends(token_verify)):
    #verificação de token
    role = user.role or "patient"
    access_token = create_token(user_id=user.id, role=role)
    return {
            "access_token": access_token,
            "token_type": "Bearer",
            "role": role,
        }

