class Vehiculo():
    # Atributos
    color = None
    longitud_metros = None
    ruedas = 4
    
    # Métodos
    def arrancar(self):
        print("El motor ha arrancado.")
        
    def detener(self):
        print("El motor está detenido.")

# Instanciamos 2 objetos de tipo Vehiculo        
objeto_vehiculo_1 = Vehiculo()
objeto_vehiculo_2 = Vehiculo()
    

objeto_vehiculo_1.color = "Negro"
objeto_vehiculo_2.color = "Azuul"
print(objeto_vehiculo_1.color)
print(objeto_vehiculo_2.color)

# Se pueden crear atributos nuevos desde el mismo objeto sin que se modifique en los otros objetos
objeto_vehiculo_1.velocidad_maxima = 160
print(objeto_vehiculo_2.velocidad_maxima)
# Para que no haya incoherencias en el código y sea más fácil leerlo, es preferible poner los atributos en la clase.