import pytest

def soma_dobro(numeros):
    return sum(x * 2 for x in numeros)


@pytest.fixture(scope="function")
def lista():
    return [2, 3, 10], []


def test_1(lista):
    resultado = soma_dobro(lista[0])
    assert resultado == 30, "A soma do dobro dos números não é igual a 30"

def test_2(lista):
    resultado = soma_dobro(lista[1])
    assert resultado == 0, "A soma do dobro dessa lista não é vazia"



