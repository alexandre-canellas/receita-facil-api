from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class ItemCompra(Base):
    """
    Modelo de item na lista de compras.
    """

    __tablename__ = "itens_compra"

    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    ingrediente = Column(String(200), nullable=False)
    quantidade = Column(String(100))
    comprado = Column(Boolean, default=False)
    receita_origem = Column(String(200))  # De qual receita veio o ingrediente
    criado_em = Column(DateTime, default=datetime.utcnow)

    # Relacionamento com usuario
    usuario = relationship("Usuario", back_populates="itens_compra")

    def __repr__(self):
        return f"<ItemCompra(id={self.id}, ingrediente='{self.ingrediente}', comprado={self.comprado})>"
