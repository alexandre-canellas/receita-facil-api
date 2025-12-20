from typing import List
from fastapi import APIRouter, HTTPException, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.item_compra import ItemCompra
from app.models.usuario import Usuario
from app.schemas.item_compra import (
    ItemCompraCreate,
    ItemCompraUpdate,
    ItemCompraResponse
)
from app.services.themealdb import themealdb_service

router = APIRouter()


def get_user_or_404(db: Session, user_id: int) -> Usuario:
    """
    Busca usuário ou retorna 404.
    """
    
    user = db.query(Usuario).filter(Usuario.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuário nao encontrado")
    return user


@router.get("/", response_model=List[ItemCompraResponse])
def list_shopping_items(
    user_id: int = Query(..., description="ID do usuário"),
    db: Session = Depends(get_db)
):
    """
    Lista todos os itens da lista de compras do usuário.
    """
    
    get_user_or_404(db, user_id)

    items = db.query(ItemCompra).filter(
        ItemCompra.usuario_id == user_id
    ).order_by(ItemCompra.criado_em.desc()).all()

    return items


@router.post("/", response_model=ItemCompraResponse)
def add_shopping_item(item: ItemCompraCreate, db: Session = Depends(get_db)):
    """
    Adiciona um item a lista de compras.
    """
    
    get_user_or_404(db, item.usuario_id)

    db_item = ItemCompra(
        usuario_id=item.usuario_id,
        ingrediente=item.ingrediente,
        quantidade=item.quantidade,
        receita_origem=item.receita_origem
    )

    db.add(db_item)
    db.commit()
    db.refresh(db_item)

    return db_item


@router.put("/{item_id}", response_model=ItemCompraResponse)
def update_shopping_item(
    item_id: int,
    item_update: ItemCompraUpdate,
    db: Session = Depends(get_db)
):
    """
    Atualiza um item da lista de compras.
    """
    
    db_item = db.query(ItemCompra).filter(ItemCompra.id == item_id).first()

    if not db_item:
        raise HTTPException(status_code=404, detail="Item nao encontrado")

    # Atualiza apenas os campos fornecidos
    update_data = item_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_item, field, value)

    db.commit()
    db.refresh(db_item)

    return db_item


@router.delete("/{item_id}")
def delete_shopping_item(item_id: int, db: Session = Depends(get_db)):
    """
    Remove um item da lista de compras.
    """
    
    db_item = db.query(ItemCompra).filter(ItemCompra.id == item_id).first()

    if not db_item:
        raise HTTPException(status_code=404, detail="Item nao encontrado")

    db.delete(db_item)
    db.commit()

    return {"message": "Item removido com sucesso"}


@router.post("/add-recipe/{recipe_id}")
async def add_recipe_ingredients(
    recipe_id: str,
    user_id: int = Query(..., description="ID do usuário"),
    db: Session = Depends(get_db)
):
    """
    Adiciona todos os ingredientes de uma receita a lista de compras.
    """
    
    get_user_or_404(db, user_id)

    # Busca a receita na TheMealDB
    result = await themealdb_service.get_by_id(recipe_id)

    if not result or not result.get("meals"):
        raise HTTPException(status_code=404, detail="Receita nao encontrada")

    meal = result["meals"][0]
    recipe_name = meal.get("strMeal", "Receita desconhecida")

    # Extrai ingredientes
    ingredients = themealdb_service.extract_ingredients(meal)

    if not ingredients:
        raise HTTPException(status_code=400, detail="Receita sem ingredientes")

    # Adiciona cada ingrediente a lista
    added_items = []
    for ing in ingredients:
        db_item = ItemCompra(
            usuario_id=user_id,
            ingrediente=ing["ingredient"],
            quantidade=ing["measure"],
            receita_origem=recipe_name
        )
        db.add(db_item)
        added_items.append(ing)

    db.commit()

    return {
        "message": f"Adicionados {len(added_items)} ingredientes de '{recipe_name}'",
        "recipe_name": recipe_name,
        "items_added": len(added_items),
        "ingredients": added_items
    }


@router.delete("/clear/")
def clear_shopping_list(
    user_id: int = Query(..., description="ID do usuário"),
    db: Session = Depends(get_db)
):
    """
    Limpa toda a lista de compras do usuário.
    """
    
    get_user_or_404(db, user_id)

    deleted_count = db.query(ItemCompra).filter(
        ItemCompra.usuario_id == user_id
    ).delete()

    db.commit()

    return {
        "message": f"Lista limpa. {deleted_count} itens removidos.",
        "items_deleted": deleted_count
    }
