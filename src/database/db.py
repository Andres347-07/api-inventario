# src/database/db.py
from sqlalchemy import create_engine, MetaData

DATABASE_URL = "sqlite:///./reservas.db"  # Simple, rápido y local
engine = create_engine(DATABASE_URL)
meta = MetaData()

def init_db():
    meta.create_all(bind=engine)
