def soma(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def test_soma_positivos():
    assert soma(2, 3) == 5

def test_soma_negativos():
    assert soma(-1, -1) == -2

def test_soma_misto():
    assert soma(-1, 1) == 0

def test_subtracao():
    assert subtracao(5, 3) == 2