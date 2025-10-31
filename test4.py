"""
******************************************************
*  Convención para constantes escribir en MAYÚSCULAS *
*  para valores que no pueden variar en el código    *
******************************************************
"""
CONSTANTE_PI = 3.1415926
print(CONSTANTE_PI)

"""
*************************************************
* Las tuplas no se pueden modificar ni eliminar *
* Una vez creadas se quedan como constantes     *
* Las tuplas van entre paréntesis( )            *
*************************************************
"""

tupla = ("elemento1", "elemento2", "elemento3", "elemento2")
print(tupla[1])
print(tupla.index("elemento3"))
print(tupla.count("elemento2"))

"""
***************************************************
* Set son listas indefinidas que no pueden ser    *
* modificadas, son inmutables                     *
***************************************************
"""
saludo = "hola"
print(saludo[0])
print(saludo[1])
print(saludo[2])
print(saludo[3])
"""
****************************************************
*                                                  *
* Pero se pueden añadir o remover elementos        *
* con los métodos .add o .remove                   *
* Se pueden descartar sin error con .discard       *
* Los set no admiten repetición de datos, solo     *
* mostrará un valor de los iguales                 *
* Los elementos mutables es que se pueden almacenar*
* listas dentro de listas o tuplas                 *
*                                                  *
****************************************************
"""

set_colores = {"rojo", "verde", "azul", "amarillo", "naranja", "negro", "rosa"}
set_colores.add("marrón")
print(set_colores)

set_colores.remove("rojo")
print(set_colores)

set_colores.discard("violeta")
print(set_colores)

lista_numeros =[10, 20, 30, 40]

lista_2 = [10, lista_numeros]

#set_numeros = {76, 47, lista_numeros}

print(lista_2)

# No se pueden introducir listas dentro de un set.
# Pero si se pueden añadir tuplas.
tupla_numeros = (10, 20, 30, 40)
set_numeros = {76, 47, tupla_numeros}
print(set_numeros)