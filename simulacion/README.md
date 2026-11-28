# Simulación del complemento nocturno para CGM y bomba de insulina

Simulación sintética del complemento que propone el trabajo del Challenge de Fisiología (UTEM). Es un estudio en computador, no un dispositivo médico ni un ensayo.

El complemento hace tres cosas durante la noche de una persona con diabetes tipo 1:

1. Corrige el retraso del sensor. La glucosa intersticial sigue a la de la sangre con dGi/dt = (Gs − Gi)/τ, así que se estima Gs ≈ Gi + τ·dGi/dt con un τ poblacional de 7 min.
2. Proyecta la glucosa de la sangre a 30 min.
3. Si la proyección baja de 80 mg/dL, suspende la insulina basal de la bomba. Si la glucosa estimada baja de 70, suena una alarma. El despertar no se simula aquí (fase 3).

La fisiología es el modelo de Hovorka 2004 (forma de Wilinska 2010), con la basal correcta resuelta por persona. Hay 4 tipos de noche: estable (40 %), basal excesiva (20 %), después de ejercicio (25 %) y bolo de corrección (15 %). El tipo "después de ejercicio" representa la causa más típica de hipoglucemia nocturna, la sensibilidad a la insulina aumentada después del ejercicio de la tarde.

## Qué responde

- **Fase 1, detección en bucle abierto (sin suspensión).** ¿Cuánto antes avisa cada algoritmo de que la sangre bajó de 70, cuántas hipoglucemias detecta y cuántas falsas alarmas da? ¿Cuánto se equivoca al estimar la sangre? ¿Qué pasa si el τ real de la persona no es 7 min?
- **Fase 2, suspensión en bucle cerrado.** Si la bomba suspende la basal con la proyección del CGM (política B) o con la de nuestro estimador (política C), ¿cuántas noches y minutos bajo 70 se evitan, en qué tipos de noche, y a qué costo en glucosa alta al amanecer?

Los cinco algoritmos comparados:

- **A, CGM simple:** alarma con la lectura bajo 70.
- **B, proyección del CGM:** recta sobre las últimas 7 lecturas, proyectada a 30 min.
- **C, nuestro:** filtro de Kalman con τ = 7 min. El ruido AR(1) del sensor entra al filtro como un estado más.
- **C-oráculo:** C con el τ real de cada persona.
- **D, derivada directa:** Gs ≈ G + 7·ΔG/5 sin filtro.

El modelo y los algoritmos están escritos con sus ecuaciones en [`docs/especificacion.md`](docs/especificacion.md). Lo que se decidió fuera del diseño está en [`docs/decisiones.md`](docs/decisiones.md).

## Cómo correr

Python usado: 3.11.9 (con numpy 2.4, scipy 1.17, matplotlib 3.10, pyyaml, pytest y ruff).

```
pip install -e .[dev]        # instala el paquete y las dependencias de desarrollo
python run_all.py            # corre todo con la semilla maestra y escribe results/ y figuras/ (unos 10 s)
python -m pytest -q          # corre las pruebas
python -m ruff check .       # revisa el estilo del código
python calibrar_noches.py    # grilla de calibración de Mmax (el rango elegido ya está en parametros.yaml)
python calibrar_kalman.py    # revisa q del filtro C y propone reajustarlo solo si no cumple el tope de falsas alarmas
```

Todos los valores numéricos están en [`parametros.yaml`](parametros.yaml), cada uno con su fuente o la palabra "supuesto". La semilla maestra es 20261128. Una semilla fija reproduce los resultados exactamente (hay una prueba para eso).

## Resultados principales

N = 1000 noches por escenario. Los intervalos de confianza de 95 % (bootstrap con 1000 remuestreos, emparejado por noche) están en [`results/resumen.md`](results/resumen.md), junto con todos los escenarios. Un adelanto negativo es una alarma que suena después del cruce real de 70.

### Calibración del generador (bucle abierto)

Sobre todas las noches no estables: entre 40 % y 70 % baja de 70, nadir mediano de las que bajan entre 45 y 60 mg/dL y mediana de su pendiente máxima de caída entre 0,5 y 2 mg/dL/min. Para lograrlo se ajustó solo el rango de Mmax (el multiplicador del ejercicio sobre SIT y SID), a 1,0 y 3,0. No hizo falta tocar D ni f. La grilla completa está en `results/calibracion_noches.md`.

