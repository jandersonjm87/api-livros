# ============================================================
#  main.py — Ponto de entrada da aplicação
#  Aqui a API é criada e os módulos são conectados
# ============================================================

from fastapi import FastAPI
from app.database import criar_tabelas
from app.routers import livros

app = FastAPI(
    title="Minha Estante Virtual",
    description="API REST para gerenciar minha lista de leituras — desenvolvida por Janderson Maciel",
    version="1.0.0",
)

# Cria as tabelas no banco de dados ao iniciar
@app.on_event("startup")
def startup():
    criar_tabelas()

# Registra as rotas de livros
app.include_router(livros.router, prefix="/livros", tags=["Livros"])

# Rota raiz
@app.get("/")
def raiz():
    return {"mensagem": "Minha Estante Virtual está no ar! Acesse /docs para explorar a API."}
