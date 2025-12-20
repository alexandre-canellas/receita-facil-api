from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class ItemCompraBase(BaseModel):
    """
    Schema base para item de compra.
    """
    
    ingrediente: str
    quantidade: Optional[str] = None
    receita_origem: Optional[str] = None


class ItemCompraCreate(ItemCompraBase):
    """
    Schema para criação de item de compra.
    """
    
    usuario_id: int


class ItemCompraUpdate(BaseModel):
    """
    Schema para atualização de item de compra.
    """
    
    ingrediente: Optional[str] = None
    quantidade: Optional[str] = None
    comprado: Optional[bool] = None


class ItemCompraResponse(ItemCompraBase):
    """
    Schema de resposta para item de compra.
    """

    id: int
    usuario_id: int
    comprado: bool
    criado_em: datetime

    class Config:
        from_attributes = True


class AddRecipeToListRequest(BaseModel):
    """
    Schema para adicionar ingredientes de uma receita a lista.
    """
    
    usuario_id: int
