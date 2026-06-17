def calcular_desconto(idade: int, dia_util: bool) -> float:
    preco_base = 40.0

    if idade <= 12:
        if dia_util:
            return preco_base * 0.5
        else:
            return preco_base * 0.75

    elif idade >= 60:
        return preco_base * 0.5

    else:  # 13 a 59 anos
        if dia_util:
            return preco_base * 0.9
        else:
            return preco_base