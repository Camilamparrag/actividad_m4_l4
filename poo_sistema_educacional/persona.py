class Persona:
    def __init__(self, nombre, id):
        self.nombre = nombre
        self.id = id

    def mostrar_info(self):
        return f"Nombre: {self.nombre}, ID: {self.id}"

    def actualizar_id(self, nuevo_id):
        self.id = nuevo_id