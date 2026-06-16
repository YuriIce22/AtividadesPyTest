import pytest
from calcula_total import calcule_total

@pytest.mark.parametrize("preco", [10.00, 50.00, 100.00])
@pytest.mark.parametrize("taxa_de_desconto", [0, 0.1, 0.25])
@pytest.mark.parametrize("taxa_de_imposto", [0, 0.05, 0.1])

def test_calculo_total(preco, taxa_de_desconto, taxa_de_imposto):
    excepted_discount = preco * taxa_de_desconto
    expected_tax = (preco - excepted_discount) * taxa_de_imposto
    expected_total = preco - excepted_discount + expected_tax == round(expected_total, 2)