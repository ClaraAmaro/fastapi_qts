import time
import pytest

from app.faturamento.cobranca import processar_cobranca


@pytest.mark.parametrize(
    "valor_base, dias_atraso",
    [
        (0, 0),
        (-10, 0),
        (100, -1),
    ],
)
def test_entradas_invalidas(valor_base, dias_atraso):
    resultado = processar_cobranca(valor_base, "BASICO", dias_atraso)

    assert resultado == -1.0

@pytest.mark.parametrize(
    "plano",
    [
        "",
        "INVALIDO",
        "PLATOINA",
    ],
)
def test_planos_invalidos(plano):
    resultado = processar_cobranca(100, plano, 0)

    assert resultado == -2.0