import os
import sqlite3
from pathlib import Path

DB_PATH = Path(os.environ.get("PORTFOLIO_DB", str(Path(__file__).resolve().parent / "investimentos.db")))

def connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    with connect() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS ativos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL, categoria TEXT NOT NULL,
            quantidade REAL NOT NULL CHECK(quantidade > 0),
            preco_medio REAL NOT NULL CHECK(preco_medio >= 0),
            preco_atual REAL NOT NULL CHECK(preco_atual >= 0)
        )""")

def listar():
    with connect() as con:
        return [dict(r) for r in con.execute("SELECT * FROM ativos ORDER BY nome, id")]

def adicionar(nome, categoria, quantidade, preco_medio, preco_atual):
    if not nome.strip() or quantidade <= 0 or min(preco_medio, preco_atual) < 0:
        raise ValueError("Dados inválidos para o ativo")
    with connect() as con:
        con.execute("INSERT INTO ativos(nome,categoria,quantidade,preco_medio,preco_atual) VALUES(?,?,?,?,?)",
                    (nome.strip(), categoria, quantidade, preco_medio, preco_atual))

def atualizar(id_, nome, categoria, quantidade, preco_medio, preco_atual):
    if not nome.strip() or quantidade <= 0 or min(preco_medio, preco_atual) < 0:
        raise ValueError("Dados inválidos para o ativo")
    with connect() as con:
        con.execute("UPDATE ativos SET nome=?, categoria=?, quantidade=?, preco_medio=?, preco_atual=? WHERE id=?",
                    (nome.strip(), categoria, quantidade, preco_medio, preco_atual, id_))

def excluir(id_):
    with connect() as con:
        con.execute("DELETE FROM ativos WHERE id=?", (id_,))

def demo():
    if listar():
        return False
    exemplos = [("Tesouro IPCA+", "Renda fixa", 3, 1000, 1050),
                ("ETF Brasil", "ETF", 12, 110, 118),
                ("FII Exemplo", "FII", 20, 95, 91),
                ("Ação Exemplo", "Ações", 8, 40, 45)]
    for row in exemplos:
        adicionar(*row)
    return True
