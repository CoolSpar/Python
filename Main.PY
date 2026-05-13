print("Bienvenido al programa, aquí podrás ver tus notas")
nombre = input("Ingrese su nombre: ")
for a in range(1, 6):
    nota = float(input("ingrese su nota: "))
total = (nota + nota + nota + nota + nota) / 5
print("Su promedio de notas es: ", total)
if total >= 4.5:
    print("Has aprobado la materia!")
else:
    print("Reprobaste")