from persona import Persona

class Profesor(Persona):
    def __init__(self, nombre, id, asignatura):
        super().__init__(nombre, id)
        self.asignatura = asignatura


    def calificar(self, evaluacion, nota=None):
        if nota is None:
            print("Debe ingresar una nota")
        else:
            evaluacion.asignar_nota(nota)

    def enseñar(self):
        print(f"{self.nombre} está enseñando {self.asignatura.nombre}")

    def listar_alumnos(self, curso):
        for alumno in curso.alumnos:
            print(alumno.nombre)

    def asignar_evaluacion(self, alumno, evaluacion):
        alumno.agregar_evaluacion(evaluacion)