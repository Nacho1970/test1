# Se define la función y se le pueden poner parámetros entre paréntesis separados por comas
def saludar():
    nombre = input("Introduzca su nombre: ")
    print(f"Muy buenas {nombre}")
# Se llama a la función con su nombre y los parámetros que se necesiten
saludar()

def saludar2(nombre, edad):
    print(f"Hola {nombre}")
    print(f"Tienes {edad} años")

saludar2("Nacho", 55) # Así no se puede variar el orden de los parámetros (argumentos posicionales)

saludar2(edad=54, nombre="Eva") # Así se puede variar el orden de los parámetros (argumentos de clave)