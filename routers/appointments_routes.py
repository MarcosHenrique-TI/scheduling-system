from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from routers.dependecies import get_session
from schemas import AppointmentSchema
from models import Consultation

appointments_router = APIRouter(prefix = "/appointments", tags =["appointment"]) #definição do do roteador, com seu prefixo e tags (para o docs)

@appointments_router.get("/") 
async def appointment():
    """
       Cria um novo agendamento de consulta no sistema.
    
        Regras de negócio e permissões (RBAC):
        - **Acesso:** Requer usuário autenticado com perfil `cliente` ou `admin`.
        - **Validação de conflito:** Verifica se o profissional já possui outro agendamento ativo no mesmo intervalo de data e horário.
        - **Retorno:** Confirma a reserva criada (`201 Created`) ou retorna erro de conflito (`409 Conflict`) caso o horário esteja indisponível.
        
        """
@appointments_router.post("/appointment", status_code= 201)
async def create_appointment(appointment_schema : AppointmentSchema, session= Depends(get_session)):
    new_consultation = Consultation(
        appointment_schema.id_user, 
        appointment_schema.id_doctor,
        appointment_schema.id_service, 
        appointment_schema.date_time, 
        appointment_schema.reason, 
        appointment_schema.duration_minutes,  
        appointment_schema.status
        )
    session.add(new_consultation)
    session.commit()
    session.refresh(new_consultation)

    return {"mensagem": f"Consulta realizada com sucesso. Código da consulta {create_appointment.id}"}
