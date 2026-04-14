class Curso:
    def __init__(self, nombre, id_curso, nivel, anio):
        self.nombre = nombre
        self.id_curso = id_curso
        self.nivel = nivel
        self.anio = anio
        self.alumnos = []
        self.asignaturas = []

    def agregar_alumno(self, alumno):
        self.alumnos.append(alumno)

    def mostrar_alumnos(self):
        for alumno in self.alumnos:
            print(alumno.nombre)

    def agregar_asignatura(self, asignatura):
        self.asignaturas.append(asignatura)