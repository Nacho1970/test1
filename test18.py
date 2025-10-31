# Solicitar un número
numero = int(input("Introduzca un número: "))

# Entrada en el bucle

while True:
    print(f"El número introducido es {numero}.")
    
    # Se puede sumar o restar para llegar al número que rompa el bucle y no sea infinito.
    numero += 1

# Romper el bucle
    if numero > 80:
        print(f"El bucle ha finalizado en el número {numero - 1}.")
        break