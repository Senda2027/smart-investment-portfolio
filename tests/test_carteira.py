import pytest
from modules.carteira import resumo
from modules.analise import concentracao

def test_resumo():
    r = resumo([{"nome":"A", "categoria":"ETF", "quantidade":2, "preco_medio":10, "preco_atual":12}])
    assert r["investido"] == 20
    assert r["atual"] == 24
    assert r["rentabilidade_pct"] == pytest.approx(20)

def test_carteira_vazia():
    assert resumo([])["atual"] == 0
    assert concentracao([]) == (None, 0.0)
