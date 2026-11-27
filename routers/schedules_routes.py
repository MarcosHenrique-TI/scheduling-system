from fastapi import APIRouter

schedules_router = APIRouter(prefix = "/schedules", tags =["schedule"]) #definição do do roteador, com seu prefixo e tags (para o docs)

@schedules_router.get("/")
async def agenda():
    return {"mensagem": "Listando agenda e disponibilidade"}