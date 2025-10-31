numero_1 = 10
numero_2 = 2.5
print(type(numero_1 + int(numero_2)))
print(numero_1 + int(numero_2))

# El input devuelve un string
numero1 = input("Introduzca el primer número entero: \n")
numero2 = input("Introduzca el segundo número entero: \n")

# Convierte el string en un int
numero1 = int(numero1)
numero2 = int(numero2)
'''
Tambien se puede convertir al declarar la variable
numero1 = int(input("Introduzca el primer número: \n"))
'''

# La suma de 2 int da un int
suma = numero1 + numero2

# Escribe los tipos de números de cada variable
print(f"Tipo de numero1 {type(numero1)}")
print(f"Tipo de numero2 {type(numero2)}")
print(f"Tipo de suma {type(suma)}")

# Escribe el resultado final
print(f"El resultado de la suma es {suma}.")

numero1 = float(input("Introduzca el primer número decimal: \n"))
numero2 = float(input("Introduzca el segundo número decimal: \n"))


'''
Tambien se puede convertir al declarar la variable
numero1 = int(input("Introduzca el primer número: \n"))
'''

# La suma de 2 int da un int
suma = numero1 + numero2

# Escribe los tipos de números de cada variable
print(f"Tipo de numero1 {type(numero1)}")
print(f"Tipo de numero2 {type(numero2)}")
print(f"Tipo de suma {type(suma)}")

# Escribe el resultado final
print(f"El resultado de la suma es {suma}.")