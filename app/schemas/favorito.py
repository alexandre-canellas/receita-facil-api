from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class FavoritoBase(BaseModel):
    """
    Schema base para favorito.
    """

    receita_id_externa: str
    nome_receita: str
    imagem_url: Optional[str] = None
    categoria: Optional[str] = None


class FavoritoCreate(FavoritoBase):
    """
    Schema para criação de favorito.
    """

    usuario_id: int


class FavoritoResponse(FavoritoBase):
    """
    Schema de resposta para favorito.
    """

    id: int
    usuario_id: int
    adicionado_em: datetime

    class Config:
        from_attributes = True
