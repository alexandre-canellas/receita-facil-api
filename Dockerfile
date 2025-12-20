# ReceitaFacil API - Dockerfile
FROM python:3.11-slim

# Define o diretorio de trabalho
WORKDIR /app

# Instala dependencias do sistema
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copia o arquivo de dependencias
COPY requirements.txt .

# Instala as dependencias Python
RUN pip install --no-cache-dir -r requirements.txt

# Copia o codigo da aplicacao
COPY app/ ./app/

# Cria o diretorio para o banco de dados
RUN mkdir -p instance

# Expoe a porta da API
EXPOSE 8000

# Comando para iniciar a aplicacao
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
