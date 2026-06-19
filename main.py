from fastapi import FastAPI
from contextlib import asynccontextmanager
from database import engine, Base
from routers import auth as auth_router, users, products

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(
    title="FastAPI REST API",
    description="API REST completa com autenticação JWT, CRUD de usuários e produtos — Alex Gamboa Junior",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(auth_router.router, prefix="/auth", tags=["Autenticação"])
app.include_router(users.router, prefix="/users", tags=["Usuários"])
app.include_router(products.router, prefix="/products", tags=["Produtos"])

@app.get("/")
def root():
    return {
        "projeto": "FastAPI REST API",
        "autor": "Alex Gamboa Junior",
        "github": "https://github.com/AlexGamboaJr",
        "docs": "/docs",
        "status": "online"
    }

@app.get("/health")
def health():
    return {"status": "ok"}
