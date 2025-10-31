#Diccionario, como una agrupación de variables formados por keysc(claves) y values (valores)
# clave:valor
camiseta = ["rojo", "L", 100, 10]

camiseta = {
    "color" : "Rojo",
    "talla" : "L",
    "precio" : 100,
    "Unidades" : 10,
}
# El tipo de dato de diccionario en Python es dict que es diccionario en español
# Obtiene la llamada a una clave
dato_obtenido = camiseta["color"]
#vemos el resultado
print(dato_obtenido)

# Comprobar el stock
print(f"Hay {camiseta["Unidades"]} unidades en el almacén")
# Modificar el valor de "unidades"
camiseta["Unidades"] = 25
# comprobar el stock
print(f"Hay {camiseta["Unidades"]} unidades en el almacén")

# Crear nuevo elemento en el diccionario
camiseta["marca"] = "InfinityStyle"

print(camiseta)

# Eliminar clave y valor asociado
del camiseta["color"]
print(camiseta)

# Elimina todo el diccionario.
del camiseta

print(camiseta)