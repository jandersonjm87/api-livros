# ============================================================
#  routers/livros.py — Endpoints da API
#  Cada função aqui é uma rota acessível pelo cliente
# ============================================================

from fastapi import APIRouter, HTTPException, Query
from app.schemas import LivroEntrada, LivroAtualizacao, LivroSaida
from app import crud
from typing import List, Optional

router = APIRouter()


# ── POST /livros ──────────────────────────────────────────
@router.post("/", response_model=LivroSaida, status_code=201)
def cadastrar_livro(dados: LivroEntrada):
    """
    Cadastra um novo livro na estante.

    - **titulo**: obrigatório
    - **autor**: obrigatório
    - **status**: nao_lido | lendo | finalizado (padrão: nao_lido)
    - **avaliacao**: nota de 1 a 5 (opcional, só faz sentido pra livros finalizados)
    """
    try:
        return crud.cadastrar_livro(dados)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


# ── GET /livros ───────────────────────────────────────────
@router.get("/", response_model=List[LivroSaida])
def listar_livros(
    status: Optional[str] = Query(None, description="Filtra por status: nao_lido | lendo | finalizado")
):
    """
    Lista todos os livros da estante.
    Use ?status=finalizado para ver só os lidos, ?status=lendo para os em andamento, etc.
    """
    return crud.listar_livros(status)


# ── GET /livros/{id} ──────────────────────────────────────
@router.get("/{livro_id}", response_model=LivroSaida)
def buscar_livro(livro_id: int):
    """Busca um livro específico pelo ID."""
    livro = crud.buscar_livro_por_id(livro_id)
    if not livro:
        raise HTTPException(status_code=404, detail="Livro não encontrado na estante")
    return livro


# ── PATCH /livros/{id} ────────────────────────────────────
@router.patch("/{livro_id}", response_model=LivroSaida)
def atualizar_livro(livro_id: int, dados: LivroAtualizacao):
    """
    Atualiza as informações de um livro.
    Envie apenas os campos que deseja alterar.

    Exemplos:
    - Começou a ler: {"status": "lendo"}
    - Terminou e avaliou: {"status": "finalizado", "avaliacao": 5}
    """
    try:
        livro = crud.atualizar_livro(livro_id, dados)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    if not livro:
        raise HTTPException(status_code=404, detail="Livro não encontrado na estante")
    return livro


# ── DELETE /livros/{id} ───────────────────────────────────
@router.delete("/{livro_id}", status_code=204)
def deletar_livro(livro_id: int):
    """Remove um livro da estante permanentemente."""
    if not crud.deletar_livro(livro_id):
        raise HTTPException(status_code=404, detail="Livro não encontrado na estante")
