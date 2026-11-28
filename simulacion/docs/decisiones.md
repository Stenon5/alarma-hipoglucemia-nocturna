# Decisiones de implementación

Lo que decidí yo porque el diseño no lo especificaba, y por qué. Las cifras de resultados están en `results/resumen.md`.

## 1. Entorno

- Python 3.11.9 (`C:\Users\eario\AppData\Local\Programs\Python\Python311`). Tenía numpy, scipy y matplotlib. Instalé con pip pyyaml, pytest y ruff.
- Se corre con `python run_all.py`. Tarda unos 10 s.

## 2. Modelo fisiológico: de Bergman a Hovorka

La primera versión usaba un Bergman mínimo con SI (I - 1). Cuando la insulina baja, el clearance neto de glucosa cambiaba de signo y la glucosa crecía de forma exponencial (máximos sobre 1500 mg/dL). Eso invalidaba la glucosa de las 07:00. Se reemplazó por el modelo de Hovorka 2004 en la forma de Wilinska 2010. Las ecuaciones están en `docs/especificacion.md`.

Verificación de los parámetros:

- No pude abrir Hovorka 2004 ni Wilinska 2010: PMC bloquea el acceso automático y las otras páginas devolvieron páginas de verificación.
- Sí encontré una fuente secundaria abierta, el preprint de arXiv 2609.31259 (Tabla 1), que lista los mismos valores de Hovorka: k12 = 0,066, EGP0 = 0,0161, ka1 = 0,006, SIT = 51,2e-4, ka2 = 0,06, SID = 8,2e-4, ka3 = 0,03, SIE = 520e-4, constante de absorción de 55 min, ke = 0,138, VG = 0,16, VI = 0,12 y F01 = 0,0097. Coinciden con los dados en el encargo. Quedan marcados "fuente secundaria" en `parametros.yaml`.
- Sin verificar: el umbral de 4,5 mmol/L de F01c, el aclaramiento renal FR = 0,003 (G - 9) VG con umbral de 9 mmol/L, y el peso de 70 kg. Vienen del encargo.

Otras decisiones:

- Basal correcta por persona: se resuelve en cada noche con `brentq` (la ecuación en I tiene una única raíz entre 0 y 1/(factor × SIE), porque ahí la producción hepática se anula). Sale entre 3,3 y 11,9 mU/min según el factor de sensibilidad (0,20 a 0,72 U/h, mediana 0,38 U/h).
- El factor de sensibilidad de cada noche, lognormal con sd 0,2 en log, multiplica a la vez SIT, SID y SIE.
- G0 ~ U(110, 170) mg/dL. Como Gb está entre 108 y 135 mg/dL, las noches estables parten desviadas del equilibrio y se acercan a Gb durante la noche (a las 07:00 quedan entre 118 y 145 mg/dL, percentiles 10 a 90).
- Integración RK4 con paso de 1 min. Una prueba compara con `solve_ivp` (rtol 1e-10) y el error máximo es menor que 0,05 mg/dL.
- El bolo se aplica en el minuto entero t_on = piso del sorteo.
- Piso numérico de 20 mg/dL sobre Q1.
- Las variables de todas las noches se sortean siempre y luego se enmascaran por tipo. Así cambiar el rango de un tipo no altera los sorteos del resto.
- Las proporciones de tipos son exactas y barajadas, no sorteadas.
- El modelo sigue sin contrarregulación (peor caso).

## 3. Noches y calibración

### Tipos de noche

Hay 4 tipos, con proporciones del diseño: estable 40 %, basal excesiva 20 %, después de ejercicio 25 % y bolo 15 %.

El tipo "después de ejercicio" multiplica SIT y SID (no SIE) por m(t) = 1 + (Mmax - 1)(1 - exp(-t/tau_e)), con t desde las 23:00, Mmax ~ U(a, b) y tau_e ~ U(60, 180) min. La basal queda la correcta (u = 1). La causa que representa es la más típica de hipoglucemia nocturna: la sensibilidad a la insulina aumentada después del ejercicio de la tarde (McMahon et al. 2007 describieron más demanda de glucosa 7 a 11 h después de ese ejercicio). La forma de m(t) y los rangos de Mmax y tau_e son supuestos, marcados así en `parametros.yaml`.

