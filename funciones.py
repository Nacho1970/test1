# Lista de tareas
tareas = []

# Funciones
def agregar_tarea(lista):
    # Entrada para la tarea
    agregar_tarea = input("Introduzca una tarea: ")
    
    # Añadir la tarea al final de la lista
    tareas.append(agregar_tarea)
    
    # Informe de la tarea añadida
    print("La lista contiene: ")
    print(tareas)
    
    #Imprime la tarea añadida
    print("Tarea introducida: " + agregar_tarea)
    
    # Informe del número de tarea
    print(f"La tarea se almacenó en la posición {len(lista)}.\n")
    

def ver_tareas(lista):
    # Condicional que evalúe si algo está en la lista.
                
    # Si hay algo en la lista se presenta
    for indice, tarea in enumerate(lista):
        print(f"{indice + 1}. {tarea}")
    
    # Si la lista está vacía avisa de ello
    else:
        print("No hay tareas pendientes.")
    
    # Mensaje de fin de listado
    print("--- Fin del listado de tareas ---")
    
def tarea_completada(lista):
    # Llamamos a la función ver_tareas.
    ver_tareas(lista)
    
    # Entrada para que el usuario introduzca una tarea
    completada = int(input("Introduzca el número de la tarea a marcar como ompletada: "))
    
    # Condicional para marcar tareas como completadas
    if completada > 0 and completada <= len(lista):
        # Condicional para comprobar que una tarea ya estaba completada
        # Si una tarea ya está completada
        if "(completada)" in lista[completada-1]:
            print("La tarea ya está marcada como completada.")
        
        # En cambio, si no está...
        else:
            lista[completada - 1] = "(Completada)" + lista[completada -1]
            print("Se marcó la tarea como completada. ")
    # Avisar si la opción elegida no es válida
    else:
        print("Opción inválida.")
def eliminar_tarea(lista):
    # Si la lista contiene algo
    if lista:
        # Llamamos a la función ver_tareas()
        ver_tareas(lista)
        #Entrada para que el usuario introduzca una tarea
        tarea = int(input("Introduzca el número de  tarea a eliminar: "))
        # Opción inválida si la tarea no está en el rango de la lista
        if tarea <=0 or tarea > len(lista):
            print("Opción inválida.")
        # Si la opción es válida se elimina la tarea
        else:
            del lista[tarea - 1]
            print("Se eliminó la tarea.")
    # Si la opción está vacía se avisa en ello
    else:
        print("No hay tareas.")