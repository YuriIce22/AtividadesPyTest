import pytest
from classificar_idade import classificar_idade

@pytest.mark.crianca
def test_idade_crianca():
    assert classificar_idade(10) == 'Criança'

@pytest.mark.adolecente
def test_idade_adolecente():
    assert classificar_idade(15) == 'Adolecente'

@pytest.mark.adulto
def test_idade_adulto():
    assert classificar_idade(24) == 'Adulto'

@pytest.mark.idoso
def test_idade_idoso():
    assert classificar_idade(68) == 'Idoso'