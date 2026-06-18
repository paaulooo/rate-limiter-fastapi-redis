from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from dotenv import load_dotenv
from model.base import Base
import os

load_dotenv()

engine = create_engine(os.environ["SQLSERVER_CONN_STR"], echo=True)

Base.metadata.create_all(engine)

SessionLocal = sessionmaker(bind=engine)

def get_session():
    with SessionLocal() as session:
        yield session
