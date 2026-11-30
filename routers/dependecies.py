from models import db
from sqlalchemy.orm import sessionmaker


def get_session():
    try:
        session = sessionmaker(bind=db)
        session = session()
        yield session
    finally:
        session.close()