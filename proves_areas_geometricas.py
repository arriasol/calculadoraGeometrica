from areas_geometricas import area_rectangulo, area_cuadrado, area_circulo

r = area_rectangulo(8, 5)  # 40
r1 = area_cuadrado(8)       # 64
r2 = area_circulo(6)        # 113.09733552923255

print(r)
print(r1)
print(r2)


try:
    area_cuadrado("uno")
except TypeError as e:
    print("Error de tipo:", e)

try:
    area_cuadrado(-6)
except ValueError as e:
    print("Error de valor:", e)

try:
    area_circulo(0)
except ValueError as e:
    print("Error de valor:", e)