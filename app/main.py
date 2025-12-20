from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database import create_tables
from app.routes import recipes
from app.routes import usuarios
from app.routes import lista_compras
from app.routes import favoritos

# Cria a instância do FastAPI
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="API para busca de receitas e gerenciamento de favoritos e lista de compras"
)

# Configura CORS para permitir requisições do frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Em produção, especificar origens permitidas
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Cria as tabelas do banco de dados
create_tables()

# Inclui os routers
app.include_router(recipes.router, prefix="/recipes", tags=["Recipes"])
app.include_router(usuarios.router, prefix="/users", tags=["Users"])
app.include_router(lista_compras.router, prefix="/shopping-list", tags=["Shopping List"])
app.include_router(favoritos.router, prefix="/favorites", tags=["Favorites"])


@app.get("/", tags=["Health"])
async def root():
    """
    Endpoint raiz para verificar se a API está funcionando.
    """
    
    return {
        "message": "ReceitaFacil API",
        "version": settings.APP_VERSION,
        "docs": "/docs"
    }


@app.get("/health", tags=["Health"])
async def health_check():
    """
    Endpoint de health check.
    """
    
    return {"status": "healthy"}
