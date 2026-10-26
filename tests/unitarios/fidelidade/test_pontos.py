from app.fidelidade.pontos import calcular_pontos_compra


def test_compra_comum_de_cinquenta_reais_gera_cinco_pontos():
    # Regra base: cada 10 reais gastos geram 1 ponto
    resultado = calcular_pontos_compra(valor_gasto=50.0, categoria="padrao")
    assert resultado == 5

def test_compra_com_valor_zero_ou_negativo_gera_zero_pontos():
    assert calcular_pontos_compra(valor_gasto=0.0, categoria="padrao") == 0
    assert calcular_pontos_compra(valor_gasto=-25.0, categoria="padrao") == 0