Dentro del RK4, m(t) se evalúa en t, t + 0,5 y t + 1 min. Dos pruebas cubren el modelo: con Mmax = 1 la noche es idéntica a una estable (no hay doble efecto), y SIE (dx3/dt) no depende del multiplicador.

### Calibración anterior y por qué cambió

La calibración anterior (f de 1,1 a 1,4 y D de 180 a 420 minutos de basal) forzaba bolos grandes para alcanzar una pendiente máxima de 1 mg/dL/min. El resultado era que casi toda la hipoglucemia salía de bolos ya inyectados que la suspensión no puede retirar. Se agregó el tipo "después de ejercicio" y se cambiaron los criterios.

### Calibración nueva

Criterios, sobre todas las noches no estables y sin suspensión: entre 40 % y 70 % baja de 70, nadir mediano de las que bajan entre 45 y 60 mg/dL, y mediana de la pendiente máxima de las que bajan entre 0,5 y 2 mg/dL/min.

Ajusté solo a y b de Mmax, con una grilla de 47 combinaciones (a entre 1,0 y 2,5 y b entre 2,5 y 6,0, con a menor que b). `calibrar_noches.py` escribe la tabla completa en `results/calibracion_noches.md` y en `results/resumen.md`. De las 47, 18 cumplen los tres criterios. Elegí la de mayor margen relativo respecto de los criterios: a = 1,0 y b = 3,0. No hizo falta tocar D ni f, que siguen en 180 a 420 y 1,1 a 1,4.

Resultado con las 1000 noches:

| Tipo de noche | Noches | Bajan de 70 (%) | Nadir mediano de las que bajan (mg/dL) | Pendiente máxima mediana de las que bajan (mg/dL/min) |
|---|---|---|---|---|
| estable | 400 | 0,0 | n/d | n/d |
| basal excesiva | 200 | 5,0 | 68,1 | 0,18 |
| bolo | 150 | 100,0 | 45,3 | 0,98 |
| después de ejercicio | 250 | 49,2 | 60,3 | 0,30 |
| todas las no estables | 600 | 47,2 | 55,2 | 0,69 |

Las tres metas globales se cumplen con margen (47,2 % está entre 40 y 70, 55,2 entre 45 y 60, 0,69 entre 0,5 y 2).

Consecuencias que conviene tener presentes:

- La pendiente máxima de las noches después de ejercicio es baja (0,30 mg/dL/min), porque la sensibilidad sube de forma gradual y los efectos de Hovorka son lentos (ka1 = 0,006). La mediana global de 0,69 sale de mezclar estas con los bolos.
- El nadir mediano de las noches de ejercicio que bajan es 60,3, es decir, son hipoglucemias leves y lentas.
- Las noches de basal excesiva casi no bajan (5 %). Con f de hasta 1,4 la caída es lenta.
- No hay caídas de más de 2 mg/dL/min. Por eso el sesgo en caída rápida del diseño da n/d. Se agregó un umbral adicional informativo de 1 mg/dL/min, con 551 muestras.
- La calibración se hizo sobre las mismas noches de la evaluación (la semilla maestra), igual que antes. Con otra semilla los porcentajes variarían unos puntos.

Comprobación de la cota de hiperglucemia (sin cambios respecto de la versión anterior, porque esa prueba se hace sin ejercicio):

- Con la bomba suspendida 120 min desde la basal correcta, la glucosa sube 14,6 mg/dL (mediana, máximo 15,1). Es una subida de decenas de mg/dL en el extremo bajo, no de cientos.
- Si luego se reanuda la basal, la subida máxima hasta las 07:00 es de 65,4 mg/dL (mediana, máximo 67,0) y la glucosa máxima de esa prueba es 198 mg/dL.
- El máximo de toda la fase 2, en las tres políticas, es 170 mg/dL, muy por debajo de los 400. Ninguna noche pasa de 180 a las 07:00.

## 4. Sensor

- Lectura limitada a 40 y 400 mg/dL, como hacen los monitores reales. No estaba en el diseño. Afecta sobre todo a las noches con hipoglucemia profunda, donde el CGM marca 40 aunque la sangre esté más baja.
- El artefacto de compresión empieza en un instante uniforme tal que el hundimiento entero quepa en la noche. La duración de 20 a 40 min incluye las dos rampas de 5 min. Se resta de la lectura después de la ganancia.
- El ruido se sortea con varianza 1 y se escala por sigma. Los sorteos de compresión se hacen siempre, aunque el escenario no los use.
- El sensor parte del equilibrio con G0.