| Estadístico | Resultado | Exigido |
|---|---|---|
| Noches no estables con sangre < 70 (%) | 47,2 | 40 a 70 |
| Nadir mediano de las que bajan (mg/dL) | 55,2 | 45 a 60 |
| Pendiente máxima de caída, mediana de las que bajan (mg/dL/min) | 0,69 | 0,5 a 2,0 |
| Pendiente máxima, mediana de todas las no estables (mg/dL/min) | 0,20 | informativa |
| Noches con caída máxima mayor que 2 mg/dL/min | 0 | informativa |

Por tipo de noche:

| Tipo de noche | Noches | Bajan de 70 (%) | Nadir mediano de las que bajan (mg/dL) | Pendiente máxima mediana de las que bajan (mg/dL/min) | Pendiente máxima mediana de todas (mg/dL/min) |
|---|---|---|---|---|---|
| estable | 400 | 0,0 | n/d | n/d | 0,03 |
| basal excesiva | 200 | 5,0 | 68,1 | 0,18 | 0,15 |
| bolo | 150 | 100,0 | 45,3 | 0,98 | 0,98 |
| después de ejercicio | 250 | 49,2 | 60,3 | 0,30 | 0,20 |

### Fase 1, escenario nominal (σ = 5 mg/dL, sin compresión)

Hay 276 eventos de hipoglucemia (sangre bajo 70 por 15 min o más).

| Algoritmo | Detectados (%) | Adelanto mediano en min [Q1 a Q3] | Falsas alarmas por noche (estables) | Falsas alarmas por noche (todas) | MARD (%) | Sesgo en caída moderada, más de 1 mg/dL/min (%) |
|---|---|---|---|---|---|---|
| A CGM simple | 87,0 | -6 [-13 a 6] | 0,000 | 0,084 | 5,94 | 8,6 |
| B proyección del CGM | 90,6 | 23 [13 a 37] | 0,003 | 0,454 | 5,97 | 9,6 |
| C nuestro | 89,5 | 0 [-7 a 14] | 0,000 | 0,106 | 5,92 | 5,6 |
| C-oráculo | 89,1 | 1 [-7 a 14] | 0,000 | 0,110 | 5,94 | 5,2 |
| D derivada directa | 96,0 | 7 [-1 a 27] | 0,000 | 0,412 | 7,50 | 0,5 |

- B es el que más adelanta la alarma, 27,5 min más que A en la mediana de las diferencias emparejadas. Paga con unas 5 veces más falsas alarmas por noche que A (0,454 contra 0,084).
- C adelanta a A en 5 min (IC 95 % de 5 a 5) y suma solo 0,022 falsas alarmas por noche (IC de 0,012 a 0,033). Su alarma suena en la mediana justo en el cruce real (0 min), contra 6 min tarde la de A.
- C no baja el MARD global: 5,92 % contra 5,94 % de A. Con caídas de más de 1 mg/dL/min sí corrige el sesgo (5,6 % contra 8,6 %).
- El generador no produce caídas de más de 2 mg/dL/min, así que el sesgo en caída rápida del diseño no se puede calcular (n/d). Por eso se usa el umbral de 1 mg/dL/min, con 551 muestras. Eichenlaub et al. 2025 encontraron sesgos de +15,5 %, +13,9 % y +1,0 % en 3 CGM con caídas de más de 2 mg/dL/min. La referencia no es comparable directamente.
- D deriva el ruido: detecta antes que A, pero con MARD de 7,50 % y 0,412 falsas alarmas por noche.
- Barrido de τ real: C adelanta a A en 5 min como mediana de las diferencias en los 4 valores. Con τ de 7 min, C y C-oráculo dan lo mismo (1 min). Con 9,8 min C queda en -3 y C-oráculo en 1. Con 12 min, fuera del rango medido, C queda en -4 y C-oráculo en 1.
- Con ruido alto (σ = 8) las falsas alarmas por noche, en todas las noches, suben a 0,173 en A, 0,776 en B, 0,207 en C y 0,858 en D. Con compresión, las falsas alarmas en noches estables pasan a 0,175 en B y 0,145 en D, y a solo 0,015 en A y 0,018 en C.

### Fase 2, suspensión en bucle cerrado (escenario nominal), todas las noches

Media [IC 95 %] y desviación estándar por política. 0 es sin suspensión.

