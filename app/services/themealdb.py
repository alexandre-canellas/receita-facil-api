from typing import Any
import httpx

from app.config import settings


class TheMealDBService:
    """
    Servico para integração com a API TheMealDB.
    """

    def __init__(self):
        self.base_url = settings.THEMEALDB_BASE_URL

    async def _make_request(self, endpoint: str) -> dict[str, Any] | None:
        """
        Faz uma requisicao GET para a API TheMealDB.
        """
        
        url = f"{self.base_url}/{endpoint}"
        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(url, timeout=10.0)
                response.raise_for_status()
                return response.json()
            except httpx.HTTPError:
                return None

    async def search_by_name(self, name: str) -> dict[str, Any] | None:
        """
        Busca receitas pelo nome.
        """
        
        return await self._make_request(f"search.php?s={name}")

    async def get_by_id(self, meal_id: str) -> dict[str, Any] | None:
        """
        Busca uma receita pelo ID.
        """
        
        return await self._make_request(f"lookup.php?i={meal_id}")

    async def list_categories(self) -> dict[str, Any] | None:
        """
        Lista todas as categorias disponíveis.
        """
        
        return await self._make_request("categories.php")

    async def filter_by_category(self, category: str) -> dict[str, Any] | None:
        """
        Filtra receitas por categoria.
        """
        
        return await self._make_request(f"filter.php?c={category}")

    async def get_random(self) -> dict[str, Any] | None:
        """
        Retorna uma receita aleatoria.
        """
        
        return await self._make_request("random.php")

    def extract_ingredients(self, meal: dict[str, Any]) -> list[dict[str, str]]:
        """
        Extrai a lista de ingredientes de uma receita.

        A API TheMealDB retorna ingredientes em campos separados:
        strIngredient1, strIngredient2, ..., strIngredient20
        strMeasure1, strMeasure2, ..., strMeasure20
        """
        
        ingredients = []
        for i in range(1, 21):
            ingredient = meal.get(f"strIngredient{i}")
            measure = meal.get(f"strMeasure{i}")

            # Verifica se o ingrediente existe e nao está vazio
            if ingredient and ingredient.strip():
                ingredients.append({
                    "ingredient": ingredient.strip(),
                    "measure": measure.strip() if measure else ""
                })
        return ingredients


# Instância global do servico
themealdb_service = TheMealDBService()
