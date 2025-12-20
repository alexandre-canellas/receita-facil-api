# ReceitaFacil API

API REST para busca e gerenciamento de receitas, construida com FastAPI.
Permite buscar receitas, salvar favoritos e gerenciar lista de compras.

## Funcionalidades

### Receitas
- Buscar receitas por nome
- Listar categorias de receitas
- Filtrar receitas por categoria
- Obter detalhes de receitas com ingredientes
- Obter receita aleatoria (Receita do Dia)

### Favoritos
- Adicionar receitas aos favoritos
- Listar receitas favoritas
- Remover receitas dos favoritos
- Verificar se uma receita e favorita

### Lista de Compras
- Adicionar itens manualmente
- Adicionar todos ingredientes de uma receita
- Marcar itens como comprados
- Remover itens da lista
- Limpar lista completa

### Usuarios
- Criar usuario
- Buscar usuario por ID ou email

## Tecnologias

- **Framework**: FastAPI
- **Banco de Dados**: SQLite com SQLAlchemy
- **Cliente HTTP**: HTTPX
- **Validacao**: Pydantic
- **Fonte de Dados**: [TheMealDB](https://www.themealdb.com/api.php)

## Requisitos

- Python 3.10+
- pip

## Instalacao

1. Clone o repositorio:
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

3. Instale as dependencias:
```bash
pip install -r requirements.txt
```

4. (Opcional) Crie um arquivo `.env` para configuracao personalizada:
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
O arquivo `docker-compose.yml` esta disponivel no repositorio do frontend.
Consulte o README do frontend para instrucoes completas.

## Documentacao da API

Apos iniciar, acesse a documentacao interativa:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Endpoints

### Health Check

| Metodo | Endpoint | Descricao |
|--------|----------|-----------|
| GET | `/` | Informacoes da API |
| GET | `/health` | Verificacao de saude |

### Receitas

| Metodo | Endpoint | Descricao |
|--------|----------|-----------|
| GET | `/recipes/search?name={termo}` | Buscar receitas por nome |
| GET | `/recipes/categories` | Listar todas as categorias |
| GET | `/recipes/category/{nome}` | Listar receitas por categoria |
| GET | `/recipes/random` | Obter receita aleatoria |
| GET | `/recipes/{id}` | Obter detalhes da receita por ID |

### Usuarios

| Metodo | Endpoint | Descricao |
|--------|----------|-----------|
| POST | `/users/` | Criar novo usuario |
| GET | `/users/{id}` | Buscar usuario por ID |
| GET | `/users/email/{email}` | Buscar usuario por email |

### Favoritos

| Metodo | Endpoint | Descricao |
|--------|----------|-----------|
| GET | `/favorites/?user_id={id}` | Listar favoritos do usuario |
| POST | `/favorites/` | Adicionar receita aos favoritos |
| DELETE | `/favorites/{id}` | Remover favorito por ID |
| GET | `/favorites/check/{recipe_id}?user_id={id}` | Verificar se receita e favorita |
| DELETE | `/favorites/recipe/{recipe_id}?user_id={id}` | Remover favorito pelo ID da receita |

### Lista de Compras

| Metodo | Endpoint | Descricao |
|--------|----------|-----------|
| GET | `/shopping-list/?user_id={id}` | Listar itens da lista |
| POST | `/shopping-list/` | Adicionar item a lista |
| PUT | `/shopping-list/{id}` | Atualizar item (ex: marcar comprado) |
| DELETE | `/shopping-list/{id}` | Remover item da lista |
| POST | `/shopping-list/add-recipe/{recipe_id}?user_id={id}` | Adicionar ingredientes de uma receita |
| DELETE | `/shopping-list/clear/?user_id={id}` | Limpar lista completa |

## Exemplos de Requisicoes

### Buscar receitas
```bash
curl "http://localhost:8000/recipes/search?name=chicken"
```

### Criar usuario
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
│   ├── main.py              # Aplicacao FastAPI
│   ├── config.py            # Configuracoes
│   ├── database.py          # Configuracao do banco de dados
│   ├── models/
│   │   ├── __init__.py
│   │   ├── usuario.py       # Modelo de usuario
│   │   ├── favorito.py      # Modelo de favoritos
│   │   └── item_compra.py   # Modelo de lista de compras
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── usuario.py       # Schemas de usuario
│   │   ├── favorito.py      # Schemas de favoritos
│   │   └── item_compra.py   # Schemas de lista de compras
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── recipes.py       # Endpoints de receitas
│   │   ├── usuarios.py      # Endpoints de usuarios
│   │   ├── favoritos.py     # Endpoints de favoritos
│   │   └── lista_compras.py # Endpoints de lista de compras
│   └── services/
│       └── themealdb.py     # Integracao com TheMealDB
├── instance/                # Banco SQLite (criado automaticamente)
├── Dockerfile               # Build da imagem Docker
├── .dockerignore            # Arquivos ignorados no build
├── requirements.txt
└── README.md
```

## Modelos de Dados

### Usuario
| Campo | Tipo | Descricao |
|-------|------|-----------|
| id | Integer | ID unico |
| nome | String | Nome do usuario |
| email | String | Email unico |
| criado_em | DateTime | Data de criacao |

### ReceitaFavorita
| Campo | Tipo | Descricao |
|-------|------|-----------|
| id | Integer | ID unico |
| usuario_id | Integer | ID do usuario |
| receita_id_externa | String | ID da receita no TheMealDB |
| nome_receita | String | Nome da receita |
| imagem_url | String | URL da imagem |
| categoria | String | Categoria da receita |
| adicionado_em | DateTime | Data de adicao |

### ItemCompra
| Campo | Tipo | Descricao |
|-------|------|-----------|
| id | Integer | ID unico |
| usuario_id | Integer | ID do usuario |
| ingrediente | String | Nome do ingrediente |
| quantidade | String | Quantidade |
| comprado | Boolean | Status de comprado |
| receita_origem | String | Receita de origem |
| criado_em | DateTime | Data de criacao |

## API Externa - TheMealDB

| Item | Detalhe |
|------|---------|
| **Nome** | TheMealDB |
| **URL Base** | `https://www.themealdb.com/api/json/v1/1/` |
| **Licenca** | Gratuita para uso pessoal/educacional |
| **Documentacao** | https://www.themealdb.com/api.php |

### Endpoints Utilizados

| Endpoint | Descricao |
|----------|-----------|
| `search.php?s={nome}` | Busca por nome |
| `lookup.php?i={id}` | Busca por ID |
| `categories.php` | Lista categorias |
| `filter.php?c={categoria}` | Filtra por categoria |
| `random.php` | Receita aleatoria |

## Licenca

MIT
