''' 

class Ciudadano:
    def __init__(self, nombre, profesion):
        self.nombre = nombre
        self.profesion = profesion
    def saludar(self):
        print(f"Hola, soy {self.nombre}. Mi profesión es {self.profesion}.")

class Medico:
    def __init__(self, nombre):
        self.nombre = nombre
        self.profesion = "Médico"
    def saludar(self):
        print(f"Hola, soy {self.nombre}. Mi profesión es {self.profesion}.")

a = Ciudadano("Nacho", "GC")
b = Medico("Juan")
print(Ciudadano.saludar(a))
print(Medico.saludar(b))
print("- - - - - - - - - ")
print(a)
print(b)
print("- - - - - - - - - ")
a.saludar()
b.saludar()

'''
class Ciudadano:
    def __init__(self, nombre, profesion):
        self.nombre = nombre
        self.profesion = profesion
    def saludar(self):
        print(f"Hola, soy {self.nombre}. Mi profesión es {self.profesion}.")

class Medico(Ciudadano):
    def __init__(self, nombre):
        self.nombre = nombre
        self.profesion = "Médico"

a = Medico("Javier")
a.saludar()