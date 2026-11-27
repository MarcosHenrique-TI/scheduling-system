from fastapi import APIRouter

schedules_router = APIRouter(prefix = "/schedules", tags =["schedule"]) #definição do do roteador, com seu prefixo e tags (para o docs)

@schedules_router.get("/")
async def agenda():
    """
    Retorna a grade de horários de um profissional em uma data específica, indicando os slots disponíveis e ocupados.
    """
    return {"mensagem": "Listando agenda e disponibilidade"}