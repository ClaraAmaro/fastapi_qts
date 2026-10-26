VALOR_BONUS_OURO = 120.0
VALOR_BONUS_PADRAO = 50.0
LIMITE_MINIMO_OURO = 50
LIMITE_MINIMO_PADRAO = 20

def calcular_bonus_entregador(total_entregas: int) -> float:
    """CALCULA A BONIFICAÇÃO FINANCEIRA DE ACORDO COM A QUANTIDADE DE ENTREGAS"""
    if total_entregas < 0:
        return 0.0
    
    if total_entregas >= 50:
        return 50.0
    if total_entregas >= 20:
        return 50.0
    return 0.0
    