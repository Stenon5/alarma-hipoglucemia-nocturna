# Resultados de la simulación

Semilla maestra 20261128, N = 1000 noches por escenario, 1000 remuestreos bootstrap. Todos los intervalos son IC 95 % por percentil, remuestreando noches (o eventos para las medianas). Las diferencias están emparejadas por noche.

## Calibración del generador en bucle abierto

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

Cumple los criterios: sí.

### Cota de hiperglucemia al suspender la bomba

Cada noche parte en equilibrio con la basal correcta, se suspende 120 min y luego se reanuda la basal hasta las 07:00 (sin bolo).

| Estadístico | Resultado (mg/dL) |
|---|---|
| Subida a los 120 min de suspensión, mediana | 14,6 |
| Subida a los 120 min, percentil 90 | 15,1 |
| Subida a los 120 min, máxima | 15,1 |
| Subida máxima posterior (hasta las 07:00), mediana | 65,4 |
| Subida máxima posterior, máxima de las noches | 67,0 |
| Glucosa máxima de esa prueba | 198 |
| Glucosa máxima de toda la fase 2 (las 3 políticas) | 170 |


## Fase 1: detección sin suspensión

### Escenario nominal (σ = 5 mg/dL, compresión no)

Eventos de hipoglucemia (sangre < 70 por 15 min o más): 276.

| Algoritmo | Detectados (%) | Adelanto mediano en min [Q1 a Q3] | Falsas alarmas por noche (estables) | Falsas alarmas por noche (todas) | MARD (%) | Sesgo en caída rápida, más de 2 mg/dL/min (%) | Sesgo en caída moderada, más de 1 mg/dL/min (%) |
|---|---|---|---|---|---|---|---|
| A CGM simple | 87,0 | -6 [-13 a 6] | 0,000 | 0,084 | 5,94 | n/d | 8,6 |
| B proyección del CGM | 90,6 | 23 [13 a 37] | 0,003 | 0,454 | 5,97 | n/d | 9,6 |
| C nuestro | 89,5 | 0 [-7 a 14] | 0,000 | 0,106 | 5,92 | n/d | 5,6 |
| C-oráculo | 89,1 | 1 [-7 a 14] | 0,000 | 0,110 | 5,94 | n/d | 5,2 |
| D derivada directa | 96,0 | 7 [-1 a 27] | 0,000 | 0,412 | 7,50 | n/d | 0,5 |


Con intervalos de confianza:

| Algoritmo | Detectados (%) [IC 95 %] | Adelanto mediano en min [IC 95 %] | Falsas alarmas por noche, todas [IC 95 %] | MARD (%) [IC 95 %] | Sesgo con caída de más de 2 mg/dL/min (%) [IC 95 %] | Sesgo con caída de más de 1 mg/dL/min (%) [IC 95 %] |
|---|---|---|---|---|---|---|
| A CGM simple | 87,0 [83,0 a 90,6] | -6,0 [-8,0 a -3,5] | 0,084 [0,066 a 0,102] (sd 0,292) | 5,94 [5,76 a 6,12] (sd 3,04) | n/d [n/d a n/d] (n = 0) | 8,6 [6,8 a 10,4] (n = 551) |
| B proyección del CGM | 90,6 [87,3 a 93,8] | 23,0 [20,0 a 26,0] | 0,454 [0,406 a 0,507] (sd 0,807) | 5,97 [5,79 a 6,16] (sd 3,02) | n/d [n/d a n/d] (n = 0) | 9,6 [7,6 a 11,4] (n = 551) |
| C nuestro | 89,5 [85,9 a 93,1] | 0,0 [-2,0 a 2,0] | 0,106 [0,086 a 0,127] (sd 0,321) | 5,92 [5,76 a 6,09] (sd 2,75) | n/d [n/d a n/d] (n = 0) | 5,6 [3,6 a 7,4] (n = 551) |
| C-oráculo | 89,1 [85,1 a 92,8] | 1,0 [-0,0 a 2,0] | 0,110 [0,090 a 0,131] (sd 0,329) | 5,94 [5,78 a 6,11] (sd 2,75) | n/d [n/d a n/d] (n = 0) | 5,2 [3,4 a 7,0] (n = 551) |
| D derivada directa | 96,0 [93,5 a 98,2] | 7,0 [5,0 a 11,0] | 0,412 [0,354 a 0,470] (sd 0,911) | 7,50 [7,34 a 7,67] (sd 2,73) | n/d [n/d a n/d] (n = 0) | 0,5 [-1,4 a 2,2] (n = 551) |


