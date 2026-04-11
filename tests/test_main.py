from laboratorio1_ia.main import entrenar_modelo, predecir


def test_modelo_aprueba():
    modelo = entrenar_modelo()
    assert predecir(modelo, 6) == 1


def test_modelo_desaprueba():
    modelo = entrenar_modelo()
    assert predecir(modelo, 1) == 0
