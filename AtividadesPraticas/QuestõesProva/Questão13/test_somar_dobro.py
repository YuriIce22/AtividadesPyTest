import pytest
from dobro import somar_dobro


@pytest.fixture(scope="function")
def lista_numeros():
    return [4, 6, 15], []


def test_soma_nao_igual(lista_numeros):
    resultado = somar_dobro(lista_numeros[0])
    assert resultado == 50, "A soma dos números dobrados não é igual a 50"

def test_soma_nao_vazia(lista_numeros):
    resultado = somar_dobro(lista_numeros[1])
    assert resultado == 1, "A soma dos números dobrados da lista não é vazia"

def test_soma_vazia(lista_numeros):
    resultado = somar_dobro(lista_numeros[1])
    assert resultado == 0, "A soma dos números dobrados da lista não é vazia"