Diferencias contra A:

| Algoritmo menos A | Adelanto en min, mediana de diferencias [IC 95 %] | Detectados, puntos porcentuales [IC 95 %] | Falsas alarmas por noche [IC 95 %] | MARD, puntos porcentuales [IC 95 %] |
|---|---|---|---|---|
| B proyección del CGM | 27,5 [25,0 a 30,0] (n = 220) | 3,6 [-1,4 a 8,3] | 0,370 [0,330 a 0,415] | 0,03 [0,02 a 0,04] |
| C nuestro | 5,0 [5,0 a 5,0] (n = 234) | 2,5 [-0,4 a 5,8] | 0,022 [0,012 a 0,033] | -0,02 [-0,06 a 0,02] |
| C-oráculo | 5,0 [5,0 a 5,0] (n = 234) | 2,2 [-0,7 a 5,1] | 0,026 [0,016 a 0,037] | 0,00 [-0,04 a 0,05] |
| D derivada directa | 10,0 [10,0 a 15,0] (n = 236) | 9,1 [5,4 a 13,4] | 0,328 [0,279 a 0,378] | 1,56 [1,50 a 1,61] |


### Escenario ruido_bajo (σ = 3 mg/dL, compresión no)

Eventos de hipoglucemia (sangre < 70 por 15 min o más): 276.

| Algoritmo | Detectados (%) | Adelanto mediano en min [Q1 a Q3] | Falsas alarmas por noche (estables) | Falsas alarmas por noche (todas) | MARD (%) | Sesgo en caída rápida, más de 2 mg/dL/min (%) | Sesgo en caída moderada, más de 1 mg/dL/min (%) |
|---|---|---|---|---|---|---|---|
| A CGM simple | 86,2 | -9 [-14 a 1] | 0,000 | 0,040 | 5,07 | n/d | 8,7 |
| B proyección del CGM | 85,1 | 23 [14 a 34] | 0,000 | 0,267 | 5,07 | n/d | 9,6 |
| C nuestro | 90,9 | -1 [-7 a 8] | 0,000 | 0,070 | 4,94 | n/d | 5,6 |
| C-oráculo | 90,9 | 0 [-7 a 9] | 0,000 | 0,070 | 4,94 | n/d | 5,3 |
| D derivada directa | 93,5 | 4 [-3 a 22] | 0,000 | 0,169 | 5,71 | n/d | 0,5 |


Con intervalos de confianza:

| Algoritmo | Detectados (%) [IC 95 %] | Adelanto mediano en min [IC 95 %] | Falsas alarmas por noche, todas [IC 95 %] | MARD (%) [IC 95 %] | Sesgo con caída de más de 2 mg/dL/min (%) [IC 95 %] | Sesgo con caída de más de 1 mg/dL/min (%) [IC 95 %] |
|---|---|---|---|---|---|---|
| A CGM simple | 86,2 [81,9 a 90,2] | -9,0 [-9,5 a -7,0] | 0,040 [0,029 a 0,053] (sd 0,196) | 5,07 [4,87 a 5,26] (sd 3,20) | n/d [n/d a n/d] (n = 0) | 8,7 [7,1 a 10,3] (n = 551) |
| B proyección del CGM | 85,1 [81,2 a 89,5] | 23,0 [19,0 a 26,0] | 0,267 [0,236 a 0,301] (sd 0,540) | 5,07 [4,88 a 5,26] (sd 3,17) | n/d [n/d a n/d] (n = 0) | 9,6 [7,9 a 11,3] (n = 551) |
| C nuestro | 90,9 [87,7 a 94,2] | -1,0 [-2,0 a 1,0] | 0,070 [0,055 a 0,087] (sd 0,255) | 4,94 [4,77 a 5,11] (sd 2,92) | n/d [n/d a n/d] (n = 0) | 5,6 [3,9 a 7,2] (n = 551) |
| C-oráculo | 90,9 [87,3 a 93,8] | 0,0 [-2,0 a 1,0] | 0,070 [0,055 a 0,087] (sd 0,255) | 4,94 [4,77 a 5,12] (sd 2,92) | n/d [n/d a n/d] (n = 0) | 5,3 [3,6 a 6,8] (n = 551) |
| D derivada directa | 93,5 [90,6 a 96,0] | 4,0 [3,0 a 6,0] | 0,169 [0,140 a 0,200] (sd 0,478) | 5,71 [5,55 a 5,88] (sd 2,81) | n/d [n/d a n/d] (n = 0) | 0,5 [-1,1 a 2,1] (n = 551) |


