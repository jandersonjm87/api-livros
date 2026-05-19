# ============================================================
#  schemas.py — Modelos de validação dos dados
#  O FastAPI usa esses modelos pra garantir que os dados
#  enviados e recebidos estejam no formato correto
# ============================================================

from pydantic import BaseModel, Field
from typing import Optional


# Status possíveis de um livro
STATUS_VALIDOS = ["nao_lido", "lendo", "finalizado"]


class LivroEntrada(BaseModel):
    """Dados necessários para CADASTRAR um livro."""
    titulo: str = Field(..., min_length=1, max_length=150, example="Ponto de Inflexão")
    autor: str = Field(..., min_length=1, max_length=100, example="Flavio Augusto")
    status: Optional[str] = Field("nao_lido", example="nao_lido")
    avaliacao: Optional[int] = Field(None, ge=1, le=5, example=5)


class LivroAtualizacao(BaseModel):
    """Dados para ATUALIZAR um livro — todos os campos são opcionais."""
    titulo: Optional[str] = Field(None, min_length=1, max_length=150)
    autor: Optional[str] = Field(None, min_length=1, max_length=100)
    status: Optional[str] = None
    avaliacao: Optional[int] = Field(None, ge=1, le=5)


class LivroSaida(BaseModel):
    """Formato de resposta ao retornar um livro."""
    id: int
    titulo: str
    autor: str
    status: str
    avaliacao: Optional[int]
    criado_em: str

    class Config:
        orm_mode = True
