import pytest
from modules.finance import summary,simulate,concentration

def test_summary():
    assert summary([{'name':'A','category':'ETF','qty':2,'cost':10,'price':12}])[-1]==pytest.approx(20)
def test_empty():
    assert summary([])==(0,0,0,0)
    assert concentration([])==(None,0)
def test_simulation():
    assert simulate(100,10,0,1)[-1][1]==pytest.approx(220)
    with pytest.raises(ValueError):simulate(100,10,-100,1)
