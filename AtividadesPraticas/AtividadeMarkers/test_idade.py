import pytest
from classifica_idade import classifica_idade
import time

@pytest.mark.crianca
def test_idade_crianca():
    time.sleep(1)
    assert classifica_idade(10) == 'Criança'

@pytest.mark.adolecente
def test_idade_adolecente():
    time.sleep(1)
    assert classifica_idade(15) == 'Adolecente'

@pytest.mark.adulto
def test_idade_adulto():
    time.sleep(1)
    assert classifica_idade(24) == 'Adulto'

@pytest.mark.idoso
def test_idade_idoso():
    time.sleep(1)
    assert classifica_idade(68) == 'Idoso'