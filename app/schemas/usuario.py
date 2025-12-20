from datetime import datetime
from pydantic import BaseModel


class UsuarioBase(BaseModel):
    """
    Schema base para usuário.
    """
    
    nome: str
    email: str


class UsuarioCreate(UsuarioBase):
    """
    Schema para criação de usuário.
    """
    
    pass


class UsuarioResponse(UsuarioBase):
    """
    Schema de resposta para usuário.
    """
    
    id: int
    criado_em: datetime

    class Config:
        from_attributes = True
