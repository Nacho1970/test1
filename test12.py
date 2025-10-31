'''match expresión:
    case patrón_1:
        Código a ejecutar si expresión coincide con el patrón
    case patrón_2:
        Código a ejecutar si expresión coincide con el patrón
    case patrón_n:
        Código a ejecutar si expresión coincide con el patrón
    case defecto:
        Código a ejecutar si expresión coincide con el patrón
        '''
codigo = int(input("Introduzca un código HTTP: "))

match codigo:
    case 200:
        print("Todo OK.")
    case 301:
        print("Movimiento permanente de la página.")
    case 302:
        print("Movimiento temporal de la página.")
    case 404:
        print("Página no encontrada.")
    case 500:
        print("Error interno del servidor.")
    case 503:
        print("Error interno del servidor.")
    case _:
        print("Código no disponible.")
        
match codigo:
    case 100 | 101 | 102:
        print("Código de tipo informativo.")
    case 200 | 201 | 202 | 203:
        print("Código de éxito")
    case 300 | 301 | 302 | 303:
        print("Código de redirección.")
    case 400 | 404 | 407:
        print("código de error del cliente.")
    case 500 | 502 | 599:
        print("Código de error del servidor.")
    case _:
        print("Código no disponible.")