Diferencias contra A:

| Algoritmo menos A | Adelanto en min, mediana de diferencias [IC 95 %] | Detectados, puntos porcentuales [IC 95 %] | Falsas alarmas por noche [IC 95 %] | MARD, puntos porcentuales [IC 95 %] |
|---|---|---|---|---|
| B proyección del CGM | 30,0 [30,0 a 30,0] (n = 203) | -1,1 [-6,9 a 4,7] | 0,227 [0,200 a 0,256] | 0,00 [-0,01 a 0,01] |
| C nuestro | 5,0 [5,0 a 5,0] (n = 234) | 4,7 [1,8 a 8,0] | 0,030 [0,020 a 0,041] | -0,13 [-0,18 a -0,08] |
| C-oráculo | 5,0 [5,0 a 10,0] (n = 234) | 4,7 [1,4 a 7,6] | 0,030 [0,020 a 0,040] | -0,12 [-0,17 a -0,08] |
| D derivada directa | 10,0 [10,0 a 10,0] (n = 230) | 7,2 [2,9 a 11,6] | 0,129 [0,104 a 0,156] | 0,64 [0,60 a 0,69] |


### Escenario ruido_alto (σ = 8 mg/dL, compresión no)

Eventos de hipoglucemia (sangre < 70 por 15 min o más): 276.

| Algoritmo | Detectados (%) | Adelanto mediano en min [Q1 a Q3] | Falsas alarmas por noche (estables) | Falsas alarmas por noche (todas) | MARD (%) | Sesgo en caída rápida, más de 2 mg/dL/min (%) | Sesgo en caída moderada, más de 1 mg/dL/min (%) |
|---|---|---|---|---|---|---|---|
| A CGM simple | 85,9 | -3 [-11 a 11] | 0,000 | 0,173 | 7,60 | n/d | 8,5 |
| B proyección del CGM | 95,3 | 24 [12 a 38] | 0,052 | 0,776 | 7,68 | n/d | 9,4 |
| C nuestro | 87,7 | 2 [-9 a 17] | 0,000 | 0,207 | 7,75 | n/d | 5,4 |
| C-oráculo | 87,3 | 2 [-8 a 20] | 0,000 | 0,208 | 7,80 | n/d | 5,1 |
| D derivada directa | 98,6 | 14 [3 a 37] | 0,007 | 0,858 | 10,58 | n/d | 0,4 |


Con intervalos de confianza:

| Algoritmo | Detectados (%) [IC 95 %] | Adelanto mediano en min [IC 95 %] | Falsas alarmas por noche, todas [IC 95 %] | MARD (%) [IC 95 %] | Sesgo con caída de más de 2 mg/dL/min (%) [IC 95 %] | Sesgo con caída de más de 1 mg/dL/min (%) [IC 95 %] |
|---|---|---|---|---|---|---|
| A CGM simple | 85,9 [81,9 a 89,9] | -3,0 [-5,0 a 0,0] | 0,173 [0,143 a 0,204] (sd 0,470) | 7,60 [7,43 a 7,79] (sd 3,05) | n/d [n/d a n/d] (n = 0) | 8,5 [6,2 a 10,6] (n = 551) |
| B proyección del CGM | 95,3 [92,4 a 97,5] | 24,0 [22,0 a 28,0] | 0,776 [0,704 a 0,853] (sd 1,155) | 7,68 [7,50 a 7,87] (sd 3,06) | n/d [n/d a n/d] (n = 0) | 9,4 [7,0 a 11,7] (n = 551) |
| C nuestro | 87,7 [83,7 a 91,3] | 2,0 [0,5 a 4,5] | 0,207 [0,175 a 0,239] (sd 0,490) | 7,75 [7,60 a 7,93] (sd 2,81) | n/d [n/d a n/d] (n = 0) | 5,4 [3,0 a 7,7] (n = 551) |
| C-oráculo | 87,3 [83,0 a 91,3] | 2,0 [1,0 a 5,0] | 0,208 [0,178 a 0,241] (sd 0,485) | 7,80 [7,64 a 7,97] (sd 2,83) | n/d [n/d a n/d] (n = 0) | 5,1 [2,7 a 7,3] (n = 551) |
| D derivada directa | 98,6 [97,1 a 99,6] | 14,0 [12,0 a 20,5] | 0,858 [0,760 a 0,957] (sd 1,526) | 10,58 [10,40 a 10,78] (sd 3,14) | n/d [n/d a n/d] (n = 0) | 0,4 [-2,0 a 2,7] (n = 551) |


