# para roda o código, digite no terminal : uvicorn main:app --reload ou python -m uvicorn main:app --reload

from fastapi import FastAPI
from fastapi.security import OAuth2PasswordBearer
from passlib.context import CryptContext
from dotenv import load_dotenv
import os


load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRED_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRED_MINUTES"))

bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_schema = OAuth2PasswordBearer(tokenUrl="doctors/login-form")

app = FastAPI()

from routers.auth_routes import auth_router
from routers.appointments_routes import appointments_router
from routers.schedules_routes import schedules_router
from routers.services_routes import services_router
from routers.doctors_routes import doctors_router



app.include_router(auth_router)
app.include_router(appointments_router)
app.include_router(schedules_router)
app.include_router(services_router)
app.include_router(doctors_router)
