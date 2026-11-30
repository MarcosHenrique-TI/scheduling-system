from fastapi import APIRouter

doctors_router = APIRouter(prefix="/doctors", tags =["doctors"])

@doctors_router.get("/")
async def lista_medicos():  
        """
        Retorna a quantidade de médicos no departamento
        """
        return {"mensagem": "Lista de Médicos na clínica"}