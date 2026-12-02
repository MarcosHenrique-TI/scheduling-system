from sqlalchemy import create_engine, Column, Integer, String, Boolean, DateTime, Date, ForeignKey, func
from sqlalchemy.orm import declarative_base
#from sqlalchemy_utils.types import ChoiceType

#conexão com o Db
db = create_engine("sqlite:///database.db")

#base do Db
Base = declarative_base()

#Tabelas do db

#criação da tabela "user"
class User(Base):
    __tablename__="user"

    id= Column("id", Integer, primary_key=True, autoincrement= True)
    name=Column("name", String, nullable= False)
    email=Column("email", String, nullable=False, unique=True)
    password=Column("password", String, nullable=False)
    phone= Column("phone", String,nullable=False)
    cpf = Column("cpf", String(11), nullable=False, unique=True)
    role = Column("role", String, default="patient", nullable=False)  # patient, attendant, doctor, admin

    def __init__(self, name, email, password, phone, cpf, role = "patient"):
        self.name = name
        self.email = email
        self.password = password
        self.phone = phone
        self.cpf = cpf
        self.role = role

#criação da tabela consulta
class Consultation(Base):
    __tablename__ = "consultation"

#    STATUS_CONSULTATION = (
#        ("AGENDADA", "AGENDADA"),
#        ("CANCELADA", "CANCELADA"),
#       ("REALIZADA", "REALIZADA"),
#        ("ADIADA", "ADIADA")
#    )

    id= Column("id", Integer, primary_key=True, autoincrement= True)
    id_user= Column("id_user", Integer, ForeignKey("user.id"), nullable=False)
    id_doctor= Column("id_doctor", Integer, ForeignKey("doctor.id"), nullable=False,)
    id_service= Column("id_service", Integer, ForeignKey("service.id"), nullable=False)
    date_time= Column("date_time", DateTime, nullable=False)
    reason= Column("reason", String)
    status= Column("status", String, nullable=False) #agendada, cancelada, realizada, adiada
    duration_minutes= Column("duration_minutes", Integer)
    created_at= Column("created_at", DateTime, server_default=func.now())

    def __init__(self, id_user, id_doctor, id_service, date_time, reason, duration_minutes,  status= "AGENDADA"):
        self.date_time = date_time
        self.reason = reason
        self.status = status 
        self.id_user = id_user
        self.id_doctor = id_doctor
        self.id_service = id_service
        self.duration_minutes = duration_minutes


#criação da tabela médico
class Doctor(Base):
    __tablename__ = "doctor"

    id= Column("id", Integer, primary_key=True, autoincrement= True)
    name=Column("name", String, nullable= False)
    email=Column("email", String, nullable=False, unique=True)
    password=Column("password", String, nullable=False)
    phone= Column("phone", String,nullable=False)
    cpf = Column("cpf", String(11), nullable= False, unique=True)
    role = Column("role", String, default="doctor", nullable=False)
    active = Column("active", Boolean, default=True)

    def __init__(self, name, email, password, phone, cpf, role = "doctor", active=True):
        self.name = name
        self.email = email
        self.password = password
        self.phone = phone
        self.cpf = cpf
        self.active = active
        self.role = role

class Service(Base):
    __tablename__ = "service"

    id= Column("id", Integer, primary_key=True, autoincrement= True)
    name=Column("name", String, nullable=False)
    description = Column("Description", String)
    duration_minutes= Column("duration_minutes", Integer, nullable=False)

    def __init__(self, name, description, duration_minutes):
        self.name = name
        self.description = description
        self.duration_minutes = duration_minutes