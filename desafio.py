import random 

banco = [
    {"pregunta": "cual es la capital de chile", "respuesta": "santiago"},
    {"pregunta": " cuanto es 7 * 8", "respuesta": "56"},
    {"pregunta": "que palabra clave define una funcion en python", "respuesta": "def"},
    {"pregunta": "cual es el simbolo del resto (modulo)en python", "respuesta": "%"},
    {"pregunta": "que tipo de dato es 3.14", "respuesta": "float"},
    {"pregunta": "cuantos colores tyiene el arcoiris", " respuesta": "7"},
    {"pregunta": "que funcion  muestra el texto en pnatalla en python", "respuesta": "print"},
    {"pregunta": "que oceano el el que limita con chile", "respuesta": "pacifico"},
]

def mosstrar_pregunta(pregunta):
    print(pregunta["pregunta"])

def normalizar(texto):
    return texto.lower().strip()

def es_correcta(respuesta_usuario, respuesta_correcta):
    return normalizar(respuesta_usuario) == normalizar(respuesta_correcta)

def jugar_ronda(jugador, banco, n)
    puntaje = 0

    preguntas_ronda = random.sample(banco, n)

    print(f"/nturno de {jugador}")

    for pregunta in preguntas_ronda:
        mostrar_pregunta(pregunta)
        respuesta = input("tu respuesta: ")

        if es_correcta(respueta, pregunta["respuesta"]):
            print("corecto")
            puntaje += 1
        else:
            print(f"incorrecto. la respuesta era: {pregunta["respuesta"]}")

    return puntaje 
def mostrar_rankings(jugadores):
    ranking = sorted(jugadores, key=lambda jugador: jugador["puntaje"], reverse=True)
    print(/nranking final)
posicion = 1 
for jugador in ranking:
    if jugador["preguntas"] == 0:
        porcentaje = 0 
    else:
        porcentaje = jugador["puntaje"] / jugador["preguntas"] * 100

        print(
            f"{posicion}. {jugador["nombre"]} - "
            f"{jugador["puntaje"]} puntos - "
            f"{porcentaje:.2f}% de aciertos"
        )                  

        posicion += 1

jugadores = []
n = 5 

while True:
    try:
        cantidad_jugadores = int(input("cuantos jugadores van a jugar"))
        if cantidad_jugadores <= 0:
            break
        else:
             print("debe ser almenos 1 jugador.")
    except ValueError:
        print("debe ingresar un numero valido.")
for i in range(cantidad_jugadores):
    nombre = input(f"nnombre del jugador {i + 1}: ")

    puntaje = jugar_ronda(nombre, banco, n)
    jugadores.append(jugador)

mostrar_rankings(jugadores)
print("/ngracias por jugar.")
