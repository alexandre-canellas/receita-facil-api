from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship

from app.database import Base


class Usuario(Base):
    """
    Modelo de usuário do sistema.
    """

    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False, index=True)
    criado_em = Column(DateTime, default=datetime.utcnow)

    # Relacionamentos
    itens_compra = relationship("ItemCompra", back_populates="usuario", cascade="all, delete-orphan")
    favoritos = relationship("ReceitaFavorita", back_populates="usuario", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Usuario(id={self.id}, nome='{self.nome}', email='{self.email}')>"
