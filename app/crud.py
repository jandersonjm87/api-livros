# ============================================================
#  crud.py — Operações no banco de dados
#  CRUD = Create, Read, Update, Delete
#  Cada função aqui representa uma ação no banco
# ============================================================

from datetime import datetime
from app.database import conectar
from app.schemas import LivroEntrada, LivroAtualizacao, STATUS_VALIDOS


def cadastrar_livro(dados: LivroEntrada) -> dict:
    """Cadastra um novo livro e retorna ele com o ID gerado."""
    if dados.status not in STATUS_VALIDOS:
        raise ValueError(f"Status inválido. Use: {STATUS_VALIDOS}")

    conn = conectar()
    cursor = conn.cursor()
    agora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute(
        "INSERT INTO livros (titulo, autor, status, avaliacao, criado_em) VALUES (?,?,?,?,?)",
        (dados.titulo, dados.autor, dados.status, dados.avaliacao, agora),
    )
    conn.commit()
    livro_id = cursor.lastrowid
    conn.close()
    return buscar_livro_por_id(livro_id)


def listar_livros(status: str = None) -> list:
    """
    Retorna todos os livros.
    Se informar o status, filtra por ele (ex: 'finalizado', 'lendo', 'nao_lido').
    """
    conn = conectar()
    cursor = conn.cursor()
    if status:
        cursor.execute("SELECT * FROM livros WHERE status = ? ORDER BY id DESC", (status,))
    else:
        cursor.execute("SELECT * FROM livros ORDER BY id DESC")
    livros = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return livros


def buscar_livro_por_id(livro_id: int) -> dict:
    """Retorna um livro pelo ID, ou None se não existir."""
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM livros WHERE id = ?", (livro_id,))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None


def atualizar_livro(livro_id: int, dados: LivroAtualizacao) -> dict:
    """
    Atualiza apenas os campos informados.
    Os campos não enviados ficam como estão no banco.
    """
    livro = buscar_livro_por_id(livro_id)
    if not livro:
        return None

    if dados.status and dados.status not in STATUS_VALIDOS:
        raise ValueError(f"Status inválido. Use: {STATUS_VALIDOS}")

    novo_titulo = dados.titulo if dados.titulo is not None else livro["titulo"]
    novo_autor = dados.autor if dados.autor is not None else livro["autor"]
    novo_status = dados.status if dados.status is not None else livro["status"]
    nova_avaliacao = dados.avaliacao if dados.avaliacao is not None else livro["avaliacao"]

    conn = conectar()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE livros SET titulo=?, autor=?, status=?, avaliacao=? WHERE id=?",
        (novo_titulo, novo_autor, novo_status, nova_avaliacao, livro_id),
    )
    conn.commit()
    conn.close()
    return buscar_livro_por_id(livro_id)


def deletar_livro(livro_id: int) -> bool:
    """Remove um livro. Retorna True se removeu, False se não encontrou."""
    if not buscar_livro_por_id(livro_id):
        return False
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM livros WHERE id = ?", (livro_id,))
    conn.commit()
    conn.close()
    return True