Diferencias contra A:

| Algoritmo menos A | Adelanto en min, mediana de diferencias [IC 95 %] | Detectados, puntos porcentuales [IC 95 %] | Falsas alarmas por noche [IC 95 %] | MARD, puntos porcentuales [IC 95 %] |
|---|---|---|---|---|
| B proyección del CGM | 25,0 [20,0 a 25,0] (n = 229) | 9,4 [5,1 a 13,8] | 0,603 [0,542 a 0,664] | 0,08 [0,06 a 0,09] |
| C nuestro | 0,0 [0,0 a 5,0] (n = 230) | 1,8 [-1,4 a 5,4] | 0,034 [0,020 a 0,049] | 0,15 [0,11 a 0,19] |
| C-oráculo | 5,0 [0,0 a 5,0] (n = 229) | 1,4 [-1,4 a 4,7] | 0,035 [0,020 a 0,051] | 0,19 [0,14 a 0,23] |
| D derivada directa | 15,0 [10,0 a 15,0] (n = 235) | 12,7 [8,7 a 17,0] | 0,685 [0,604 a 0,764] | 2,98 [2,90 a 3,05] |


### Escenario compresion (σ = 5 mg/dL, compresión sí)

Eventos de hipoglucemia (sangre < 70 por 15 min o más): 276.

| Algoritmo | Detectados (%) | Adelanto mediano en min [Q1 a Q3] | Falsas alarmas por noche (estables) | Falsas alarmas por noche (todas) | MARD (%) | Sesgo en caída rápida, más de 2 mg/dL/min (%) | Sesgo en caída moderada, más de 1 mg/dL/min (%) |
|---|---|---|---|---|---|---|---|
| A CGM simple | 87,3 | -5 [-13 a 11] | 0,015 | 0,123 | 6,20 | n/d | 8,2 |
| B proyección del CGM | 91,3 | 23 [13 a 37] | 0,175 | 0,604 | 6,29 | n/d | 9,1 |
| C nuestro | 89,1 | 1 [-7 a 18] | 0,018 | 0,157 | 6,23 | n/d | 5,2 |
| C-oráculo | 88,8 | 1 [-7 a 17] | 0,018 | 0,158 | 6,25 | n/d | 4,9 |
| D derivada directa | 96,4 | 7 [-1 a 29] | 0,145 | 0,546 | 7,89 | n/d | 0,2 |


Con intervalos de confianza:

| Algoritmo | Detectados (%) [IC 95 %] | Adelanto mediano en min [IC 95 %] | Falsas alarmas por noche, todas [IC 95 %] | MARD (%) [IC 95 %] | Sesgo con caída de más de 2 mg/dL/min (%) [IC 95 %] | Sesgo con caída de más de 1 mg/dL/min (%) [IC 95 %] |
|---|---|---|---|---|---|---|
| A CGM simple | 87,3 [83,3 a 90,9] | -5,0 [-7,0 a -3,0] | 0,123 [0,101 a 0,145] (sd 0,361) | 6,20 [6,02 a 6,38] (sd 3,05) | n/d [n/d a n/d] (n = 0) | 8,2 [6,1 a 10,1] (n = 551) |
| B proyección del CGM | 91,3 [88,0 a 94,6] | 23,0 [21,0 a 26,0] | 0,604 [0,553 a 0,659] (sd 0,860) | 6,29 [6,11 a 6,48] (sd 3,04) | n/d [n/d a n/d] (n = 0) | 9,1 [6,9 a 11,1] (n = 551) |
| C nuestro | 89,1 [85,5 a 92,8] | 1,0 [-1,0 a 2,0] | 0,157 [0,132 a 0,182] (sd 0,408) | 6,23 [6,07 a 6,39] (sd 2,80) | n/d [n/d a n/d] (n = 0) | 5,2 [3,0 a 7,1] (n = 551) |
| C-oráculo | 88,8 [84,8 a 92,4] | 1,0 [0,0 a 3,0] | 0,158 [0,133 a 0,184] (sd 0,404) | 6,25 [6,10 a 6,42] (sd 2,81) | n/d [n/d a n/d] (n = 0) | 4,9 [2,8 a 6,8] (n = 551) |
| D derivada directa | 96,4 [94,2 a 98,2] | 7,0 [5,0 a 11,0] | 0,546 [0,487 a 0,607] (sd 0,962) | 7,89 [7,73 a 8,06] (sd 2,85) | n/d [n/d a n/d] (n = 0) | 0,2 [-1,9 a 2,2] (n = 551) |


