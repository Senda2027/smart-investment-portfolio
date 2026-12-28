import sqlite3
from pathlib import Path
DB=Path(__file__).parent/'portfolio.db'
def connect():
    c=sqlite3.connect(DB);c.row_factory=sqlite3.Row;return c
def init():
    with connect() as c:c.execute('CREATE TABLE IF NOT EXISTS assets(id INTEGER PRIMARY KEY, name TEXT NOT NULL, category TEXT NOT NULL, qty REAL NOT NULL CHECK(qty>0), cost REAL NOT NULL CHECK(cost>=0), price REAL NOT NULL CHECK(price>=0))')
def all_assets():
    with connect() as c:return [dict(x) for x in c.execute('SELECT * FROM assets ORDER BY name')]
def save(name,category,qty,cost,price,id=None):
    if not name.strip() or qty<=0 or min(cost,price)<0:raise ValueError('Invalid asset')
    with connect() as c:
        if id is None:c.execute('INSERT INTO assets(name,category,qty,cost,price) VALUES(?,?,?,?,?)',(name.strip(),category,qty,cost,price))
        else:c.execute('UPDATE assets SET name=?,category=?,qty=?,cost=?,price=? WHERE id=?',(name.strip(),category,qty,cost,price,id))
def delete(id):
    with connect() as c:c.execute('DELETE FROM assets WHERE id=?',(id,))
def demo():
    if all_assets():return False
    for a in [('Tesouro Exemplo','Renda fixa',4,950,1000),('ETF Exemplo','ETF',15,105,117),('FII Exemplo','FII',22,92,97),('Acao Exemplo','Ações',30,35,39)]:save(*a)
    return True
