# Laboratorio 1. Un chatbot de reglas

Capítulo 1. Un pequeño pariente de ELIZA, el programa de Joseph Weizenbaum (1966).

## Ejecutar

Solo necesitas Python 3. No hay que instalar nada más.

```bash
python3 chatbot.py
```

Escribe `salir` para terminar.

## Pruébalo

Escribe estas frases, una por una:

| Tú escribes | El chatbot responde |
| --- | --- |
| Estoy cansado de mi trabajo. | ¿Cuánto tiempo llevas cansado de tu trabajo? |
| Desde que cambió mi jefe. | Háblame más de tu jefe. |
| Quiero aprender a programar. | ¿Qué pasaría si consigues aprender a programar? |

Parece que escucha.

## Rómpelo

Ahora escribe estas:

| Tú escribes | El chatbot responde |
| --- | --- |
| No estoy triste. | ¿Cuánto tiempo llevas triste? |
| Mi hermano es hijo único. | Háblame más de tu hermano. |
| Estoy plimado de mi trabajo. | ¿Cuánto tiempo llevas plimado de tu trabajo? |
| Estuve cansado toda la semana. | Cuéntame más. |
| ¿Cuánto es 34957 más 70764? | Cuéntame más. |

¿Qué falló en cada caso? Busca la respuesta en `REGLAS`, dentro de `chatbot.py`.

## Retos

1. Hazle las tres preguntas que guardaste al inicio del capítulo.
2. Busca diez frases tuyas que lo hagan fallar y anota por qué falló cada una.
3. Agrega una regla que corrija un fallo y vuelve a probar todo.
4. Crea un asistente de reglas para un trámite que conozcas bien.