Diferencias contra A:

| Algoritmo menos A | Adelanto en min, mediana de diferencias [IC 95 %] | Detectados, puntos porcentuales [IC 95 %] | Falsas alarmas por noche [IC 95 %] | MARD, puntos porcentuales [IC 95 %] |
|---|---|---|---|---|
| B proyección del CGM | 25,0 [25,0 a 30,0] (n = 222) | 4,0 [-0,7 a 8,7] | 0,481 [0,441 a 0,526] | 0,09 [0,07 a 0,10] |
| C nuestro | 5,0 [5,0 a 5,0] (n = 235) | 1,8 [-1,1 a 4,7] | 0,034 [0,023 a 0,046] | 0,03 [-0,02 a 0,07] |
| C-oráculo | 5,0 [5,0 a 5,0] (n = 235) | 1,4 [-1,4 a 4,3] | 0,035 [0,024 a 0,047] | 0,05 [0,01 a 0,10] |
| D derivada directa | 10,0 [10,0 a 10,0] (n = 237) | 9,1 [5,1 a 12,7] | 0,423 [0,373 a 0,475] | 1,69 [1,63 a 1,75] |


### Barrido de τ real (σ = 5 mg/dL, sin compresión)

| τ real (min) | Algoritmo | Detectados (%) | Adelanto mediano [Q1 a Q3] | Falsas alarmas por noche | MARD (%) | Sesgo, caída > 2 (%) | Sesgo, caída > 1 (%) |
|---|---|---|---|---|---|---|---|
| 4,8 | A CGM simple | 89,1 | -4 [-11 a 8] | 0,088 | 5,86 | n/d | 5,6 |
| 4,8 | C nuestro | 90,6 | 2 [-5 a 15] | 0,111 | 5,91 | n/d | 2,3 |
| 4,8 | C-oráculo | 88,4 | 1 [-7 a 12] | 0,101 | 5,78 | n/d | 4,3 |
| 7,0 | A CGM simple | 87,3 | -5 [-12 a 6] | 0,085 | 5,92 | n/d | 8,2 |
| 7,0 | C nuestro | 89,5 | 1 [-6 a 11] | 0,109 | 5,92 | n/d | 5,1 |
| 7,0 | C-oráculo | 89,5 | 1 [-6 a 11] | 0,109 | 5,92 | n/d | 5,1 |
| 9,8 | A CGM simple | 85,9 | -7 [-16 a 3] | 0,081 | 6,03 | n/d | 11,2 |
| 9,8 | C nuestro | 89,5 | -3 [-9 a 10] | 0,104 | 5,95 | n/d | 8,4 |
| 9,8 | C-oráculo | 89,9 | 1 [-7 a 13] | 0,118 | 6,09 | n/d | 6,1 |
| 12,0 | A CGM simple | 83,7 | -9 [-17 a 3] | 0,076 | 6,14 | n/d | 13,3 |
| 12,0 | C nuestro | 89,1 | -4 [-11 a 11] | 0,098 | 5,99 | n/d | 10,7 |
| 12,0 | C-oráculo | 89,5 | 1 [-7 a 13] | 0,122 | 6,24 | n/d | 6,9 |


Diferencia C menos A en el barrido de τ real:

| τ real (min) | Adelanto en min, mediana de diferencias [IC 95 %] | MARD, puntos porcentuales [IC 95 %] |
|---|---|---|
| 4,8 | 5,0 [5,0 a 5,0] | 0,06 [0,02 a 0,10] |
| 7,0 | 5,0 [5,0 a 5,0] | -0,01 [-0,05 a 0,03] |
| 9,8 | 5,0 [5,0 a 5,0] | -0,09 [-0,13 a -0,04] |
| 12,0 | 5,0 [5,0 a 5,0] | -0,14 [-0,19 a -0,09] |


## Fase 2: suspensión en bucle cerrado (escenario nominal)

Media [IC 95 %] y desviación estándar por política:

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


Diferencias contra la política 0, emparejadas por noche:

