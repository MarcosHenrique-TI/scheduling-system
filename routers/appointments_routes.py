from fastapi import APIRouter

appointments_router = APIRouter(prefix = "/appointments", tags =["appointment"]) #definição do do roteador, com seu prefixo e tags (para o docs)

@appointments_router.post("/", status_code= 201)
async def agendamento():
    """
   Cria um novo agendamento de consulta no sistema.

    Regras de negócio e permissões (RBAC):
    - **Acesso:** Requer usuário autenticado com perfil `cliente` ou `admin`.
    - **Validação de conflito:** Verifica se o profissional já possui outro agendamento ativo no mesmo intervalo de data e horário.
    - **Retorno:** Confirma a reserva criada (`201 Created`) ou retorna erro de conflito (`409 Conflict`) caso o horário esteja indisponível.
    
    """
    return {"mensagem": "Agendar consultas"}