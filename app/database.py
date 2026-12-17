from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import DeclarativeBase
from app.core.config import settings

engine = create_engine(settings.database_url)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

class Base(DeclarativeBase):
    pass

def get_db():
    #abre a sessão
    db = SessionLocal()
    try:
        #empresta a sessão para a rota e pausa aqui
        yield db
    finally:
        #quando a rota termina volta e fecha
        db.close()

