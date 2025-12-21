# Flask API com Redis Cache

API REST construída com Flask, utilizando **Redis** como camada de cache e **SQLite** como banco de dados principal.

## Features

- **Cache com Redis** - Consultas são armazenadas em cache com TTL de 60s
- **SQLite** - Persistência de dados leve e eficiente
- **Arquitetura Limpa** - Separação de responsabilidades com Repository Pattern
- **Interfaces** - Contratos bem definidos para repositórios

## Arquitetura

O projeto segue os princípios de **Clean Architecture**, separando responsabilidades em camadas independentes e facilitando testes e manutenção.

```
src/
├── data/                   # Casos de uso (business logic)
├── http_types/             # DTOs de Request/Response
├── main/
│   ├── composer/           # Injeção de dependências
│   ├── routes/             # Rotas da API
│   └── server/             # Configuração Flask
└── models/
    ├── redis/              # Repositório Redis
    └── sqlite/             # Repositório SQLite
```

### Detalhamento das Camadas

**`src/data/`** - Camada de casos de uso onde reside a lógica de negócio. Contém classes como `ProductCreator` e `ProductFinder` que orquestram as operações entre cache e banco de dados.

**`src/http_types/`** - Objetos de transferência de dados (DTOs) que padronizam as requisições (`HttpRequest`) e respostas (`HttpResponse`) da API, desacoplando a lógica de negócio do framework.

**`src/main/composer/`** - Implementa o padrão **Composer/Factory** para injeção de dependências, instanciando os casos de uso com suas respectivas dependências (repositórios).

**`src/main/routes/`** - Define os endpoints da API utilizando Flask Blueprints, mantendo as rotas organizadas e modulares.

**`src/main/server/`** - Configurações do servidor Flask e registro de Blueprints.

**`src/models/`** - Camada de infraestrutura contendo os repositórios:
  - **`redis/`** - Implementação do cache com operações de leitura/escrita e suporte a TTL
  - **`sqlite/`** - Persistência de dados com queries ao banco SQLite
  - **`interfaces/`** - Contratos (Abstract Classes) que definem os métodos obrigatórios, permitindo inversão de dependência

**`init/`** - Scripts de inicialização do banco de dados, incluindo migrations e schema SQL.

## Tecnologias

- Python 3.x
- Flask
- Redis
- SQLite
- Pytest

## Como Executar

```bash
# Clone o repositório
git clone <repo-url>

# Instale as dependências
pip install -r requirements.txt

# Inicie o Redis (Docker)
docker run -d -p 6379:6379 redis

# Execute as migrations
python init/migrate.py

# Inicie o servidor
python run.py
```

A API estará disponível em `http://localhost:3000`

## Endpoints

| Método | Rota | Descrição |
|--------|------|-----------|
| `POST` | `/products/` | Criar produto |
| `GET` | `/products/<name>` | Buscar produto por nome |

### Exemplos

**Criar produto:**
```bash
curl -X POST http://localhost:3000/products/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Notebook", "price": 2500.00, "quantity": 10}'
```

**Buscar produto:**
```bash
curl http://localhost:3000/products/Notebook
```

**Response:**
```json
{
  "type": "PRODUCT",
  "count": 1,
  "attributes": {
    "id": 1,
    "name": "Notebook",
    "price": 2500.0,
    "quantity": 10
  }
}
```

## Fluxo de Cache

```
GET /products/{name}
       │
       ▼
┌─────────────┐    HIT     ┌───────────┐
│   Redis     │ ─────────► │  Response │
│   Cache     │            └───────────┘
└─────────────┘
       │ MISS
       ▼
┌─────────────┐
│   SQLite    │ ──► Salva no Redis (TTL: 60s)
│   Database  │
└─────────────┘
```
