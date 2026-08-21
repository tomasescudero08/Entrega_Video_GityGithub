"""1. Escribe una función analizar_estudiantes (estudiantes1, estudiantes2) que reciba dos conjuntos de nombres de estudiantes. 
La función deberá retornar un diccionario con la siguiente información:
a. Un conjunto de estudiantes que están en ambos grupos.
b. Un conjunto de estudiantes que están solo en el primer grupo.
c. Un conjunto de estudiantes que están solo en el segundo grupo.
d. Un conjunto de todos los estudiantes."""

import os
import time

def limpiar_terminal():
    os.system("cls")
limpiar_terminal()

print("Cambio realizado el 20/08/2026 11:49 PM")

edad=int(input("Ingrese su edad: "))
if edad>=18:
    print(f"Eres mayor de edad, tienes {edad} años")
else:
    print(f"Eres menor de edad, tienes {edad} años")
    
def analizar_estudiantes(estudiantes1, estudiantes2):
    estudiantes1 = {i.lower() for i in estudiantes1}
    estudiantes2 = {i.lower() for i in estudiantes2}
    # se pasa el nombre digitado a minuscula

    # 1 intersección de los dos conjuntos
    interseccion = estudiantes1 & estudiantes2
    # 2 diferencia solo los que esta en el grupo 1
    solo_en_grupo_1 = estudiantes1 - estudiantes2
    # 3 diferencia solo los que estan en el grupo 2
    solo_en_grupo_2 = estudiantes2 - estudiantes1
    # 4 todos los estudiantes
    todos = estudiantes1 | estudiantes2

    return {
        "interseccion": interseccion,
        "solo_en_grupo_1": solo_en_grupo_1,
        "solo_en_grupo_2": solo_en_grupo_2,
        "todos": todos
    }


def ingreso_estudiantes():
    estudiantes = set()
    i = 1
    while True:
        try:
            nombre = input(f"Nombre del estudiante Nro. {i}, o escriba "'"fin"'" para terminar: ").strip()
            if nombre.lower() == "fin":
                break
            if not nombre:
                print("el nombre no debe estar vacio, intentelo de nuevo: ")
                continue
            if any(char.isdigit() for char in nombre):
                print("el nombre no debe contener numeros, digitelo nuevamente")
                continue
        except ValueError:
            print("digite una opcion valida")
        estudiantes.add(nombre)
        i += 1
    return estudiantes


# codigo principal
if __name__ == "__main__":
    limpiar_terminal()
    print("-" * 10, "BIENVENIDO", "-" * 10)
    print("\n- Ingrese los estudiantes del grupo 1 -\n")
    estudiantes1 = ingreso_estudiantes()
    limpiar_terminal()
    print("-- Los integrantes del grupo 1 son: \n")
    for i in estudiantes1:
        print(f"-{i}")  # muestro todos los estudiantes del grupo 1
    print("\n- Ingrese los estudiantes del grupo 2 - \n")
    estudiantes2 = ingreso_estudiantes()
    for i in estudiantes2:
        print(f"-{i}")  # muestro todos los estudiantes del grupo 2
resultado = analizar_estudiantes(estudiantes1, estudiantes2)

limpiar_terminal()
print("Cargando resultados, por favor espere.")
time.sleep(1)
limpiar_terminal()
print("Cargando resultados, por favor espere..")
time.sleep(1)
limpiar_terminal()
print("Cargando resultados, por favor espere...")
time.sleep(1)
limpiar_terminal()
print("Resultados listos, presione enter para verlos")
input()
limpiar_terminal()
# decoradores de tiempo que simulan el procesamiento de datos mediante carga

print("=" * 25, "RESULTADOS DEL ANALISIS", "=" * 25)
print("\nEstudiantes en ambos grupos:")
for i in resultado["interseccion"]:
    print(f"-{i}")
print("\nEstudiantes del primer grupo:")
for i in resultado["solo_en_grupo_1"]:
    print(f"-{i}")
print("\nEstudiantes del segundo grupo:")
for i in resultado["solo_en_grupo_2"]:
    print(f"-{i}")
print("\nTodos los estudiantes:")
for i in resultado["todos"]:
    print(f"-{i}")
print("")
print("=" * 75)
# se imprimen todos los resultados, llamando los que