| Métrica | B proyección del CGM menos 0 | C nuestro menos 0 |
|---|---|---|
| Noches con sangre < 70 (%) | -12,9 [-15,1 a -11,0] | -13,2 [-15,3 a -11,2] |
| Noches con sangre ≤ 60 (%) | -7,5 [-9,3 a -5,9] | -7,5 [-9,3 a -5,9] |
| Noches con CGM ≤ 60 (%) | -11,1 [-13,2 a -9,2] | -11,3 [-13,4 a -9,4] |
| Minutos < 70 por noche | -34,1 [-38,0 a -30,2] | -34,3 [-38,2 a -30,4] |
| Minutos < 54 por noche | -9,0 [-10,5 a -7,6] | -9,1 [-10,7 a -7,6] |
| Nadir (mg/dL) | 4,7 [4,2 a 5,1] | 4,7 [4,3 a 5,2] |
| Minutos de suspensión por noche | 57,7 [53,1 a 62,5] | 58,6 [54,0 a 63,3] |
| Glucosa a las 07:00 (mg/dL) | 14,4 [13,2 a 15,7] | 15,2 [14,0 a 16,6] |
| Noches > 180 a las 07:00 (%) | 0,0 [0,0 a 0,0] | 0,0 [0,0 a 0,0] |
| Noches con Gs de C < 70, sonaría la alarma (%) | -12,8 [-15,1 a -10,8] | -13,1 [-15,3 a -11,2] |


### Fase 2 por tipo de noche, con diferencias emparejadas contra la política 0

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


### Glucosa a las 07:00 por tipo de noche (solo descriptivo)

| Política | Tipo de noche | Noches con sangre < 70 (%) | Minutos de suspensión | Glucosa a las 07:00, P10 / mediana / P90 | Máxima a las 07:00 | Noches > 180 a las 07:00 (%) |
|---|---|---|---|---|---|---|
| 0 sin suspensión | estable | 0,0 | 0,0 | 118 / 131 / 145 | 153 | 0,0 |
| 0 sin suspensión | basal excesiva | 5,0 | 0,0 | 72 / 87 / 113 | 129 | 0,0 |
| 0 sin suspensión | bolo | 100,0 | 0,0 | 58 / 71 / 79 | 82 | 0,0 |
| 0 sin suspensión | después de ejercicio | 49,2 | 0,0 | 55 / 71 / 115 | 151 | 0,0 |
| B proyección del CGM | estable | 0,0 | 0,2 | 118 / 131 / 145 | 153 | 0,0 |
| B proyección del CGM | basal excesiva | 0,0 | 39,9 | 84 / 97 / 117 | 129 | 0,0 |
| B proyección del CGM | bolo | 98,7 | 200,9 | 90 / 118 / 139 | 160 | 0,0 |
| B proyección del CGM | después de ejercicio | 2,4 | 77,8 | 86 / 100 / 117 | 151 | 0,0 |
| C nuestro | estable | 0,0 | 1,0 | 118 / 131 / 145 | 153 | 0,0 |
| C nuestro | basal excesiva | 0,0 | 42,1 | 85 / 99 / 117 | 132 | 0,0 |
| C nuestro | bolo | 98,0 | 202,0 | 91 / 117 / 139 | 170 | 0,0 |
| C nuestro | después de ejercicio | 1,6 | 77,8 | 86 / 102 / 120 | 151 | 0,0 |


Sensibilidad al ruido de proceso q del filtro C (solo informativa, sobre el conjunto de evaluación, no se usó para ajustar):

| q | Detectados (%) | Adelanto mediano (min) | Falsas alarmas por noche (todas) | MARD (%) |
|---|---|---|---|---|
| 0,0001 | 88,8 | -11 | 0,076 | 6,07 |
| 0,0003 | 89,9 | -6 | 0,077 | 5,71 |
| 0,001 | 89,1 | -3 | 0,089 | 5,73 |
| 0,003 | 89,5 | 0 | 0,106 | 5,92 |
| 0,01 | 89,9 | 2 | 0,132 | 6,19 |
| 0,03 | 92,0 | 3 | 0,172 | 6,44 |
| 0,1 | 93,1 | 3 | 0,227 | 6,75 |
| 0,3 | 94,9 | 6 | 0,305 | 7,07 |
| 1 | 96,4 | 7 | 0,403 | 7,49 |
| 3 | 98,2 | 9 | 0,543 | 7,95 |


### Calibración de Mmax (grilla)

