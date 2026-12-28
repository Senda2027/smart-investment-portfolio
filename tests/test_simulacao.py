import pytest
from modules.simulacao import simular

def test_aportes_sem_juros():
    assert simular(100, 10, 0, 1)[-1]["saldo"] == 220

def test_taxa_invalida():
    with pytest.raises(ValueError):
        simular(100, 10, -100, 1)
