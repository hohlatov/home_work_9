from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base

SQLACHEMY_DATABASE_URL = "postgresql://postgres:postgres@localhost:5432/students_db"

engine = create_engine(SQLACHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoglush=False, bind=engine)

Base.metadata.create_all(bind=engine)