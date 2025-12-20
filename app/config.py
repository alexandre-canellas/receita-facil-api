import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    """
    Configurações da aplicação.
    """

    # Configurações do banco de dados
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "sqlite:///./instance/database.db"
    )

    # Configurações da API TheMealDB
    THEMEALDB_BASE_URL: str = "https://www.themealdb.com/api/json/v1/1"

    # Configurações da aplicação
    APP_NAME: str = "ReceitaFacil API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"


settings = Settings()
