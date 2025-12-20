from datetime import datetime
from pydantic import BaseModel, EmailStr


class UsuarioBase(BaseModel):
    """Schema base para usuario."""
    nome: str
    email: EmailStr


class UsuarioCreate(UsuarioBase):
    """Schema para criacao de usuario."""
    pass


class UsuarioResponse(UsuarioBase):
    """Schema de resposta para usuario."""
    id: int
    criado_em: datetime

    class Config:
        from_attributes = True
