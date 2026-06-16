import pytest
from dividir import dividir

def test_dividir_por_zero():
    with pytest.raises(ValueError):
        dividir(10,0)


