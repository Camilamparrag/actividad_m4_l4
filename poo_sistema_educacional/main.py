from alumno import Alumno
from profesor import Profesor
from curso import Curso
from asignatura import Asignatura
from evaluacion import Evaluacion

# Crear objetos
alumno1 = Alumno("Camila", 1, 20)
profesor1 = Profesor("Juan", 101, None)

curso1 = Curso("Programación", 10, "1°", 2026)
asignatura1 = Asignatura(1, "Python")

# Relacionar objetos
curso1.agregar_alumno(alumno1)
curso1.agregar_asignatura(asignatura1)

profesor1.asignatura = asignatura1

# Crear evaluación
eval1 = Evaluacion(1, "Prueba 1", "2026-04-14")

print("=== SISTEMA EDUCACIONAL ===")

# Acciones del alumno
alumno1.marcar_asistencia()
alumno1.realizar_prueba()

#  Profesor enseña
profesor1.enseñar()

# Asignar evaluación
profesor1.asignar_evaluacion(alumno1, eval1)

# Calificaar
profesor1.calificar(eval1, 6.5)

# Mostrar alumnos del curso
print("\nAlumnos del curso:")
curso1.mostrar_alumnos()

# polimorfismo
print("\nInformación de personas:")
personas = [alumno1, profesor1]

for persona in personas:
    print(persona.mostrar_info())