## 5. Algoritmos

- Muestras en t = 0, 5, ..., 480 (97 lecturas). Un algoritmo sin datos suficientes entrega NaN y un NaN no dispara alarmas ni suspensión.
- Prior del Kalman: Gs = Gi = primera lectura, pendiente 0, n = 0, desviaciones 20, 1, 20 y 5. Son supuestos.
- **Filtro de C con ruido de color.** El estado es [Gs, pendiente, Gi, n] con n[k+1] = 0,95 n[k] + w por minuto, discretizado en pasos de 5 min (phi = 0,95^5) con la varianza que da sigma = 5 mg/dL estacionaria, y la medición es Gi + n. El coeficiente 0,95 y sigma = 5 son propiedades conocidas del sensor.
- La medición lleva una varianza residual de 1/12 (el redondeo a 1 mg/dL), que es un supuesto. Sin ella el filtro sería singular.
- El filtro no modela el error de ganancia de 5 % por noche, que sigue sin corregirse.
- **Ajuste de q.** Criterio: máximo adelanto mediano de C (alarma con Gs < 70), sujeto a que las falsas alarmas por noche de C en todas las noches no pasen de las de A más 0,05. Conjunto de 500 noches con semilla 777, escenario nominal sin suspensión.
- **Reajuste de q en esta versión.** El generador de noches cambió y con las noches nuevas el q anterior (0,01) dejó de cumplir el tope: tenía 0,152 falsas alarmas por noche contra un tope de 0,134 (A tiene 0,084 más 0,05). Reajusté con el mismo criterio. Salió q = 0,003 (adelanto mediano de -1 min en ese conjunto, contra -6 de A, y 0,118 falsas alarmas). Tabla completa en `results/calibracion_q.md` y en `results/resumen.md`.

| q | Adelanto mediano de C (min) | Detectados (%) | Falsas alarmas por noche de C | Cumple el tope |
|---|---|---|---|---|
| 0,0001 | -11 | 82,4 | 0,080 | sí |
| 0,0003 | -9 | 89,4 | 0,096 | sí |
| 0,001 | -4 | 90,1 | 0,104 | sí |
| 0,003 | -1 | 88,0 | 0,118 | sí, elegido |
| 0,01 | 1 | 89,4 | 0,152 | no |
| 0,03 | 3 | 89,4 | 0,188 | no |
| 0,1 | 4 | 91,5 | 0,244 | no |
| 0,3 | 6 | 93,7 | 0,312 | no |
| 1 | 10 | 95,8 | 0,410 | no |
| 3 | 11 | 96,5 | 0,536 | no |

## 6. Métricas

- Eventos: se cuentan todos los que cumplen los 15 min. El instante del cruce es el primer minuto bajo 70.
- Adelanto: se toma la primera alarma dentro de la ventana de 60 min antes a 30 min después del cruce. La resolución es de 5 min, porque las alarmas ocurren en las muestras.
- Falsa alarma: sin sangre < 70 en ningún minuto desde la alarma hasta 30 min después (incluye el minuto de la alarma).
- MARD y sesgo: desde el minuto 30, para dar a B la misma cantidad de datos que a los demás. Para B, la estimación comparada es el valor de la recta de mínimos cuadrados en el instante actual. La pendiente de la sangre es la diferencia central de la serie de 1 min.
- Bootstrap sobre noches para medias y razones. Las medianas de adelanto se remuestrean por evento (casi todas las noches tienen un solo evento). Intervalos por percentiles 2,5 y 97,5. Las diferencias de adelanto comparan solo los eventos detectados por ambos algoritmos.
- Como el adelanto es múltiplo de 5 min y las diferencias entre algoritmos son muy regulares, varios intervalos de la diferencia de medianas salen sin ancho (por ejemplo 5,0 [5,0 a 5,0]). No es un error, es la resolución de la rejilla.
- Fase 2: el criterio "la Gs estimada de C baja de 70" cuenta cualquier muestra con Gs < 70.
- Fase 2 por tipo de noche: el bootstrap remuestrea dentro de cada tipo y usa los mismos índices para las tres políticas, así las diferencias contra la política 0 siguen emparejadas por noche.

## 7. Bomba

