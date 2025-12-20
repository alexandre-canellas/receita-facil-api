import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

from app.config import settings

# Garante que o diretório instance existe
os.makedirs("instance", exist_ok=True)

# Cria o engine do SQLAlchemy
# Para SQLite, precisamos de check_same_thread=False para uso com FastAPI
connect_args = {}
if settings.DATABASE_URL.startswith("sqlite"):
    connect_args = {"check_same_thread": False}

engine = create_engine(
    settings.DATABASE_URL,
    connect_args=connect_args
)

# Cria a sessão local
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base para os modelos
Base = declarative_base()


def get_db():
    """
    Dependency para obter sessão do banco de dados.
    """
    
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def create_tables():
    """
    Cria todas as tabelas no banco de dados.
    """
    
    # Importa os modelos para que sejam registrados no metadata
    from app.models import Usuario, ItemCompra, ReceitaFavorita  # noqa: F401
    Base.metadata.create_all(bind=engine)
