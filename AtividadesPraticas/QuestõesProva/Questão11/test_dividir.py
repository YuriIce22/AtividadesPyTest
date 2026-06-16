import pytest
from dividir import dividir

def test_divisao_funcional():
    with pytest.raises(ValueError):
        dividir(10,0)
