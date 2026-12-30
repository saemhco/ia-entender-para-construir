import re

REGLAS = [
    (r"estoy (.+)", "¿Cuánto tiempo llevas {}?"),
    (r"quiero (.+)", "¿Qué pasaría si consigues {}?"),
    (r"mi (jefe|madre|padre|hermano|hermana)", "Háblame más de tu {}."),
]

CAMBIOS = {"mi": "tu", "mis": "tus", "me": "te", "yo": "tú"}


def voltear(texto):
    palabras = texto.split()
    return " ".join(CAMBIOS.get(p, p) for p in palabras)


def responder(frase):
    frase = frase.lower().strip(" .,!¡¿?")
    for patron, respuesta in REGLAS:
        hallado = re.search(patron, frase)
        if hallado:
            return respuesta.format(voltear(hallado.group(1)))
    return "Cuéntame más."


def conversar():
    print("Hola. ¿Cómo estás? (escribe «salir» para terminar)")
    while True:
        frase = input("> ")
        if frase.lower().strip() == "salir":
            print("Hasta pronto.")
            break
        print(responder(frase))


conversar()
