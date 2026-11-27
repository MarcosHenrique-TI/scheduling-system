from fastapi import APIRouter

auth_router = APIRouter(prefix = "/auth", tags =["auth"]) #definição do do roteador, com seu prefixo e tags (para o docs)       

@auth_router.post("/", status_code= 201)
async def login():
    """
    Autentica o usuário via e-mail e senha e retorna um Token JWT contendo suas permissões (RBAC).
    """
    return{"mesangem":"Realize o Login no site"}