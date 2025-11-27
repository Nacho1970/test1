class Usuario:
    def __init__(self, nombre, apellidos, edad, direccion, telefono):
        # Atributos de clase
        hora_ultimo_inicio = None
        
        # Atributos de instancia
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = edad
        self.direccion = direccion
        self.telefono = telefono
        
    def iniciar_sesion(self):
            print(f"El usuario {self.nombre} ha iniciado la sesión.")
    def cerrar_sesion(self):
            print("El usuario ha cerrado la sesión.")
    def cambiar_nombre_perfil(self):
            print("Se cambió el nombre.")
        
usuario1 = Usuario("Nacho", "Dapena Teijeiro", 55, "C/ lo que sea nº 1", "6548345")

usuario2 = Usuario("Eva", "Rodriguez", 54, "C/ lo que sea nº 2", "6548354445")

Usuario.iniciar_sesion(usuario2)

usuario1.hora_ultimo_inicio = "2025/09/25"
print(usuario1.edad)
print(usuario1.hora_ultimo_inicio)

usuario1.iniciar_sesion()
usuario2.iniciar_sesion()

''' Atributos
    nombre = "Sin nombre"
    apellidos = "Sin apellidos"
    edad = 0
    direccion = "Sin dirección"
    telefono = "Sin teléfono"
    
    # Métodos
    def iniciar_sesion(self):
        print("El usuario ha iniciado la sesión.")
    def cerrar_sesion(self):
        print("El usuario ha cerrado la sesión.")
    def cambiar_nombre_perfil(self):
        print("Se cambió el nombre.")
        
# Instanciación
usuario_1 = Usuario()
# Inicialización de datos
usuario_1.nombre = "Nacho"
usuario_1.apellidos = "Dapena Teijeiro"
usuario_1.edad = 55
usuario_1.direccion = "C/ Julio A. Castro Cardus n.4-5º-G"
usuario_1.telefono = "974212768"

print(usuario_1)'''