| Métrica | 0 sin suspensión | B proyección del CGM | C nuestro |
|---|---|---|---|
| Noches con sangre < 70 (%) | 28,3 [25,7 a 31,3] (sd 45,1) | 15,4 [13,3 a 17,7] (sd 36,1) | 15,1 [13,2 a 17,4] (sd 35,8) |
| Noches con sangre ≤ 60 (%) | 19,0 [16,7 a 21,6] (sd 39,2) | 11,5 [9,7 a 13,5] (sd 31,9) | 11,5 [9,6 a 13,5] (sd 31,9) |
| Noches con CGM ≤ 60 (%) | 24,7 [22,0 a 27,5] (sd 43,1) | 13,6 [11,6 a 15,8] (sd 34,3) | 13,4 [11,4 a 15,5] (sd 34,1) |
| Minutos < 70 por noche | 57,0 [51,1 a 63,5] (sd 100,6) | 22,9 [19,7 a 26,5] (sd 57,6) | 22,7 [19,5 a 26,2] (sd 57,3) |
| Minutos < 54 por noche | 19,3 [16,0 a 22,7] (sd 56,5) | 10,4 [8,3 a 12,5] (sd 35,1) | 10,2 [8,1 a 12,4] (sd 34,8) |
| Nadir (mg/dL) | 96,5 [94,5 a 98,6] (sd 34,7) | 101,2 [99,3 a 103,0] (sd 30,9) | 101,3 [99,4 a 103,1] (sd 30,8) |
| Minutos de suspensión por noche | 0,0 [0,0 a 0,0] (sd 0,0) | 57,7 [53,1 a 62,5] (sd 77,1) | 58,6 [54,0 a 63,3] (sd 77,4) |
| Glucosa a las 07:00 (mg/dL) | 100,6 [98,8 a 102,3] (sd 29,9) | 115,0 [113,8 a 116,2] (sd 19,1) | 115,9 [114,7 a 117,0] (sd 19,1) |
| Noches > 180 a las 07:00 (%) | 0,0 [0,0 a 0,0] (sd 0,0) | 0,0 [0,0 a 0,0] (sd 0,0) | 0,0 [0,0 a 0,0] (sd 0,0) |
| Noches con Gs de C < 70, sonaría la alarma (%) | 32,9 [29,9 a 35,8] (sd 47,0) | 20,1 [17,7 a 22,5] (sd 40,1) | 19,8 [17,4 a 22,3] (sd 39,9) |

- La suspensión baja las noches con sangre bajo 70 de 28,3 % a 15,4 % con B y 15,1 % con C. La diferencia emparejada es de -12,9 puntos para B (IC de -15,1 a -11,0) y -13,2 para C (IC de -15,3 a -11,2). El tiempo bajo 70 baja de 57,0 a 22,9 min por noche con B y 22,7 con C. B y C no se distinguen entre sí.
- Con el criterio de Maahs et al. 2014 (al menos una lectura del CGM ≤ 60), las noches bajan de 24,7 % a 13,6 % con B y 13,4 % con C. En ese ensayo bajaron de 33 % a 21 %. Es una referencia para comentar y no se ajustó nada para acercarse a ella.
- Ninguna noche termina sobre 180 mg/dL a las 07:00, ni con ni sin suspensión. En Maahs et al. 2014 fueron 27 % con suspensión y 21 % sin ella. La glucosa a las 07:00 sube de 100,6 a 115,0 mg/dL con B y 115,9 con C.
- En 19,8 % de las noches, aun con suspensión por C, la Gs estimada baja de 70 y sonaría la alarma. Ese es el dato de entrada para la fase 3.

### Fase 2 por tipo de noche

Media [IC 95 %] por política y diferencia emparejada contra la política 0, dentro de cada tipo de noche.

#### Noches de tipo estable (N = 400)

| Métrica | 0 sin suspensión | B proyección del CGM | C nuestro | B proyección del CGM menos 0 | C nuestro menos 0 |
|---|---|---|---|---|---|
| Noches con sangre < 70 (%) | 0,0 [0,0 a 0,0] | 0,0 [0,0 a 0,0] | 0,0 [0,0 a 0,0] | 0,0 [0,0 a 0,0] | 0,0 [0,0 a 0,0] |
| Minutos < 70 por noche | 0,0 [0,0 a 0,0] | 0,0 [0,0 a 0,0] | 0,0 [0,0 a 0,0] | 0,0 [0,0 a 0,0] | 0,0 [0,0 a 0,0] |
| Minutos < 54 por noche | 0,0 [0,0 a 0,0] | 0,0 [0,0 a 0,0] | 0,0 [0,0 a 0,0] | 0,0 [0,0 a 0,0] | 0,0 [0,0 a 0,0] |
| Noches con Gs de C < 70, sonaría la alarma (%) | 0,0 [0,0 a 0,0] | 0,0 [0,0 a 0,0] | 0,0 [0,0 a 0,0] | 0,0 [0,0 a 0,0] | 0,0 [0,0 a 0,0] |
| Minutos de suspensión por noche | 0,0 [0,0 a 0,0] | 0,2 [0,0 a 0,5] | 1,0 [0,4 a 1,6] | 0,2 [0,0 a 0,5] | 1,0 [0,4 a 1,6] |

