print("Bienvenido al programa, aquí podrás ver tus notas")
continuar = "1"
nombre = input("Ingrese su nombre: ")
while continuar == "1":
    suma = 0
    for a in range(1, 6):
        nota = float(input("ingrese su nota: "))
        suma = suma + nota
    total = suma / 5
    print("Su promedio de notas es: ", total)
    if total >= 4.5:
        print("Has aprobado la materia!")
    else:
        print("Reprobaste")
    continuar = input("¿Desea ingresar otro estudiante? escriba 1 para continuar o 0 para salir: ")