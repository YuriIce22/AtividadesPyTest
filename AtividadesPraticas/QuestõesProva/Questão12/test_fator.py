import pytest
from fatorial import fatorial

@pytest.mark.parametrize("n, esperado", [
    (0, 1), (1,1), (-1, None), (6,720), (7, 5040), (-4, 10)
])

def test_fatorial(n, esperado):
    if n < 0:
        raise ValueError("O número tem que ser positivo!")
    else:
        assert fatorial(n) == esperado