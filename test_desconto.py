from calcular_desconto import calcular_desconto


# ==================================================
# TESTES DE PARTIÇÃO DE EQUIVALÊNCIA
# ==================================================

def test_crianca_dia_util():
    assert calcular_desconto(10, True) == 20.0

    
def test_crianca_final_semana():
    assert calcular_desconto(10, False) == 30.0


def test_adulto_dia_util():
    assert calcular_desconto(30, True) == 36.0


def test_adulto_final_semana():
    assert calcular_desconto(30, False) == 40.0


def test_idoso_dia_util():
    assert calcular_desconto(65, True) == 20.0


def test_idoso_final_semana():
    assert calcular_desconto(65, False) == 20.0


# ==================================================
# TESTES DE VALOR DE FRONTEIRA
# Fronteiras: 12/13 e 59/60
# ==================================================

def test_fronteira_12_dia_util():
    assert calcular_desconto(12, True) == 20.0


def test_fronteira_13_dia_util():
    assert calcular_desconto(13, True) == 36.0


def test_fronteira_59_dia_util():
    assert calcular_desconto(59, True) == 36.0


def test_fronteira_60_dia_util():
    assert calcular_desconto(60, True) == 20.0


def test_fronteira_12_final_semana():
    assert calcular_desconto(12, False) == 30.0


def test_fronteira_13_final_semana():
    assert calcular_desconto(13, False) == 40.0


def test_fronteira_59_final_semana():
    assert calcular_desconto(59, False) == 40.0


def test_fronteira_60_final_semana():
    assert calcular_desconto(60, False) == 20.0