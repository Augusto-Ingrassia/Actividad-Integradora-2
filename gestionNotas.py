#Funcion para iterar el diccionario de alumnos y cargar notas 1 por 1
def notasAlumnos (alumnos,notasFinales):
    for i in alumnos.values():
        print(f"Alumno: {i}")
        #Lista de materias
        materias = [
            ["Ciencias"],
            ["Historia"],
            ["Geografia"],
            ["Matematicas"],
            ["Fisica"]
        ]
        cargarNotas(materias,notasFinales,i)
    mejorPromedio(notasFinales)

#funcion para cargar las notas de cada alumno
def cargarNotas (materias,notasFinales,alumno):
    for i in range(len(materias)):
        fila = []
        print(f"Ingrese las notas para la materia: {materias[i][0]}")
        print("Ingrese la Nota 1")
        fila.append(notas())
        print("Ingrese la Nota 2")
        fila.append(notas())
        fila.append((fila[0] + fila[1])/2)
        print(f"Nota Final {fila[2]}")
        materias[i] += fila
    mostrarMateris(materias,notasFinales,alumno)

#funcion para eviatr repetir el codigo
def notas():
    while True:
        try:
            nota = float(input())
            if 0 <= nota <= 10:
                return nota
            else:
                print("Error, ingrese un numero entre 0 y 10 incuyendolos")
        except:
            print("Error, ingrese un numero entero valido")

#Funcion para mostar motas y calcular la mas alta y promedio general
def mostrarMateris(materias,notasFinales,alumno):
    mayor = materias[0][3]
    nombreMateria= materias[0][0]
    suma = 0
    print("Ya se an cargado todas las notas del Alumnos y estos son los resultados")
    for i in materias:
        print(i)
        if i[3] > mayor:
            mayor = i[3]
            nombreMateria = i[0]
        suma += i[3]
    print(f"La materia con la nota mas alta del alumno es {nombreMateria} con un {mayor}")
    for i in range(len(notasFinales)):
        nombre = notasFinales[i][0]
        if nombre == alumno:
            notasFinales[i].append(suma/len(materias))
            break

#Funcion que calcula el alumno con el mejor promedio
def mejorPromedio(notasFinales):
    mayorPromedio = notasFinales[0][1]
    nombreAlumno = notasFinales[0][0]
    print("Ya tenemos los pomedio de todos los alumnos y estos son los resultados")
    for i in notasFinales:
        print(i)
        if i[1] > mayorPromedio:
            mayorPromedio = i[1]
            nombreAlumno = i[0]
    print(f"El alumno con mayor promedio es {nombreAlumno} con un promedio de {mayorPromedio}")

#diccionario de alumnos
alumnos = {
    "60902":"Rodolfo Fernandez",
    "61654":"Luis Gomez",
    "61852":"Andrea Pereira",
    "61754":"Juan Cruz Gonzales"
}

#Lista notas finales
notasFinales = [
    ["Rodolfo Fernandez"],
    ["Luis Gomez"],
    ["Andrea Pereira"],
    ["Juan Cruz Gonzales"]
]
notasAlumnos(alumnos,notasFinales)