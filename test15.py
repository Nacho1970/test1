for i in range(5):
    print(f"El valor del iterador es: {i}.")
    
print(list(range(10,50,5)))

# El operador in comprueba la secuencia
cadena = "Hola mundo!"
lista_caracteres = list(cadena)
print(lista_caracteres)
print(lista_caracteres[3])

#Elemento de la secuencia
texto = "La programacion es el arte de crear algo de la nada."
colores = ["rojo", "verde", "azul", "amarillo"]

#Variable para buscar una coincidencia
buscar = "rojo" in colores
print(buscar)
if buscar:
    print("Valor encontrado en el string.")
else:
    print("Valor no enocntrado.")

print("---LISTADO DE COLORES---")

for color in colores:
    if color == "rojo" or color == "amarillo":
        continue
    print(f"-Color {color}.")
    
    