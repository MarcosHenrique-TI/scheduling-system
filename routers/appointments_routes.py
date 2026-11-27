from fastapi import APIRouter

appointments_router = APIRouter(prefix = "/appointments", tags =["appointment"]) #definição do do roteador, com seu prefixo e tags (para o docs)

@appointments_router.post("/", status_code= 201)
async def agendamento():
    return {"mensagem": "Agendar consultas"}