# Se guarda la edad

print("Introduzca su edad:")
edad = int(input())

# Evaluamos si es mayor de 17 haz esto:
if edad >= 18:
    print("Puedes acceder.")
# En caso contrario, haz esto otro:
else:
    print("No puedes acceder, eres menor de edad.")
    
if edad >= 1 and edad < 18:
    print("Es menor de edad.")
elif edad >= 18 and edad < 65:
    print("Es adulto.")
elif edad >= 65 and edad <75:
    print("Es maduro.")
elif edad >= 75 and edad < 110:
    print("Es anciano.")
else:
    print("No creo que tengas esa edad.")


valor = {"Hola", "adios", 25}
if type(valor) is float:
    print("La variable contiene un número decimal.")
elif type(valor) is int:
    print("La variable contiene un número entero.")
elif type(valor) is str:
    print("la varable contiene una cadena.")
elif type(valor) is tuple:
    print("la variable contiene una tupla.")
elif type(valor) is list:
    print("La variable contiene una lista.")
elif type(valor) is set:
    print("La variable contiene un set.")
elif type(valor) is dict:
    print("La variable contiene un diccionario")
elif type(valor) is bool:
    print("La variable contiene un dato booleano.")
else:
    print("Tipo de dato no contemplado.")
    