- Se decide también en t = 0.
- Tras reanudar, la reevaluación para volver a suspender ocurre 5 min después (la basal corre al menos un intervalo). Si se reevaluara en el mismo instante, el máximo de 120 min no tendría efecto real.
- La pendiente usada para reanudar es la del propio algoritmo de la política.

## 8. Estructura

Agregué módulos que la estructura propuesta no listaba:

- `parametros.py`: lee el YAML y deriva generadores aleatorios.
- `simulacion.py`: el bucle que une fisiología, sensor, algoritmos y bomba.
- `informe.py`: escribe csv y tablas de markdown.
- `calibrar_kalman.py` (en la raíz): ajuste de q, escribe `results/calibracion_q.md` y `.csv`. Solo propone reajustar q si el valor vigente deja de cumplir el tope.
- `calibrar_noches.py` (en la raíz): grilla de a y b de Mmax, escribe `results/calibracion_noches.md`.

`results/` tiene un csv de resumen por escenario de la fase 1 (con el barrido de tau) y por política de la fase 2, más un csv por noche y un csv por tipo de noche de cada política. `resumen.md` reúne todas las tablas.

## 9. Figuras

- Montserrat y Literata están instaladas en la carpeta de fuentes del usuario de Windows (`%LOCALAPPDATA%\Microsoft\Windows\Fonts`). Matplotlib no las ve por defecto, así que `figuras.py` las registra desde ahí. Si no existen, usa DejaVu Sans.
- La letra griega tau no existe en Montserrat. Se escribe con mathtext.
- Figura 1: entre las noches de bolo con evento detectado por A y por C, la de diferencia de adelanto (C menos A) más cercana a la mediana.
- Figura 4: ahora muestra una noche después de ejercicio. Se elige entre las noches de ese tipo que bajan de 70 sin suspensión, la que tiene mejora del nadir con C (nadir con C menos nadir sin suspensión) más cercana a la mediana de ese tipo. Se limitó a las que bajan porque una noche que no baja no ilustra la suspensión.
- La figura 2 muestra las falsas alarmas por noche en todas las noches. Las de noches estables están en la tabla.
- En la figura 5 el panel de noches sobre 180 a las 07:00 queda vacío (0 % en las tres políticas) y lo dice con un texto.

## 10. Resultados raros o que contradicen lo esperado

- **La suspensión ahora sí reduce la hipoglucemia, pero casi todo el efecto viene de las noches de ejercicio.** En todas las noches, las con sangre bajo 70 bajan de 28,3 % a 15,4 % con B y 15,1 % con C. En noches de ejercicio bajan de 49,2 % a 2,4 % y 1,6 %. En noches de bolo la suspensión no basta: 100 % bajan sin suspensión y 98,7 % y 98,0 % con ella (lo que baja es el tiempo bajo 70, de 249,9 a 150,7 y 149,8 min por noche), porque el bolo ya inyectado no se retira.
- **C mejora a A en el adelanto, pero no en el MARD global.** El adelanto mediano de la alarma de C es de 0 min contra -6 de A (diferencia emparejada de 5 min, IC 5 a 5). El MARD de C es 5,92 % contra 5,94 % de A, sin diferencia. Con caídas de más de 1 mg/dL/min el sesgo de C es 5,6 % y el de A 8,6 %.
- **B adelanta más que C**, 23 min contra 0, pero con 0,454 falsas alarmas por noche contra 0,106 de C y 0,084 de A.
- **En la suspensión B y C son casi iguales** en todos los tipos de noche.
- **C da algo de suspensión espuria en noches estables:** 1,0 min por noche contra 0,2 de B.
- **Costo del tau poblacional.** Con tau real de 7 min C y C-oráculo son iguales (1 min). Con 9,8 min C queda en -3 y C-oráculo en 1. Con 12 min, fuera del rango medido, C queda en -4 y C-oráculo en 1. Con 4,8 min C queda en 2 y C-oráculo en 1.
- **Sesgo en caída rápida sin datos.** El generador no produce caídas de más de 2 mg/dL/min, así que esa métrica es n/d y no se puede comparar con Eichenlaub et al. 2025.
- **Las hipoglucemias de ejercicio son lentas y leves** (pendiente máxima mediana de 0,30 mg/dL/min, nadir mediano de 60,3). Con un ejercicio más intenso o más sensibilidad el nadir bajaría, pero entonces la calibración global saldría de los límites.
