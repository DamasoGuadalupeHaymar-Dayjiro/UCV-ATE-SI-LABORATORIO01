from sklearn.tree import DecisionTreeClassifier


def entrenar_modelo():
    # Datos de ejemplo
    # [horas de estudio]
    X = [[1], [2], [3], [4], [5], [6]]

    # 0 = desaprueba, 1 = aprueba
    y = [0, 0, 0, 1, 1, 1]

    modelo = DecisionTreeClassifier()
    modelo.fit(X, y)

    return modelo


def predecir(modelo, horas: int):
    return modelo.predict([[horas]])[0]


def main():
    print("=== Modelo de IA: Aprobación de estudiantes ===")

    modelo = entrenar_modelo()

    horas = int(input("Ingrese horas de estudio: "))
    resultado = predecir(modelo, horas)

    if resultado == 1:
        print("El estudiante APRUEBA")
    else:
        print("El estudiante DESAPRUEBA")


if __name__ == "__main__":
    main()