#### Noches de tipo basal excesiva (N = 200)

| Métrica | 0 sin suspensión | B proyección del CGM | C nuestro | B proyección del CGM menos 0 | C nuestro menos 0 |
|---|---|---|---|---|---|
| Noches con sangre < 70 (%) | 5,0 [2,0 a 8,5] | 0,0 [0,0 a 0,0] | 0,0 [0,0 a 0,0] | -5,0 [-8,5 a -2,0] | -5,0 [-8,5 a -2,0] |
| Minutos < 70 por noche | 2,4 [0,8 a 4,5] | 0,0 [0,0 a 0,0] | 0,0 [0,0 a 0,0] | -2,4 [-4,5 a -0,8] | -2,4 [-4,5 a -0,8] |
| Minutos < 54 por noche | 0,0 [0,0 a 0,0] | 0,0 [0,0 a 0,0] | 0,0 [0,0 a 0,0] | 0,0 [0,0 a 0,0] | 0,0 [0,0 a 0,0] |
| Noches con Gs de C < 70, sonaría la alarma (%) | 21,5 [16,0 a 27,5] | 2,5 [0,5 a 4,5] | 2,5 [0,5 a 5,0] | -19,0 [-24,5 a -14,0] | -19,0 [-25,0 a -14,0] |
| Minutos de suspensión por noche | 0,0 [0,0 a 0,0] | 39,9 [34,9 a 45,3] | 42,1 [36,3 a 47,7] | 39,9 [34,9 a 45,3] | 42,1 [36,3 a 47,7] |

#### Noches de tipo bolo (N = 150)

| Métrica | 0 sin suspensión | B proyección del CGM | C nuestro | B proyección del CGM menos 0 | C nuestro menos 0 |
|---|---|---|---|---|---|
| Noches con sangre < 70 (%) | 100,0 [100,0 a 100,0] | 98,7 [96,7 a 100,0] | 98,0 [95,3 a 100,0] | -1,3 [-3,3 a 0,0] | -2,0 [-4,7 a 0,0] |
| Minutos < 70 por noche | 249,9 [241,7 a 257,7] | 150,7 [142,5 a 158,7] | 149,8 [141,6 a 157,7] | -99,2 [-103,3 a -94,3] | -100,1 [-104,2 a -95,4] |
| Minutos < 54 por noche | 120,6 [106,7 a 134,5] | 69,1 [59,8 a 78,9] | 68,2 [58,8 a 78,2] | -51,5 [-56,7 a -46,0] | -52,4 [-57,6 a -46,7] |
| Noches con Gs de C < 70, sonaría la alarma (%) | 100,0 [100,0 a 100,0] | 100,0 [100,0 a 100,0] | 100,0 [100,0 a 100,0] | 0,0 [0,0 a 0,0] | 0,0 [0,0 a 0,0] |
| Minutos de suspensión por noche | 0,0 [0,0 a 0,0] | 200,9 [195,5 a 206,2] | 202,0 [196,8 a 207,6] | 200,9 [195,5 a 206,2] | 202,0 [196,8 a 207,6] |

#### Noches de tipo después de ejercicio (N = 250)

| Métrica | 0 sin suspensión | B proyección del CGM | C nuestro | B proyección del CGM menos 0 | C nuestro menos 0 |
|---|---|---|---|---|---|
| Noches con sangre < 70 (%) | 49,2 [43,2 a 55,2] | 2,4 [0,8 a 4,4] | 1,6 [0,4 a 3,2] | -46,8 [-52,8 a -40,8] | -47,6 [-53,2 a -41,6] |
| Minutos < 70 por noche | 76,1 [64,9 a 86,7] | 1,3 [0,3 a 2,5] | 0,9 [0,1 a 1,8] | -74,8 [-85,2 a -63,9] | -75,2 [-85,7 a -64,2] |
| Minutos < 54 por noche | 5,0 [2,8 a 7,7] | 0,0 [0,0 a 0,0] | 0,0 [0,0 a 0,0] | -5,0 [-7,7 a -2,8] | -5,0 [-7,7 a -2,8] |
| Noches con Gs de C < 70, sonaría la alarma (%) | 54,4 [48,0 a 60,4] | 18,4 [13,6 a 23,2] | 17,2 [12,8 a 21,6] | -36,0 [-42,0 a -30,0] | -37,2 [-43,2 a -31,2] |
| Minutos de suspensión por noche | 0,0 [0,0 a 0,0] | 77,8 [70,1 a 85,1] | 77,8 [70,6 a 84,8] | 77,8 [70,1 a 85,1] | 77,8 [70,6 a 84,8] |

