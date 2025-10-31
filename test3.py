#El índice es 0,1,2,3,... que corresponden al orden 1,2,3,...
colores =["azul", "verde", "rojo", "..."]

#añade un elemento al final del índice
colores.append("amarillo")

#Inserta en la posición que se le menciona(0 en este caso) el elemento, desplazando hacia la derecha el resto. 
colores.insert(7,"rosa")

#print(colores)

colores1 = ["azul", "verde", "rojo"]
colores2 = ["amarillo", "naranja", "marrón"] 
#para extender una lista a la otra, se pone el nombre de la lista .extend(el nombre de la otra lista)
colores1.extend(colores2)
#print(colores1)
colores3 = ["azul", "verde", "azul", "rojo", "azul"]
#Método pop elimina el ultimo valor de la lista, o si se pone el número de la lista se remueve esa.
#Si se pone un valor no existente en la lista da error y cierra el programa
#colores3.pop()
#Método remove elimina el valor exacto que hay en la lista.
#remove sólo elimina el primer resultado que encuentre de lo solicitado.
#Si se pone un valor que no está en la lista, da error de no está en la lista
colores3.remove("azul")
print(colores3)


#Método index busca en una lista el primer valor coincidente
color_buscado = colores3.index("verde")
print(color_buscado)

valor_busqueda = input("Introduzca un color a buscar:\n")
coincidencias = colores3.count(valor_busqueda)
print(coincidencias)
print(f"En total, el valor {valor_busqueda} tiene {coincidencias} coincidencias.")
