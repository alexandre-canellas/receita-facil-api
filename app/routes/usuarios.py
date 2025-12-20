from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.models.usuario import Usuario
from app.schemas.usuario import UsuarioCreate, UsuarioResponse

router = APIRouter()


@router.post("/", response_model=UsuarioResponse)
def create_user(user: UsuarioCreate, db: Session = Depends(get_db)):
    """Cria um novo usuário.
    Retorna os dados do usuário criado.
    """
    
    db_user = Usuario(nome=user.nome, email=user.email)

    try:
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail="Email ja cadastrado"
        )


@router.get("/{user_id}", response_model=UsuarioResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    """
    Busca um usuário pelo ID.
    """

    user = db.query(Usuario).filter(Usuario.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="Usuário nao encontrado")

    return user


@router.get("/email/{email}", response_model=UsuarioResponse)
def get_user_by_email(email: str, db: Session = Depends(get_db)):
    """
    Busca um usuário pelo email.
    """

    user = db.query(Usuario).filter(Usuario.email == email).first()

    if not user:
        raise HTTPException(status_code=404, detail="Usuário nao encontrado")

    return user
