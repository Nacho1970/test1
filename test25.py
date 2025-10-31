# Declaración de la clase
class Jugador():
    edad = 17
    
    def permitir_acceso(self):
        print("Puedes entrar.")
        
    def denegar_acceso(self):
        print("No puedes entrar, edad mínima 18 años.")
        
    def comprobar_edad(self):
        if self.edad < 18:
            self.denegar_acceso()
        else:
            self.permitir_acceso()
            
        
# Objeto creado a partir de la clase
jugador1 = Jugador()
jugador2 = Jugador()
objeto = Jugador()

jugador1.edad = 25
jugador2.edad = 15
# Llamada al método
objeto.comprobar_edad()
jugador1.comprobar_edad()
jugador2.comprobar_edad()