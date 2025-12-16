# EasyRecipe API

API REST para busca e gerenciamento de receitas, construida com FastAPI.
Receitas no momento em inglês.

## Funcionalidades

- Buscar receitas por nome
- Listar categorias de receitas
- Filtrar receitas por categoria
- Obter detalhes de receitas com ingredientes
- Obter receita aleatória (Receita do Dia)

## Tecnologias

- **Framework**: FastAPI
- **Banco de Dados**: SQLite com SQLAlchemy
- **Cliente HTTP**: HTTPX
- **Fonte de Dados**: [TheMealDB](https://www.themealdb.com/api.php)

## Requisitos

- Python 3.10+
- pip

## Instalação

1. Clone o repositório:
```bash
gh repo clone alexandre-canellas/receita-facil-api
cd receita-facil-api
```

2. Crie e ative um ambiente virtual:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

4. (Opcional) Crie um arquivo `.env` para configuração personalizada:
```env
DATABASE_URL=sqlite:///./instance/database.db
DEBUG=False
```

## Executando a API

Inicie o servidor de desenvolvimento:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

A API estara disponivel em `http://localhost:8000`.

## Documentação da API

Após iniciar, acesse a documentação interativa:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Endpoints

### Health Check

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/` | Informações da API |
| GET | `/health` | Verificação de saúde |

### Receitas

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/recipes/search?name={termo}` | Buscar receitas por nome |
| GET | `/recipes/categories` | Listar todas as categorias |
| GET | `/recipes/category/{nome}` | Listar receitas por categoria |
| GET | `/recipes/random` | Obter receita aleatória |
| GET | `/recipes/{id}` | Obter detalhes da receita por ID |

## Exemplos de Requisições

### Buscar receitas
```bash
curl "http://localhost:8000/recipes/search?name=chicken"
```

### Obter receita por ID
```bash
curl "http://localhost:8000/recipes/52772"
```

### Listar categorias
```bash
curl "http://localhost:8000/recipes/categories"
```

### Obter receita aleatória
```bash
curl "http://localhost:8000/recipes/random"
```

## Estrutura do Projeto

```
receita-facil-api/
├── app/
│   ├── __init__.py
│   ├── main.py           # Aplicação FastAPI
│   ├── config.py         # Configurações da aplicação
│   ├── database.py       # Configuração do banco de dados
│   ├── routes/
│   │   └── recipes.py    # Endpoints de receitas
│   └── services/
│       └── themealdb.py  # Integração com TheMealDB
├── instance/             # Banco SQLite (criado automaticamente)
├── requirements.txt
└── README.md
```

## Licença

MIT
