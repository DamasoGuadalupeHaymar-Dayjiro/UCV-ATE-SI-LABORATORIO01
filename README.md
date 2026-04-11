Laboratorio 1 - Sistemas Inteligentes

Descripción

Este proyecto implementa un entorno de desarrollo reproducible en Python utilizando **Poetry** y desarrolla un modelo básico de **Machine Learning** para predecir si un estudiante aprueba o desaprueba en función de sus horas de estudio.

---

Objetivo

* Configurar un entorno profesional con Poetry
* Implementar un modelo de clasificación
* Aplicar pruebas automatizadas con pytest

---

Tecnologías utilizadas

* Python 3.12
* Poetry
* scikit-learn
* pandas
* pytest

---

 Estructura del proyecto

```
laboratorio1_ia/
├── .venv/
├── pyproject.toml
├── poetry.lock
├── requirements.txt
├── src/
│   └── laboratorio1_ia/
│       ├── __init__.py
│       └── main.py
└── tests/
    └── test_main.py
```

---

🤖 Funcionamiento

El sistema utiliza un modelo de clasificación basado en **árboles de decisión (DecisionTreeClassifier)**.

### Datos de entrenamiento:

| Horas de estudio | Resultado  |
| ---------------- | ---------- |
| 1                | Desaprueba |
| 2                | Desaprueba |
| 3                | Desaprueba |
| 4                | Aprueba    |
| 5                | Aprueba    |
| 6                | Aprueba    |

El modelo aprende a partir de estos datos y luego realiza predicciones.

---

Ejecución del proyecto

1. Instalar dependencias:

```bash
poetry install
```

2. Ejecutar el programa:

```bash
poetry run python src/laboratorio1_ia/main.py
```

---

Pruebas automatizadas

Ejecutar pruebas:

```bash
poetry run pytest -v
```

Las pruebas verifican:

* Correcto funcionamiento del modelo
* Predicciones esperadas

---

Ejemplo de uso

Entrada:

```
Ingrese horas de estudio: 5
```

Salida:

```
El estudiante APRUEBA
```

---

Conceptos aplicados

* Entornos virtuales
* Gestión de dependencias
* Machine Learning básico
* Clasificación supervisada
* Pruebas automatizadas

---

Posibles mejoras

* Uso de datasets reales
* Implementación de otros algoritmos
* Visualización de datos
* Desarrollo de interfaz gráfica
* Implementación como API

---

Autor

**Damaso Guadalupe Haymar- Dayjiro**
Estudiante de Ingeniería de Sistemas

---

## 📌 Notas

Este proyecto fue desarrollado con fines académicos para el curso de **Sistemas Inteligentes**.
