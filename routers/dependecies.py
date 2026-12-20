from models import db, User, Doctor
from main import SECRET_KEY, ALGORITHM, oauth2_schema
from sqlalchemy.orm import sessionmaker
from fastapi import Depends, HTTPException
from jose import JWTError, jwt


def get_session():
    try:
        session = sessionmaker(bind=db)
        session = session()
        yield session
    finally:
        session.close()

#verificar token
def token_verify(token: str = Depends(oauth2_schema), session=Depends(get_session)):
    try:
        dic_info = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        sub = dic_info.get("sub")
        if sub is None:
            raise HTTPException(status_code=401, detail="Acesso Negado ou Token expirado")
        user_id = int(sub)
    except (JWTError, ValueError, TypeError):
        raise HTTPException(status_code=401, detail="Acesso Negado ou Token expirado")

    user = session.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=401, detail="Acesso Inválido")
    return user

def token_verify_doc(token: str = Depends(oauth2_schema), session=Depends(get_session)):
    try:
        dic_info = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        sub = dic_info.get("sub")
        role = dic_info.get("role")
        if sub is None or (role is not None and role != "doctor"):
            raise HTTPException(status_code=401, detail="Acesso Negado ou Token expirado")
        doctor_id = int(sub)
    except (JWTError, ValueError, TypeError):
        raise HTTPException(status_code=401, detail="Acesso Negado ou Token expirado")

    doctor = session.query(Doctor).filter(Doctor.id == doctor_id).first()
    if not doctor:
        raise HTTPException(status_code=401, detail="Acesso Inválido")
    return doctor

def token_verify_any(token: str = Depends(oauth2_schema), session=Depends(get_session)):
    try:
        dic_info = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        sub = dic_info.get("sub")
        role = dic_info.get("role")
        if sub is None or role not in ("doctor", "patient"):
            raise HTTPException(status_code=401, detail="Acesso Negado ou Token expirado")
        user_id = int (sub)
    except (JWTError, ValueError, TypeError):
        raise HTTPException(status_code=401, detail="Acesso Negado ou Token expirado")

    if role == "doctor":
        doctor = session.query(Doctor).filter(Doctor.id == user_id).first()
        if not doctor:
            raise HTTPException(status_code=401, detail="Acesso Inválido")
        return doctor

    if role == "patient":
        user = session.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(status_code=401, detail="Acesso Inválido")
        return user