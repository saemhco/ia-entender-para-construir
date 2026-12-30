UMBRAL = 1


def decidir(pesos, pistas):
    suma = 0
    for peso, pista in zip(pesos, pistas):
        suma += peso * pista
    return 1 if suma >= UMBRAL else 0


def corregir(pesos, pistas, correcto, paso):
    error = correcto - decidir(pesos, pistas)
    return [peso + paso * error * pista
            for peso, pista in zip(pesos, pistas)]


def entrenar(ejemplos, paso=0.5, vueltas=10):
    pesos = [1] * len(ejemplos[0][0])
    for vuelta in range(1, vueltas + 1):
        fallos = 0
        for pistas, correcto in ejemplos:
            if decidir(pesos, pistas) != correcto:
                fallos += 1
                pesos = corregir(pesos, pistas, correcto, paso)
        print("Vuelta", vuelta, "| fallos:", fallos, "| pesos:", pesos)
        if fallos == 0:
            break
    return pesos


#          nubes, viento, calor -> ¿llovió?
PARAGUAS = [
    ((0, 1, 0), 0),
    ((0, 0, 1), 0),
    ((1, 0, 1), 1),
    ((1, 1, 0), 1),
]

CAJA = [((0, 0), 0), ((1, 0), 0), ((0, 1), 0), ((1, 1), 1)]

ESCALERA = [((0, 0), 0), ((1, 0), 1), ((0, 1), 1), ((1, 1), 0)]


if __name__ == "__main__":
    print("Paraguas")
    entrenar(PARAGUAS, paso=1)

    print("\nCaja fuerte")
    entrenar(CAJA)

    print("\nEscalera")
    entrenar(ESCALERA)
