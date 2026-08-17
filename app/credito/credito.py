def analisar_credito(valor):
    if valor < 0:
        return "Valor inválido"
    
    if valor < 400:
        return "Crédito negado"
    
    if valor <= 699:
        return "Crédito aprovado - limite baixo"
    
    if valor <= 1000:
        return "Crédito aprovado - limite alto"
    
    return "Crédito negado"