- **Después de ejercicio** es donde la suspensión funciona: las noches con sangre bajo 70 bajan de 49,2 % a 2,4 % con B y 1,6 % con C.
- **Con bolo** la suspensión no alcanza, porque el bolo ya inyectado no se retira: bajan de 70 el 100,0 % sin suspensión y el 98,7 % con B y 98,0 % con C. Lo que cambia es el tiempo bajo 70, de 249,9 a 150,7 y 149,8 min por noche.
- **Con basal excesiva** la suspensión elimina las pocas hipoglucemias (de 5,0 % a 0,0 %).
- **En las noches estables** ninguna política produce hipoglucemia y la suspensión espuria es de 0,2 min por noche con B y 1,0 con C.
- Las diferencias contra la política 0, con sus intervalos, y las demás métricas están en `results/resumen.md`.

## Figuras

- [f1, una noche con bolo en bucle abierto](figuras/f1-una-noche.png)
- [f2, adelanto y falsas alarmas por algoritmo](figuras/f2-adelanto-y-falsas-alarmas.png)
- [f3, efecto del τ real](figuras/f3-tau-real.png)
- [f4, una noche después de ejercicio con suspensión](figuras/f4-suspension-una-noche.png)
- [f5, resumen de la suspensión](figuras/f5-resumen-suspension.png)

## Limitaciones

- **Es sintético.** Las noches salen de un generador, no de personas. Ninguna cifra es una predicción clínica.
- **Sin contrarregulación.** Es el peor caso: el cuerpo simulado no libera glucagón ni adrenalina.
- **El ejercicio es un supuesto.** El tipo "después de ejercicio" se basa en un fenómeno descrito por McMahon et al. 2007, pero la forma de m(t), el rango de Mmax (1,0 a 3,0) y el de τe (60 a 180 min) son supuestos que se ajustaron para cumplir la calibración. La proporción de 25 % de noches de este tipo viene del diseño.
- **Hipoglucemias de ejercicio lentas.** Las noches después de ejercicio que bajan lo hacen con pendiente máxima mediana de 0,30 mg/dL/min y nadir mediano de 60,3 mg/dL. Casi todas las hipoglucemias rápidas y profundas vienen de los bolos.
- **Calibración sobre las mismas noches.** Los rangos de f, D y Mmax se calibraron con las mismas noches de la evaluación.
- **Sin caídas rápidas.** No hay caídas de más de 2 mg/dL/min, así que el sesgo en caída rápida del diseño no se puede estimar. Se informa con el umbral de 1 mg/dL/min.
- **τ constante en la noche.** El τ real de cada persona no cambia durante las 8 horas.
- **El filtro no corrige el error de ganancia.** El filtro de C modela el ruido AR(1) pero no el error de ganancia de 5 % por noche. La varianza residual de la medición (1/12 por el redondeo) es un supuesto. El valor de q (0,003) se afinó con un conjunto de calibración con una semilla distinta.
- **Parámetros de Hovorka no verificados contra el artículo.** No pude abrir Hovorka 2004 ni Wilinska 2010. Los valores de k12, ka1, ka2, ka3, SIT, SID, SIE, EGP0, F01, VG, VI, ke y tmaxI quedan "fuente secundaria" (confirmados en la tabla de un preprint de arXiv que usa los valores de Hovorka). El umbral de F01c de 4,5 mmol/L, el aclaramiento renal (0,003 (G − 9) VG desde 9 mmol/L) y el peso de 70 kg quedan "sin verificar". Gb y G0 vienen del diseño del trabajo.
- **Efecto del artefacto de compresión.** Viene de Baysal et al. 2014, sin segunda revisión.
- **No reemplaza un ensayo.** Una simulación no demuestra seguridad ni eficacia.
- **No simula el despertar.** La alarma y la confirmación de que la persona despertó son la fase 3, que no está en este código.
