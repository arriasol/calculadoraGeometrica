# Calculadora Geométrica
Calculadora de áreas geométricas en Python

Aplicación de consola en Python para calcular el área de distintas figuras geométricas, desarrollada siguiendo el flujo de trabajo **GitHub Flow** con ramas y Pull Requests.


## Funcionalidades

El programa muestra un menú interactivo en consola que se repite hasta seleccionar la opción de salir (`0`):

1. **Rectángulo**: calcula el área a partir de la base y la altura.
2. **Cuadrado**: calcula el área a partir de la longitud del lado.
3. **Círculo**: calcula el área a partir del radio.
0. **Salir**: finaliza la aplicación.

El programa valida los datos y  a su vez realiza un control de excepciones que permite controlar entradas incorrectas, tipos de datos no válidos y dimensiones iguales o inferiores a cero.

## Estructura del proyecto

```text
calculadoraGeometrica/
├── areas_geometricas.py
├── principal.py
├── requirements.txt
├── README.md
└── tests/
    ├── test_areas_geometricas.py
    └── test_principal.py
```
- `.gitignore`: excluye archivos locales o generados automáticamente como caché de Python o entornos virtuales.
- `areas_geometricas.py`: módulo propio con las funciones de cálculo (`area_rectangulo`, `area_cuadrado` y `area_circulo`), que incluye validaciones y excepciones.
- `principal.py`: punto de entrada al menú, lectura de datos, gestión de errores y llamada a las diferentes funciones de cálculo del módulo de áreas.
- `requirements.txt`: contiene las dependencias necesarias para ejecutar las pruebas.
- `README.md`: documentación del proyecto y guía de uso.
- `tests/`: contiene las pruebas automatizadas con `pytest`.
- `test_areas_geometricas.py`: Contiene las pruebas realizadas en la áreas geométricas.
- `test_principal.py`: Contiene las pruebas realizadas en el menú principal.

## Requisitos e instalación

- **Python 3** instalado en el equipo, utiliza el módulo estándar `math` y `pytest` para realizar las pruebas automatizadas.

### 1. Clonar el repositorio desde GitHub:

```bash
git clone [https://github.com/arriasol/calculadoraGeometrica.git](https://github.com/arriasol/calculadoraGeometrica.git)
cd calculadoraGeometrica
```

### 2. Creación del entorno virtual:


```bash
python -m venv .venv
```

### 3. Activación del entorno virtual

En Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

En Linux o Mac:

```bash
source .venv/bin/activate
```

### 4. Instalación de las dependencias

```bash
python -m pip install -r requirements.txt
```

## Uso

Ejecuta el programa principal desde la carpeta del proyecto:

```bash
python principal.py
```

La aplicación muestra el menú y solicita los datos necesarios para llevar acabo el cálculo escogido.


## Realización de las pruebas

Para realizar todas las pruebas automatizadas:

```bash
python -m pytest -v
```

Para realizar únicamente las pruebas de las funciones geométricas:

```bash
python -m pytest tests/test_areas_geometricas.py -v
```

Para realizar únicamente las pruebas del programa principal:

```bash
python -m pytest tests/test_principal.py -v
```

Las pruebas comprueban los cálculos correctos, la validación de dimensiones, los tipos de datos incorrectos y la gestión de errores del menú y de la aplicación.

## Finalización el entorno virtual

Al finalizar el trabajo, se puede salir del entorno virtual con:

```powershell
deactivate
```

