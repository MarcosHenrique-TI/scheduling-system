from fastapi import APIRouter

services_router = APIRouter(prefix = "/services",tags =["service"]) #definição do do roteador, com seu prefixo e tags (para o docs)

@services_router.get("/")
async def servicos():
    return{"Serviços Diponíveis": "consulta, etc..."}