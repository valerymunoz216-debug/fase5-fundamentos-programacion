
# PROBLEMA 5: CONTROL DE HORAS SEMANALES

# Matriz con los recursos y las horas trabajadas
recursos = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Carlos", 9, 9, 9, 9, 8],
    ["Maria", 7, 8, 8, 7, 8],
    ["Pedro", 10, 9, 9, 9, 8]
]

# Funcion para calcular las horas y clasificar la jornada
def calcular_jornada(recurso):

    total_horas = sum(recurso[1:6])

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total_horas, clasificacion


# Mostrar el informe de resultados
print("======================================")
print("       INFORME DE HORAS SEMANALES")
print("======================================")

for recurso in recursos:

    total, jornada = calcular_jornada(recurso)

    print("Nombre:", recurso[0])
    print("Total de horas:", total)
    print("Clasificacion:", jornada)
    print("--------------------------------------")
