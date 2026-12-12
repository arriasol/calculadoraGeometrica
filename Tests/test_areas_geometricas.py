

# ##############################
# test_areas_geometricas.py
# ##############################

# ########################################################
# Realizaremos la pruebas automátizadas de las funciones
# geométricas.
# ########################################################

# ########################################################
# Figura    
# Rectangulo --> realizamos 5 pruebas.
# Correcto, negativo, cero, tipo incorrecto y decimal.
# ########################################################
# Figura
# Cuadrado --> Realizamos 4 pruebas.
# Correcto, negativo, cero y tipo incorrecto.
# ########################################################
# Figura
# Circulo --> Realizamos 4 pruebas.
# Correcto, negativo, cero y tipo incorrecto.
# En total hemos realizado 13 pruebas.
# ########################################################


import pytest
import math

# Importamos el módulo areas_geometricas con sus respectivas funciones.
from areas_geometricas import area_rectangulo, area_cuadrado, area_circulo

# ##########################################
# PRUEBAS RECTÁNGULO
# ##########################################

# 1. Comprobar el cálculo correcto.
def test_area_rectangulo_correcto():
    resultado = area_rectangulo(5, 3)
    assert resultado == 15


# 2. Comprobar que una dimensión negativa da ValueError.
def test_area_rectangulo_negativo():
    with pytest.raises(ValueError, match="mayor de cero"):
        area_rectangulo(-5, 3)


# 3. Comprobar que una dimensión igual a cero da ValueError.
def test_area_rectangulo_cero():
    with pytest.raises(ValueError):
        area_rectangulo(5, 0)


# 4. Comprobar que un tipo incorrecto da TypeError.
def test_area_rectangulo_tipo_incorrecto():
    with pytest.raises(TypeError):
        area_rectangulo("cinco", 3)


# 5. Comprobar el cálculo con decimales.
def test_area_rectangulo_decimal():
    resultado = area_rectangulo(5.5, 3.5)
    assert resultado == pytest.approx(19.25)


# ##########################################
# PRUEBAS CUADRADO
# ##########################################

# 6. Comprobar el cálculo correcto.
def test_area_cuadrado_correcto():
    resultado = area_cuadrado(4)
    assert resultado == 16


# 7. Comprobar que un lado negativo da ValueError.
def test_area_cuadrado_negativo():
    with pytest.raises(ValueError, match="mayor de cero"):
        area_cuadrado(-4)


# 8. Comprobar que un lado igual a cero da ValueError.
def test_area_cuadrado_cero():
    with pytest.raises(ValueError):
        area_cuadrado(0)


# 9. Comprobar que un tipo incorrecto da TypeError.
def test_area_cuadrado_tipo_incorrecto():
    with pytest.raises(TypeError):
        area_cuadrado("cuatro")


# ##########################################
# PRUEBAS CÍRCULO
# ##########################################

# 10. Comprobar el cálculo correcto.
def test_area_circulo_correcto():
    resultado = area_circulo(2)
    assert resultado == pytest.approx(4 * math.pi)


# 11. Comprobar que un radio negativo da ValueError.
def test_area_circulo_negativo():
    with pytest.raises(ValueError, match="mayor de cero"):
        area_circulo(-2)


# 12. Comprobar que un radio igual a cero da ValueError.
def test_area_circulo_cero():
    with pytest.raises(ValueError):
        area_circulo(0)


# 13. Comprobar que un tipo incorrecto da TypeError.
def test_area_circulo_tipo_incorrecto():
    with pytest.raises(TypeError):
        area_circulo("dos")
