# Laboratorio 2. Un perceptrón desde cero

Capítulo 2. La máquina del paraguas: aprende corrigiendo sus pesos cuando se equivoca, como el perceptrón de Frank Rosenblatt.

## Ejecutar

Solo necesitas Python 3. No hay que instalar nada más.

```bash
python3 perceptron.py
```

El programa entrena la misma máquina con tres tareas: el paraguas, la caja fuerte y la luz de la escalera.

## Pruébalo

Abre Python en esta carpeta (`python3`) y escribe:

```python
from perceptron import *

pesos = entrenar(PARAGUAS, paso=1)
decidir(pesos, (1, 0, 0))   # solo nubes
decidir(pesos, (0, 1, 1))   # viento y calor, sin nubes
```

La primera respuesta es `1` (lleva paraguas). La segunda es `0`.

## Rómpelo

| Tú escribes | Qué pasa |
| --- | --- |
| `entrenar(ESCALERA)` | No aprende |
| `entrenar(ESCALERA, vueltas=10000)` | Tampoco |
| `entrenar(ESCALERA, paso=0.1)` | Tampoco |
| `entrenar(CAJA, paso=1)` | No aprende |
| `entrenar(CAJA, paso=0.5)` | Aprende en dos vueltas |

¿Por qué la caja fuerte aprende al cambiar el paso y la escalera no?

## Retos

1. Resuelve la escalera con tres perceptrones: uno para «al menos uno», otro para «los dos» y un tercero que mire las respuestas de los otros dos.
2. Cambia el orden de los ejemplos. ¿Llega a los mismos pesos?
3. Escribe tus propias pistas para una decisión tuya de sí o no. Entrena con siete días reales y prueba con otros tres.
