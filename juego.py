import random

numero_secreto = random.randint(1, 100)

# intento = input("Adivina un número entre 1 y 100: ")

# intento = int(intento)
intentos = 0
adivinado = False

while not adivinado:
    intentos += 1
    intento = int(input(f"Intento #{intentos} - Adivina el número entre 1 y 100: "))
    if intento < numero_secreto:
        print("muy bajo, intenta un número mayor.")
    elif intento > numero_secreto:
        print("Muy alto, intenta con un número menor.")
    else:
        print(f"Feliciades, has adivinado el número en {intentos} intentos.")
        adivinado = True