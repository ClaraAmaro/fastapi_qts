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