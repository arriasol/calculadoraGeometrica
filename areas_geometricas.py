# ##############################
# areas_geometricas.py
# ##############################

# ########################################################
# Este módulo reúne las funciones para calcular áreas.
# Cada función recibe las medidas necesarias y devuelve
# el área calculada. No muestra mensajes por pantalla.
# ########################################################

import math # Módulo estándar: permite utilizar math.pi.

def area_rectangulo(base, altura):
    """Devuelve el área de un rectángulo."""
    if not isinstance(base, (int,float)):
        raise TypeError("La base debe ser un número entero o decimal")
    if not isinstance(altura, (int,float)):
        raise TypeError("La altura debe ser un número entero o decimal")
    if base <= 0 or altura <=0:
        raise ValueError("La base y la altura deben ser mayor de cero")
    return base * altura

def area_cuadrado(lado):
    """Devuelve el área de un cuadrado."""
    if not isinstance(lado, (int,float)):
        raise TypeError("El lado debe ser un número entero o decimal") 
    if lado <= 0:
        raise ValueError("El lado debe ser mayor de cero")       
    return lado * lado

def area_circulo(radio):
    """Devuelve el área de un círculo."""
    if not isinstance(radio, (int,float)):
        raise TypeError("El radio debe ser un número entero o decimal")  
    if radio <= 0:
        raise ValueError("El radio debe ser mayor de cero")     
    return math.pi * radio ** 2