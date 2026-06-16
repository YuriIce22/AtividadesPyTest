import pytest 

@pytest.fixture
def usuario():
    """retorna o usuário padrão"""
    return {"nome": "Denise", "idade": 30}

def test_usuario_nome(usuario):
    assert usuario["nome"] == "Denise"