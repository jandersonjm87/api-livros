# ============================================================
#  database.py — Configuração do banco de dados SQLite
#  O SQLite salva tudo em um arquivo local chamado livros.db
# ============================================================

import sqlite3
from datetime import datetime

BANCO = "livros.db"


def conectar():
    """Abre e retorna uma conexão com o banco de dados."""
    conn = sqlite3.connect(BANCO)
    conn.row_factory = sqlite3.Row  # Permite acessar colunas pelo nome
    return conn


def criar_tabelas():
    """Cria a tabela de livros caso ainda não exista."""
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS livros (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo     TEXT    NOT NULL,
            autor      TEXT    NOT NULL,
            status     TEXT    NOT NULL DEFAULT 'nao_lido',
            avaliacao  INTEGER,
            criado_em  TEXT    NOT NULL
        )
    """)
    conn.commit()

    # Insere os livros do Janderson como dados iniciais (só na primeira vez)
    cursor.execute("SELECT COUNT(*) FROM livros")
    total = cursor.fetchone()[0]

    if total == 0:
        agora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        livros_iniciais = [
            ("Ponto de Inflexão", "Flavio Augusto", "finalizado", 5, agora),
            ("Entendendo Algoritmos", "Aditya Y. Bhargava", "finalizado", 5, agora),
            ("Lógica de Programação", "Gley Fabiano Cardoso Xavier", "nao_lido", None, agora),
        ]
        cursor.executemany(
            "INSERT INTO livros (titulo, autor, status, avaliacao, criado_em) VALUES (?,?,?,?,?)",
            livros_iniciais
        )
        conn.commit()

    conn.close()
