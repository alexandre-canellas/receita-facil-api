import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Configuracoes da aplicacao."""

    # Configuracoes do banco de dados
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "sqlite:///./instance/database.db"
    )

    # Configuracoes da API TheMealDB
    THEMEALDB_BASE_URL: str = "https://www.themealdb.com/api/json/v1/1"

    # Configuracoes da aplicacao
    APP_NAME: str = "ReceitaFacil API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"


settings = Settings()