Noches no estables sin suspensión, 1000 noches, semilla 20261128. D en 180 a 420 y f en 1,1 a 1,4, sin cambios. Exigido: 40 a 70 % bajan de 70, nadir mediano de 45 a 60 mg/dL y pendiente máxima mediana de 0,5 a 2 mg/dL/min (entre las que bajan). El elegido es el de mayor margen relativo.

| a | b | Bajan de 70 (%) | Nadir mediano (mg/dL) | Pendiente máxima (mg/dL/min) | % baja, después de ejercicio | % baja, bolo | % baja, basal excesiva | Criterios | Nota |
|---|---|---|---|---|---|---|---|---|---|
| 1,0 | 2,5 | 40,3 | 56,6 | 0,78 | 32,8 | 100,0 | 5,0 | cumple |  |
| 1,0 | 3,0 | 47,2 | 55,2 | 0,69 | 49,2 | 100,0 | 5,0 | cumple | elegido |
| 1,0 | 3,5 | 50,3 | 52,1 | 0,57 | 56,8 | 100,0 | 5,0 | cumple |  |
| 1,0 | 4,0 | 53,0 | 50,1 | 0,56 | 63,2 | 100,0 | 5,0 | cumple |  |
| 1,0 | 4,5 | 54,2 | 48,2 | 0,59 | 66,0 | 100,0 | 5,0 | cumple |  |
| 1,0 | 5,0 | 56,5 | 45,3 | 0,61 | 71,6 | 100,0 | 5,0 | cumple |  |
| 1,0 | 5,5 | 58,3 | 44,6 | 0,62 | 76,0 | 100,0 | 5,0 | no |  |
| 1,0 | 6,0 | 59,0 | 42,4 | 0,65 | 77,6 | 100,0 | 5,0 | no |  |
| 1,2 | 2,5 | 43,2 | 57,9 | 0,76 | 39,6 | 100,0 | 5,0 | cumple |  |
| 1,2 | 3,0 | 49,0 | 55,3 | 0,64 | 53,6 | 100,0 | 5,0 | cumple |  |
| 1,2 | 3,5 | 52,5 | 53,1 | 0,53 | 62,0 | 100,0 | 5,0 | cumple |  |
| 1,2 | 4,0 | 54,5 | 50,2 | 0,53 | 66,8 | 100,0 | 5,0 | cumple |  |
| 1,2 | 4,5 | 57,0 | 47,9 | 0,56 | 72,8 | 100,0 | 5,0 | cumple |  |
| 1,2 | 5,0 | 58,3 | 45,5 | 0,59 | 76,0 | 100,0 | 5,0 | cumple |  |
| 1,2 | 5,5 | 60,3 | 44,6 | 0,61 | 80,8 | 100,0 | 5,0 | no |  |
| 1,2 | 6,0 | 61,0 | 42,6 | 0,64 | 82,4 | 100,0 | 5,0 | no |  |
| 1,5 | 2,5 | 48,0 | 59,7 | 0,67 | 51,2 | 100,0 | 5,0 | cumple |  |
| 1,5 | 3,0 | 53,2 | 55,7 | 0,42 | 63,6 | 100,0 | 5,0 | no |  |
| 1,5 | 3,5 | 56,5 | 53,6 | 0,45 | 71,6 | 100,0 | 5,0 | no |  |
| 1,5 | 4,0 | 59,7 | 50,5 | 0,48 | 79,2 | 100,0 | 5,0 | no |  |
| 1,5 | 4,5 | 61,8 | 48,2 | 0,51 | 84,4 | 100,0 | 5,0 | cumple |  |
| 1,5 | 5,0 | 62,7 | 46,4 | 0,55 | 86,4 | 100,0 | 5,0 | cumple |  |
| 1,5 | 5,5 | 63,2 | 44,6 | 0,59 | 87,6 | 100,0 | 5,0 | no |  |
| 1,5 | 6,0 | 63,7 | 42,9 | 0,62 | 88,8 | 100,0 | 5,0 | no |  |
| 1,8 | 2,5 | 56,7 | 60,9 | 0,33 | 72,0 | 100,0 | 5,0 | no |  |
| 1,8 | 3,0 | 61,5 | 57,0 | 0,36 | 83,6 | 100,0 | 5,0 | no |  |
| 1,8 | 3,5 | 64,2 | 53,6 | 0,41 | 90,0 | 100,0 | 5,0 | no |  |
| 1,8 | 4,0 | 65,2 | 50,3 | 0,46 | 92,4 | 100,0 | 5,0 | no |  |
| 1,8 | 4,5 | 65,8 | 48,5 | 0,50 | 94,0 | 100,0 | 5,0 | no |  |
| 1,8 | 5,0 | 66,2 | 46,4 | 0,54 | 94,8 | 100,0 | 5,0 | cumple |  |
| 1,8 | 5,5 | 66,3 | 44,6 | 0,59 | 95,2 | 100,0 | 5,0 | no |  |
| 1,8 | 6,0 | 66,5 | 42,7 | 0,62 | 95,6 | 100,0 | 5,0 | no |  |
| 2,0 | 2,5 | 65,5 | 61,7 | 0,31 | 93,2 | 100,0 | 5,0 | no |  |
| 2,0 | 3,0 | 67,2 | 57,0 | 0,36 | 97,2 | 100,0 | 5,0 | no |  |
| 2,0 | 3,5 | 67,5 | 53,5 | 0,41 | 98,0 | 100,0 | 5,0 | no |  |
| 2,0 | 4,0 | 67,5 | 50,6 | 0,45 | 98,0 | 100,0 | 5,0 | no |  |
| 2,0 | 4,5 | 67,5 | 48,2 | 0,50 | 98,0 | 100,0 | 5,0 | no |  |
| 2,0 | 5,0 | 67,5 | 45,9 | 0,54 | 98,0 | 100,0 | 5,0 | cumple |  |
| 2,0 | 5,5 | 67,5 | 44,3 | 0,58 | 98,0 | 100,0 | 5,0 | no |  |
| 2,0 | 6,0 | 67,5 | 42,5 | 0,62 | 98,0 | 100,0 | 5,0 | no |  |
| 2,5 | 3,0 | 68,3 | 54,8 | 0,39 | 100,0 | 100,0 | 5,0 | no |  |
| 2,5 | 3,5 | 68,3 | 51,3 | 0,44 | 100,0 | 100,0 | 5,0 | no |  |
| 2,5 | 4,0 | 68,3 | 48,4 | 0,48 | 100,0 | 100,0 | 5,0 | no |  |
| 2,5 | 4,5 | 68,3 | 45,9 | 0,52 | 100,0 | 100,0 | 5,0 | cumple |  |
| 2,5 | 5,0 | 68,3 | 44,3 | 0,56 | 100,0 | 100,0 | 5,0 | no |  |
| 2,5 | 5,5 | 68,3 | 42,3 | 0,59 | 100,0 | 100,0 | 5,0 | no |  |
| 2,5 | 6,0 | 68,3 | 41,1 | 0,63 | 100,0 | 100,0 | 5,0 | no |  |


