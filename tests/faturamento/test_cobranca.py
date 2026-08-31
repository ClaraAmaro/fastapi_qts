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
        "PLATINA",
    ],
)
def test_planos_invalidos(plano):
    resultado = processar_cobranca(100, plano, 0)

    assert resultado == -2.0

@pytest.mark.parametrize(
    "plano, esperado",
    [
        ("BASICO", 100.00),
        ("PREMIUM", 90.00),
        ("EMPRESARIAL", 80.00),
    ],
)
def test_desconto_por_plano(plano, esperado):
    resultado = processar_cobranca(100, plano, 0)

    assert resultado == esperado

@pytest.mark.parametrize(
    "plano",
    [
        "basico",
        "premium",
        "empresarial",
        " PREMIUM ",
    ],
)
def test_normalizacao_do_plano(plano):
    resultado = processar_cobranca(100, plano, 0)

    assert resultado > 0


def test_atraso_1_dia():
    resultado = processar_cobranca(100, "BASICO", 1)

    assert resultado == 105.50


def test_atraso_30_dias():
    resultado = processar_cobranca(100, "BASICO", 30)

    assert resultado == 120.00


def test_atraso_31_dias():
    resultado = processar_cobranca(100, "BASICO", 31)

    assert resultado == 156.00


def test_atraso_com_desconto():
    resultado = processar_cobranca(100, "PREMIUM", 10)

    assert resultado == 99.50


def test_tempo_execucao():
    inicio = time.perf_counter()
    processar_cobranca(100, "PREMIUM", 10)
    fim = time.perf_counter()
    tempo = fim - inicio

    assert tempo < 0.1