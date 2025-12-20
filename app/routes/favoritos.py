from typing import List
from fastapi import APIRouter, HTTPException, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.favorito import ReceitaFavorita
from app.models.usuario import Usuario
from app.schemas.favorito import FavoritoCreate, FavoritoResponse

router = APIRouter()


def get_user_or_404(db: Session, user_id: int) -> Usuario:
    """
    Busca usuário ou retorna 404.
    """
    
    user = db.query(Usuario).filter(Usuario.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuário nao encontrado")
    return user


@router.get("/", response_model=List[FavoritoResponse])
def list_favorites(
    user_id: int = Query(..., description="ID do usuário"),
    db: Session = Depends(get_db)
):
    """
    Lista todas as receitas favoritas do usuário.
    """
    
    get_user_or_404(db, user_id)

    favorites = db.query(ReceitaFavorita).filter(
        ReceitaFavorita.usuario_id == user_id
    ).order_by(ReceitaFavorita.adicionado_em.desc()).all()

    return favorites


@router.post("/", response_model=FavoritoResponse)
def add_favorite(favorito: FavoritoCreate, db: Session = Depends(get_db)):
    """Adiciona uma receita aos favoritos.
    Retorna erro se a receita já estiver nos favoritos.
    """
    
    get_user_or_404(db, favorito.usuario_id)

    # Verifica se ja existe nos favoritos
    existing = db.query(ReceitaFavorita).filter(
        ReceitaFavorita.usuario_id == favorito.usuario_id,
        ReceitaFavorita.receita_id_externa == favorito.receita_id_externa
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Receita já está nos favoritos"
        )

    db_favorito = ReceitaFavorita(
        usuario_id=favorito.usuario_id,
        receita_id_externa=favorito.receita_id_externa,
        nome_receita=favorito.nome_receita,
        imagem_url=favorito.imagem_url,
        categoria=favorito.categoria
    )

    db.add(db_favorito)
    db.commit()
    db.refresh(db_favorito)

    return db_favorito


@router.delete("/{favorito_id}")
def remove_favorite(favorito_id: int, db: Session = Depends(get_db)):
    """
    Remove uma receita dos favoritos.
    """
   
    favorito = db.query(ReceitaFavorita).filter(
        ReceitaFavorita.id == favorito_id
    ).first()

    if not favorito:
        raise HTTPException(status_code=404, detail="Favorito não encontrado")

    db.delete(favorito)
    db.commit()

    return {"message": "Receita removida dos favoritos"}


@router.get("/check/{recipe_id}")
def check_favorite(
    recipe_id: str,
    user_id: int = Query(..., description="ID do usuário"),
    db: Session = Depends(get_db)
):
    """
    Verifica se uma receita está nos favoritos do usuário.
    """
    
    favorito = db.query(ReceitaFavorita).filter(
        ReceitaFavorita.usuario_id == user_id,
        ReceitaFavorita.receita_id_externa == recipe_id
    ).first()

    return {
        "is_favorite": favorito is not None,
        "favorite_id": favorito.id if favorito else None
    }


@router.delete("/recipe/{recipe_id}")
def remove_favorite_by_recipe(
    recipe_id: str,
    user_id: int = Query(..., description="ID do usuário"),
    db: Session = Depends(get_db)
):
    """
    Remove uma receita dos favoritos pelo ID da receita externa.
    """
    
    favorito = db.query(ReceitaFavorita).filter(
        ReceitaFavorita.usuario_id == user_id,
        ReceitaFavorita.receita_id_externa == recipe_id
    ).first()

    if not favorito:
        raise HTTPException(status_code=404, detail="Receita nao está nos favoritos")

    db.delete(favorito)
    db.commit()

    return {"message": "Receita removida dos favoritos"}
