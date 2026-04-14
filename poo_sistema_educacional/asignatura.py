class Asignatura:
    def __init__(self, id_asignatura, nombre):
        self.id_asignatura = id_asignatura
        self.nombre = nombre
        self.evaluaciones = []

    def actualizar_informacion(self, nuevo_nombre):
        self.nombre = nuevo_nombre

    def agregar_evaluacion(self, evaluacion):
        self.evaluaciones.append(evaluacion)