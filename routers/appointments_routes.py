from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from routers.dependecies import get_session, token_verify
from schemas import AppointmentSchema
from models import Consultation


appointments_router = APIRouter(prefix = "/appointments", tags =["appointment"], dependencies=[Depends(token_verify)]) #definição do do roteador, com seu prefixo e tags (para o docs)

@appointments_router.get("/") 
async def appointment():
    """
       Cria um novo agendamento de consulta no sistema.
    
        Regras de negócio e permissões (RBAC):
        - **Acesso:** Requer usuário autenticado com perfil `cliente` ou `admin`.
        - **Validação de conflito:** Verifica se o profissional já possui outro agendamento ativo no mesmo intervalo de data e horário.
        - **Retorno:** Confirma a reserva criada (`201 Created`) ou retorna erro de conflito (`409 Conflict`) caso o horário esteja indisponível.
        
        """
@appointments_router.post("/create-appointment", status_code= 201)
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

@appointments_router.post("/cancel/{consulation_id}", status_code= 201)
async def cancel_appointment(consulation_id : int, session= Depends(get_session)):
    appointment = session.query(Consultation).filter(Consultation.id == consulation_id).first()
    if not appointment:
        raise HTTPException(status_code= 400, detail="consulta não encontrada")
    appointment.status = "CANCELADA"
    session.comit()
    return{
        "mensagem": f"consulta num:{consulation_id} cancelada com sucesso",
        "consulta": appointment
    }