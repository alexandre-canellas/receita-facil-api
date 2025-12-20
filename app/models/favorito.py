from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class ReceitaFavorita(Base):
    """
    Modelo de receita favorita do usuario.
    """

    __tablename__ = "receitas_favoritas"

    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    receita_id_externa = Column(String(50), nullable=False)  # ID da TheMealDB
    nome_receita = Column(String(200), nullable=False)
    imagem_url = Column(String(500))
    categoria = Column(String(100))
    adicionado_em = Column(DateTime, default=datetime.utcnow)

    # Relacionamento com usuario
    usuario = relationship("Usuario", back_populates="favoritos")

    def __repr__(self):
        return f"<ReceitaFavorita(id={self.id}, nome='{self.nome_receita}')>"
