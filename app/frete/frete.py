def classificar_frete(peso_kg: float, regiao: str, premium: bool) -> str:
    if peso_kg <= 0:
        return "invalido"

    if regiao not in ["local", "estadual", "nacional"]:
        return "regiao invalida"

    if premium and regiao == "local":
        return "frete gratis"

    if peso_kg <= 3 and regiao == "local":
        return "frete reduzido"

    return "frete padrao"