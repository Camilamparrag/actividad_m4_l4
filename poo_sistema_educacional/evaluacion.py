class Evaluacion:
    def __init__(self, id_evaluacion, nombre, fecha):
        self.id_evaluacion = id_evaluacion
        self.nombre = nombre
        self.fecha = fecha
        self.nota = None

    def asignar_nota(self, nota):
        self.nota = nota
        print(f"Nota asignada: {nota}")