def analisar_credito(valor):
    if valor < 0:
        return "valor invalido"

    if valor < 400:
        return "credito negado"

    if valor <= 699:
        return "credito baixo"

    if valor <= 1000:
        return "credito alto"

    return "credito negado"