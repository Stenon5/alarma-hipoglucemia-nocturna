# Fichas técnicas

Una ficha explica a fondo una pieza de la simulación en `simulacion/`, con cada afirmación apoyada en una línea de código. Léelas en este orden, porque cada una se apoya en la anterior.

| Orden | Ficha | De qué trata | Revisada |
| --- | --- | --- | --- |
| 1 | [01-modelo-fisiologico.md](01-modelo-fisiologico.md) | El cuerpo simulado: glucosa, insulina y las 1000 noches | 5eafe94 2026-12-03 |
| 2 | [02-sensor-y-algoritmos.md](02-sensor-y-algoritmos.md) | Lo que lee el monitor continuo de glucosa (CGM) y los 5 algoritmos que lo interpretan | 5eafe94 2026-12-03 |
| 3 | [03-suspension-y-resultados.md](03-suspension-y-resultados.md) | La bomba que suspende la insulina y las métricas que miden si sirvió | 5eafe94 2026-12-03 |

Cada ficha tiene 5 partes: Entender, Consultar, Hacer, Trampas y Sin verificar. En Sin verificar está lo que el código no permite afirmar.

## Fuentes externas

Los papers en que se apoyan las fichas tienen una ficha corta en `docs/fuentes/estudios/`. Solo guardan lo que el repo dice de ellos y su enlace, no el texto, y ninguna se contrastó con el original:

- [Hovorka 2004](../fuentes/estudios/hovorka-2004/ficha.md), [Wilinska 2010](../fuentes/estudios/wilinska-2010/ficha.md) y [el preprint arXiv 2609.31259](../fuentes/estudios/arxiv-2609-31259/ficha.md): el modelo fisiológico.
- [Basu 2015](../fuentes/estudios/basu-2015/ficha.md) y [Baysal 2014](../fuentes/estudios/baysal-2014/ficha.md): el retraso y la compresión del sensor.
- [McMahon 2007](../fuentes/estudios/mcmahon-2007/ficha.md): el tipo de noche después de ejercicio.
- [Maahs 2014](../fuentes/estudios/maahs-2014/ficha.md) y [Eichenlaub 2025](../fuentes/estudios/eichenlaub-2025/ficha.md): las cifras con que se comparan los resultados.

## Huecos

El tope es de 3 fichas por corrida en un repo pequeño. Quedan sin ficha:

- Las calibraciones del generador de noches y del filtro de Kalman (`simulacion/calibrar_noches.py`, `simulacion/calibrar_kalman.py`).
- Las figuras y los informes (`simulacion/src/alarma_nocturna/figuras.py`, `simulacion/src/alarma_nocturna/informe.py`).
- El generador del Word y de la diapositiva del Challenge (`challenge/generador/README.md`).
- La fase 3, el despertar con confirmación, que no existe en el código (`simulacion/README.md:181`).
- Las fuentes del documento final del Challenge (Cryer 2008, Schultes 2007, Buckingham 2005, Ogle 2025 y otras), que ninguna ficha usa (`challenge/02-documento-final.md:59-67`).
