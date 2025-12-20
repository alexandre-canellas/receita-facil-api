# ReceitaFacil API

API REST para busca e gerenciamento de receitas, construída com FastAPI.
Permite buscar receitas, salvar favoritos e gerenciar lista de compras.

## Funcionalidades

### Receitas
- Buscar receitas por nome
- Listar categorias de receitas
- Filtrar receitas por categoria
- Obter detalhes de receitas com ingredientes
- Obter receita aleatória (Receita do Dia)

### Favoritos
- Adicionar receitas aos favoritos
- Listar receitas favoritas
- Remover receitas dos favoritos
- Verificar se uma receita é favorita

### Lista de Compras
- Adicionar itens manualmente
- Adicionar todos ingredientes de uma receita
- Marcar itens como comprados
- Remover itens da lista
- Limpar lista completa

### Usuários
- Criar usuário
- Buscar usuário por ID ou email

## Tecnologias

- **Framework**: FastAPI
- **Banco de Dados**: SQLite com SQLAlchemy
- **Cliente HTTP**: HTTPX
- **Validação**: Pydantic
- **Fonte de Dados**: [TheMealDB](https://www.themealdb.com/api.php)

## Requisitos

- Python 3.10+
- pip

## Instalacao

1. Clone o repositório:
```bash
git clone https://github.com/alexandre-canellas/receita-facil-api.git
cd receita-facil-api
```

2. Crie e ative um ambiente virtual:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows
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

A API estara disponível em `http://localhost:8000`.

## Executando com Docker

### Build da imagem
```bash
docker build -t receitafacil-api .
```

### Executar o container
```bash
docker run -d --name receitafacil-api \
  -p 8000:8000 \
  -v receitafacil-data:/app/instance \
  receitafacil-api
```

### Com Docker Compose
O arquivo `docker-compose.yml` esta disponível no repositório do frontend.
Consulte o README do frontend para instruções completas.

## Documentação da API

Após iniciar, acesse a documentação interativa:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Endpoints

### Health Check

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/` | Informações da API |
| GET | `/health` | Health Check da API |

### Receitas

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/recipes/search?name={termo}` | Buscar receitas por nome |
| GET | `/recipes/categories` | Listar todas as categorias |
| GET | `/recipes/category/{nome}` | Listar receitas por categoria |
| GET | `/recipes/random` | Obter receita aleatória |
| GET | `/recipes/{id}` | Obter detalhes da receita por ID |

### Usuários

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| POST | `/users/` | Criar novo usuário |
| GET | `/users/{id}` | Buscar usuário por ID |
| GET | `/users/email/{email}` | Buscar usuário por email |

### Favoritos

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/favorites/?user_id={id}` | Listar favoritos do usuário |
| POST | `/favorites/` | Adicionar receita aos favoritos |
| DELETE | `/favorites/{id}` | Remover favorito por ID |
| GET | `/favorites/check/{recipe_id}?user_id={id}` | Verificar se receita e favorita |
| DELETE | `/favorites/recipe/{recipe_id}?user_id={id}` | Remover favorito pelo ID da receita |

### Lista de Compras

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/shopping-list/?user_id={id}` | Listar itens da lista |
| POST | `/shopping-list/` | Adicionar item a lista |
| PUT | `/shopping-list/{id}` | Atualizar item (ex: marcar comprado) |
| DELETE | `/shopping-list/{id}` | Remover item da lista |
| POST | `/shopping-list/add-recipe/{recipe_id}?user_id={id}` | Adicionar ingredientes de uma receita |
| DELETE | `/shopping-list/clear/?user_id={id}` | Limpar lista completa |

## Exemplos de Requisições

### Buscar receitas
```bash
curl "http://localhost:8000/recipes/search?name=chicken"
```

### Criar usuário
```bash
curl -X POST "http://localhost:8000/users/" \
  -H "Content-Type: application/json" \
  -d '{"nome": "Joao", "email": "joao@email.com"}'
```

### Adicionar favorito
```bash
curl -X POST "http://localhost:8000/favorites/" \
  -H "Content-Type: application/json" \
  -d '{
    "usuario_id": 1,
    "receita_id_externa": "52772",
    "nome_receita": "Teriyaki Chicken",
    "imagem_url": "https://...",
    "categoria": "Chicken"
  }'
```

### Adicionar ingredientes de receita a lista de compras
```bash
curl -X POST "http://localhost:8000/shopping-list/add-recipe/52772?user_id=1"
```

### Marcar item como comprado
```bash
curl -X PUT "http://localhost:8000/shopping-list/1" \
  -H "Content-Type: application/json" \
  -d '{"comprado": true}'
```

## Estrutura do Projeto

```
receita-facil-api/
├── app/
│   ├── __init__.py
│   ├── main.py                       # Aplicação FastAPI
│   ├── config.py                     # Configurações
│   ├── database.py                   # Configuração do banco de dados
│   ├── models/
│   │   ├── __init__.py
│   │   ├── usuario.py                # Modelo de usuário
│   │   ├── favorito.py               # Modelo de favoritos
│   │   └── item_compra.py            # Modelo de lista de compras
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── usuario.py                # Schemas de usuário
│   │   ├── favorito.py               # Schemas de favoritos
│   │   └── item_compra.py            # Schemas de lista de compras
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── recipes.py                # Endpoints de receitas
│   │   ├── usuarios.py               # Endpoints de usuários
│   │   ├── favoritos.py              # Endpoints de favoritos
│   │   └── lista_compras.py          # Endpoints de lista de compras
│   └── services/
│       └── themealdb.py              # Integração com TheMealDB
├── instance/                         # Banco SQLite (criado automaticamente)
├── Dockerfile                        # Build da imagem Docker
├── .dockerignore                     # Arquivos ignorados no build
├── requirements.txt
└── README.md
```

## Modelos de Dados

### Usuario
| Campo | Tipo | Descrição |
|-------|------|-----------|
| id | Integer | ID unico |
| nome | String | Nome do usuário |
| email | String | Email único |
| criado_em | DateTime | Data de criação |

### ReceitaFavorita
| Campo | Tipo | Descrição |
|-------|------|-----------|
| id | Integer | ID unico |
| usuario_id | Integer | ID do usuário |
| receita_id_externa | String | ID da receita no TheMealDB |
| nome_receita | String | Nome da receita |
| imagem_url | String | URL da imagem |
| categoria | String | Categoria da receita |
| adicionado_em | DateTime | Data de adição |

### ItemCompra
| Campo | Tipo | Descrição |
|-------|------|-----------|
| id | Integer | ID unico |
| usuario_id | Integer | ID do usuário |
| ingrediente | String | Nome do ingrediente |
| quantidade | String | Quantidade |
| comprado | Boolean | Status de comprado |
| receita_origem | String | Receita de origem |
| criado_em | DateTime | Data de criação |

## API Externa - TheMealDB

| Item | Detalhe |
|------|---------|
| **Nome** | TheMealDB |
| **URL Base** | `https://www.themealdb.com/api/json/v1/1/` |
| **Licenca** | Gratuita para uso pessoal/educacional |
| **Documentacao** | https://www.themealdb.com/api.php |

### Endpoints Utilizados

| Endpoint | Descrição |
|----------|-----------|
| `search.php?s={nome}` | Busca por nome |
| `lookup.php?i={id}` | Busca por ID |
| `categories.php` | Lista categorias |
| `filter.php?c={categoria}` | Filtra por categoria |
| `random.php` | Receita aleatória |

## Arquitetura da API

O diagrama abaixo ilustra a arquitetura interna da API ReceitaFacil:

![Arquitetura da API ReceitaFacil](docs/arquitetura.png)

```mermaid
flowchart LR
    subgraph Client["Cliente"]
        FE["Frontend React"]
    end

    subgraph API["FastAPI Application"]
        Main["main.py\n(App Entry)"]

        subgraph Routers["Routes Layer"]
            R1["recipes.py"]
            R2["usuarios.py"]
            R3["favoritos.py"]
            R4["lista_compras.py"]
        end

        subgraph Schemas["Validation Layer"]
            S1["usuario.py"]
            S2["favorito.py"]
            S3["item_compra.py"]
        end

        subgraph Models["ORM Layer"]
            M1["Usuario"]
            M2["ReceitaFavorita"]
            M3["ItemCompra"]
        end

        subgraph Services["Service Layer"]
            SV1["themealdb.py"]
        end

        DB["database.py"]
        Config["config.py"]
    end

    subgraph Storage["Persistência"]
        SQLite[("SQLite\nDatabase")]
    end

    subgraph External["API Externa"]
        MealDB["TheMealDB\nAPI"]
    end

    FE -->|"HTTP/JSON"| Main
    Main --> Routers
    Routers --> Schemas
    Routers --> Models
    Routers --> Services
    Models --> DB
    DB --> SQLite
    Services -->|"HTTPX"| MealDB
    Config -.-> Main
    Config -.-> DB

    style Client fill:#e3f2fd
    style API fill:#e8f5e9
    style Storage fill:#fff3e0
    style External fill:#fce4ec
```

### Fluxo de Requisição

```
┌──────────────────────────────────────────────────────────────────────┐
│                         Fluxo de Requisição                          │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  Cliente          API                                  Dados         │
│     │              │                                     │           │
│     │   Request    │                                     │           │
│     │ ──────────── │                                     │           │
│     │              │                                     │           │
│     │              ▼                                     │           │
│     │         ┌─────────┐                                │           │
│     │         │ Router  │ ← Recebe e roteia requisição   │           │
│     │         └────┬────┘                                │           │
│     │              │                                     │           │
│     │              ▼                                     │           │
│     │         ┌─────────┐                                │           │
│     │         │ Schema  │ ← Valida entrada (Pydantic)    │           │
│     │         └────┬────┘                                │           │
│     │              │                                     │           │
│     │              ▼                                     │           │
│     │         ┌─────────┐     ┌─────────┐               │           │
│     │         │ Model   │ ──► │ SQLite  │ ← Dados locais │           │
│     │         └─────────┘     └─────────┘               │           │
│     │              │                                     │           │
│     │              ▼                                     │           │
│     │         ┌─────────┐     ┌─────────────┐           │           │
│     │         │ Service │ ──► │ TheMealDB   │ ← Receitas │           │
│     │         └────┬────┘     └─────────────┘           │           │
│     │              │                                     │           │
│     │              ▼                                     │           │
│     │         ┌─────────┐                                │           │
│     │         │ Schema  │ ← Valida saída                 │           │
│     │         └────┬────┘                                │           │
│     │              │                                     │           │
│     │   Response   │                                     │           │
│     │ ◄─────────── │                                     │           │
│     │              │                                     │           │
└──────────────────────────────────────────────────────────────────────┘
```

### Camadas da Aplicação

| Camada | Arquivos | Responsabilidade |
|--------|----------|------------------|
| **Routes** | `routes/*.py` | Definição de endpoints, injeção de dependências |
| **Schemas** | `schemas/*.py` | Validação de entrada/saída com Pydantic |
| **Models** | `models/*.py` | Mapeamento objeto-relacional (SQLAlchemy) |
| **Services** | `services/*.py` | Integração com APIs externas |
| **Database** | `database.py` | Configuração de conexão e sessão |
| **Config** | `config.py` | Variáveis de ambiente e configurações |
