from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from routers.dependecies import get_session, token_verify_doc, token_verify_any
from schemas import ServiceSchema, ServiceCreateSchema
from models import Service


services_router = APIRouter(prefix = "/services",tags =["service"], dependencies=[Depends(token_verify_any)]) #definição do do roteador, com seu prefixo e tags (para o docs)

@services_router.get("/")
async def servicos():
    """
    Lista todos os serviços e procedimentos disponíveis para agendamento, incluindo duração e valor.
    """
    return{"Serviços Diponíveis": "consulta, etc..."}

@services_router.post("/create-service", status_code= 201, response_model= ServiceSchema, dependencies=[Depends(token_verify_doc)])
async def create_service(service_shema : ServiceCreateSchema, session= Depends(get_session)):
    new_service = Service(
        service_shema.name,
        service_shema.description, 
        service_shema.duration_minutes
        )
    session.add(new_service)
    session.commit()
    session.refresh(new_service)
    return new_service