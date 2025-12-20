from fastapi import APIRouter, HTTPException, Query

from app.services.themealdb import themealdb_service

router = APIRouter()


@router.get("/search")
async def search_recipes(
    name: str = Query(..., description="Nome da receita para buscar")
):
    """Busca receitas pelo nome.
    Retorna uma lista de receitas que correspondem ao termo de busca.
    """
    
    result = await themealdb_service.search_by_name(name)

    if not result:
        raise HTTPException(status_code=503, detail="Erro ao conectar com TheMealDB")

    return {
        "meals": result.get("meals") or [],
        "count": len(result.get("meals") or [])
    }


@router.get("/categories")
async def list_categories():
    """
    Lista todas as categorias de receitas disponíveis.
    """
    
    result = await themealdb_service.list_categories()

    if not result:
        raise HTTPException(status_code=503, detail="Erro ao conectar com TheMealDB")

    return {
        "categories": result.get("categories") or []
    }


@router.get("/category/{name}")
async def get_recipes_by_category(name: str):
    """Lista receitas de uma categoria específica.
    Retorna uma lista simplificada de receitas (sem detalhes completos).
    """
    
    result = await themealdb_service.filter_by_category(name)

    if not result:
        raise HTTPException(status_code=503, detail="Erro ao conectar com TheMealDB")

    meals = result.get("meals")
    if meals is None:
        raise HTTPException(status_code=404, detail=f"Categoria '{name}' nao encontrada")

    return {
        "category": name,
        "meals": meals,
        "count": len(meals)
    }


@router.get("/random")
async def get_random_recipe():
    """
    Retorna uma receita aleatória.
    """

    result = await themealdb_service.get_random()

    if not result or not result.get("meals"):
        raise HTTPException(status_code=503, detail="Erro ao conectar com TheMealDB")

    meal = result["meals"][0]

    # Extrai ingredientes formatados
    ingredients = themealdb_service.extract_ingredients(meal)

    return {
        "meal": meal,
        "ingredients": ingredients
    }


@router.get("/{meal_id}")
async def get_recipe_by_id(meal_id: str):
    """Busca uma receita pelo ID.
    Retorna os detalhes completos da receita, incluindo ingredientes formatados.
    """
    
    result = await themealdb_service.get_by_id(meal_id)

    if not result:
        raise HTTPException(status_code=503, detail="Erro ao conectar com TheMealDB")

    meals = result.get("meals")
    if not meals:
        raise HTTPException(status_code=404, detail=f"Receita com ID '{meal_id}' nao encontrada")

    meal = meals[0]

    # Extrai ingredientes formatados
    ingredients = themealdb_service.extract_ingredients(meal)

    return {
        "meal": meal,
        "ingredients": ingredients
    }
