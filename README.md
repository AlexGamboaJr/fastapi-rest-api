# FastAPI REST API

API REST completa com autenticação JWT, CRUD de usuários e produtos, construída com FastAPI e SQLAlchemy.

**Autor:** Alex Gamboa Junior · [github.com/AlexGamboaJr](https://github.com/AlexGamboaJr)

## Tecnologias

![Python](https://img.shields.io/badge/Python-3.12-blue) ![FastAPI](https://img.shields.io/badge/FastAPI-0.111-green) ![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-orange) ![Docker](https://img.shields.io/badge/Docker-ready-blue) ![JWT](https://img.shields.io/badge/JWT-Auth-purple)

- **FastAPI** — framework web de alta performance
- **SQLAlchemy** — ORM com suporte a SQLite e PostgreSQL
- **JWT** — autenticação segura com python-jose + bcrypt
- **Docker** — containerização e deploy simplificado
- **Pydantic v2** — validação de dados

## Funcionalidades

- Registro e login de usuários com JWT
- CRUD completo de usuários (admin pode gerenciar todos)
- CRUD completo de produtos com controle de estoque
- Documentação automática em `/docs` (Swagger) e `/redoc`
- Soft delete (desativação sem remoção do banco)

## Endpoints

| Método | Rota | Descrição | Auth |
|--------|------|-----------|------|
| POST | `/auth/register` | Cadastro de usuário | ❌ |
| POST | `/auth/login` | Login — retorna JWT | ❌ |
| GET | `/auth/me` | Dados do usuário logado | ✅ |
| GET | `/users/` | Listar usuários | ✅ |
| GET | `/users/{id}` | Buscar usuário | ✅ |
| PUT | `/users/{id}` | Atualizar usuário | ✅ |
| DELETE | `/users/{id}` | Remover usuário | ✅ |
| GET | `/products/` | Listar produtos | ❌ |
| POST | `/products/` | Criar produto | ✅ |
| PUT | `/products/{id}` | Atualizar produto | ✅ |
| DELETE | `/products/{id}` | Remover produto | ✅ |

## Como rodar

### Sem Docker

```bash
git clone https://github.com/AlexGamboaJr/fastapi-rest-api
cd fastapi-rest-api

python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

pip install -r requirements.txt

cp .env.example .env
uvicorn main:app --reload
```

Acesse: `http://localhost:8000/docs`

### Com Docker

```bash
docker-compose up --build
```

## Variáveis de ambiente

```env
DATABASE_URL=sqlite:///./app.db
SECRET_KEY=sua-chave-secreta
```

Para usar PostgreSQL: `DATABASE_URL=postgresql://user:password@localhost/dbname`

## Estrutura

```
fastapi-rest-api/
├── main.py           # Aplicação FastAPI
├── database.py       # Conexão SQLAlchemy
├── models.py         # Modelos de banco (User, Product)
├── schemas.py        # Schemas Pydantic
├── auth.py           # JWT e utilitários de autenticação
├── routers/
│   ├── auth.py       # Rotas de autenticação
│   ├── users.py      # CRUD de usuários
│   └── products.py   # CRUD de produtos
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```
