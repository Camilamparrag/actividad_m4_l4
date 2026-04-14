from persona import Persona

class Alumno(Persona):
    def __init__(self, nombre, id, edad):
        super().__init__(nombre, id)
        self.edad = edad
        self.evaluaciones = []

    def entregar_trabajo(self):
        print(f"{self.nombre} entregó un trabajo")

    def realizar_prueba(self):
        print(f"{self.nombre} realizó una prueba")

    def marcar_asistencia(self):
        print(f"{self.nombre} está presente")

    def agregar_evaluacion(self, evaluacion):
        self.evaluaciones.append(evaluacion)