import pytest
from fatorial import fatorial

@pytest.mark.parametrize("n, esperado", [
    (0, 1), (1,1), (5, 120), (-1, None), (-4, 10)
])
def test_fatorial(n, esperado):
        if n < 0:
             raise ValueError("Número não pode ser negativo")
        else:
            assert fatorial(n) == esperado