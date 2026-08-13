# las funciones se crean o declaran por fuera de el main
# DECLARANDO FUNCIONES EN PY


def registrar_equipo(numero_integrantes, nombre_de_equipo):

    print("equipo creado con exito.")
    print(nombre_de_equipo)
    integrantes = []
    for i in range(numero_integrantes):
        integrante ={
            "nombre" : input("Digita tu nombre."),
            "correo" : input("Digita tu correo."),
            "contraseña" : input("Digita tu contraseña"),
        }
        integrantes.append(integrante)

    return integrantes

def calcular_nota_general(integrantes, notas_eficiencia, notas_estabilidad, notas_modelo):

   promedio_eficiencia=sum(notas_eficiencia)/len(notas_eficiencia)
   promedio_estabilidad=sum(notas_estabilidad)/len(notas_estabilidad)
   promedio_modelo=sum(notas_modelo)/len(notas_modelo)

   nota_final = 0.8 * promedio_estabilidad + 0.1 * promedio_eficiencia + 0.1 * promedio_modelo

   return nota_final





