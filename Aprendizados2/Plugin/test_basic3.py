from funcoes import*

def test_email_valido():
    assert email_valido("exemplodominio.com") is True
    assert email_valido("exemplo.com")

# def test_dividir():
#    assert dividir(4,2) == 2
#    assert dividir(4,0) is None

# pip install pytes-cov
# Rodar: python -m pytest --cov=funcoes test_basic3.py