Elegido: a = 1,0 y b = 3,0.

### Calibración de q del filtro C

Conjunto de calibración: 500 noches, semilla 777, escenario nominal sin suspensión.
Criterio: máximo adelanto mediano de C sujeto a falsas alarmas por noche de C menores o iguales que las de A (0,084) más 0,05. El empate se resuelve por menos falsas alarmas.

| q | Adelanto mediano de C (min) | Detectados (%) | Falsas alarmas por noche de C (todas) | Cumple el tope | Adelanto mediano de A (min), referencia |
|---|---|---|---|---|---|
| 0,0001 | -11 | 82,4 | 0,080 | sí | -6 |
| 0,0003 | -9 | 89,4 | 0,096 | sí | -6 |
| 0,001 | -4 | 90,1 | 0,104 | sí | -6 |
| 0,003 | -1 | 88,0 | 0,118 | sí (vigente) | -6 |
| 0,01 | 1 | 89,4 | 0,152 | no | -6 |
| 0,03 | 3 | 89,4 | 0,188 | no | -6 |
| 0,1 | 4 | 91,5 | 0,244 | no | -6 |
| 0,3 | 6 | 93,7 | 0,312 | no | -6 |
| 1 | 10 | 95,8 | 0,410 | no | -6 |
| 3 | 11 | 96,5 | 0,536 | no | -6 |


q vigente en parametros.yaml: 0,003, cumple el tope. El mejor valor por el criterio en este conjunto es 0,003. No se cambia el q vigente porque sigue cumpliendo el tope.


Fuentes usadas en las figuras: Montserrat y Literata.

Noche de la figura 1: índice 0, C menos A = 5 min. Noche de la figura 4: índice 990.

Tiempo de corrida: 10 s.
