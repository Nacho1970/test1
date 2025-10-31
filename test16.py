'''
for expresión:
    #Bloque de código del bucle for
    if expresión:
        #Bloque de código del bucle if
        for :
            if :
'''
colores = ["rojo", "verde", "azul", "amarillo"]

for color in colores:
    if color == "rojo" or color == "amarillo":
        continue
    print(f"-Color {color}.")
    
for color in colores:
    if color == "verde" :
        break
    print(f"-Color {color}.")