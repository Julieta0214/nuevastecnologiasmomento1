estudiantes = {}

def registrar_ingreso():
    nombre = input("Ingrese el nombre del estudiante: ")
    
    if nombre in estudiantes:
        print("El estudiante ya está registrado.")
    else:
        estudiantes[nombre] = []
        print("Estudiante registrado correctamente.")


while True:
    print("MENÚ")
    print("1. Registrar ingreso")
    print("2. Registrar nota")
    print("3. Ver promedio")
    print("4. Salir")

   
