def sistema_evaluacion():
    alumnos = []

    print("\n**** Sistema de Evaluación ****")
    num_alumnos = int(input("Ingrese el número de alumnos: "))
    num_materias = int(input("Ingrese el número de materias: "))

    for a in range(num_alumnos):
        print(f"\nAlumno {a + 1}")
        nombre = input("Nombre del alumno: ")
        matricula = input("Matrícula: ")

        calificaciones = []
        for b in range(num_materias):
            calificacion = float(input(f"Calificación de la materia {b + 1}: "))
            calificaciones.append(calificacion)

        aprobado = True
        for c in calificaciones:
            if c < 6:
                aprobado = False
                break

        resultado = "Aprobado" if aprobado else "Reprobado"

        alumno = {
            "nombre": nombre,
            "matricula": matricula,
            "calificaciones": calificaciones,
            "resultado": resultado
        }

        alumnos.append(alumno)

    print("\n**** Resultados finales ****")
    for alumno in alumnos:
        print("Alumno:", alumno["nombre"])
        print("Matrícula:", alumno["matricula"])
        print("Calificaciones:", alumno["calificaciones"])
        print("Resultado:", alumno["resultado"])
        print("-" * 30)

sistema_evaluacion()