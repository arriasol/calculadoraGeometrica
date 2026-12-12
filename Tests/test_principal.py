
# ##############################
# test_principal.py
# ##############################

# ########################################################
# Pruebas automatizadas del programa principal.
# Utilizamos monkeypatch para simular las entradas
# del usuario y capsys para capturar los mensajes.
# ########################################################

# Importamos el módulo principal que vamos probar.
import principal


# ##########################################
# 1. OPCIÓN DEL MENÚ INCORRECTA
# ##########################################

# 1. Introducir texto en lugar de una opción numérica del menú. 
# El programa deberá mostrar el error correspondiente y continuar.

def test_menu_opcion_incorrecta(monkeypatch, capsys):

    # Creamos una lista de entradas simuladas.
    # Primero introducimos "hola que tal" y después "0" para salir.
    # Creamos un iterador para obtener los valores uno 
    # detras del otro.
    valores = iter(["hola que tal", "0"])

    # Sustituimos la función input() por una función mokeypatch
    # que devuelve automáticamente los valores de entradas.
    # lambda _: next(valores):
    # retorna el siguiente valor simulado
    # cada vez que el programa llama a input().
    monkeypatch.setattr("builtins.input", lambda _: next(valores))

    # Ejecutamos la función main() del programa principal.
    principal.main()

    # capsys.readouterr()	
    # Captura el texto que el programa ha mostrado por pantalla.
    resultado = capsys.readouterr()

    # Comprobamos que aparece el mensaje de error
    # cuando introducimos texto en lugar de un número.
    assert "no es correcto" in resultado.out

    # Comprobamos que el programa continúa funcionando
    # y permite salir correctamente.
    assert "¡Hasta pronto!" in resultado.out


# ##########################################
# 2. DIMENSIÓN NEGATIVA
# ##########################################

# 2. Introducir una dimensión negativa. El programa deberá mostrar 
# un mensaje informativo, no calcular el área y regresar al menú.

def test_dimension_negativa(monkeypatch, capsys):

    # Simulamos los valores entrados por el usuario:
    # "4" selecciona el cuadrado.
    # "-4" introduce un lado negativo.
    # "0" permite salir del programa.
    # Creamos un iterador para obtener los valores uno 
    # detras del otro.
    valores= iter(["2", "-4", "0"])

    # Sustituimos la función input() por una función mokeypatch
    # que devuelve automáticamente los valores de entradas.
    # lambda _: next(valores):
    # retorna el siguiente valor simulado
    # cada vez que el programa llama a input().
    monkeypatch.setattr("builtins.input", lambda _: next(valores))

    # Ejecutamos el programa principal.
    principal.main()

    # capsys.readouterr()	
    # Captura el texto que el programa ha mostrado por pantalla.
    resultado = capsys.readouterr()

    # Comprobamos que aparece el mensaje de error
    # indicando que la dimensión debe ser mayor que cero.
    assert "mayor de cero" in resultado.out

    # Comprobamos que NO se muestra el resultado del área,
    # porque el valor introducido no es válido.
    assert "El área del cuadrado es:" not in resultado.out

    # Comprobamos que el programa continúa funcionando
    # y permite salir correctamente.
    assert "¡Hasta pronto!" in resultado.out


# ##########################################
# 3. CÁLCULO CORRECTO
# ##########################################

# 3. Introducir datos correctos y comprobar que 
# se muestra el resultado esperado.

def test_calculo_correcto(monkeypatch, capsys):

    # Simulamos los valores entrados por el usuario:
    # "1" selecciona el rectángulo.
    # "5" introduce la base.
    # "3" introduce la altura.
    # "0" permite salir del programa.
    # Creamos un iterador para obtener los valores uno 
    # detras del otro.
    valores = iter(["1", "5", "3", "0"])

    # Sustituimos la función input() por una función mokeypatch
    # que devuelve automáticamente los valores de entradas.
    # lambda _: next(valores):
    # retorna el siguiente valor simulado
    # cada vez que el programa llama a input().    
    monkeypatch.setattr("builtins.input", lambda _: next(valores))

    # Ejecutamos el programa principal.
    principal.main()

    # capsys.readouterr()	
    # Captura el texto que el programa ha mostrado por pantalla.
    resultado = capsys.readouterr()

    # Comprobamos que el área del rectángulo
    # se ha calculado correctamente: 5 * 3 = 15.
    assert "El área del rectángulo es: 15.00" in resultado.out

    # Comprobamos que el programa finaliza correctamente.
    assert "¡Hasta pronto!" in resultado.out
