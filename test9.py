a = 15
b = 17
c = 13

# Comparaciones, se pueden poner más comparaciones en la misma línea aunque no es recomendable
comparacion1 = a < b and b > c
comparacion2 = a > b and b > c

# Comprueba los resultados
print(f"La comparacion 1 es {comparacion1}")
print(f"La comparacion 2 es {comparacion2}")


# Comparador or

comparacion3 = a < b or b > c
comparacion4 = a == b or b < c

print(f"La comparacion 3 es {comparacion3}")
print(f"La comparacion 4 es {comparacion4}")

# operador not convierte una expresión en la contraria not false es verdadero
a = 5
b = 3
comparacion = a == b

print(not comparacion)
