# Especificación del modelo y de los algoritmos

Este documento permite reimplementar la simulación desde cero. Los valores numéricos están en `parametros.yaml`. Tiempos en minutos. La glucosa se calcula en mmol/L y se entrega en mg/dL (× 18).

## 1. Generador de noches

Cada noche dura 480 min y se integra con paso de 1 min. El modelo es el de Hovorka 2004 en la forma de Wilinska 2010. Unidades internas: mmol, mU, kg y min. El peso es 70 kg.

```
G = Q1 / VG
dQ1/dt = -F01c - x1 Q1 + k12 Q2 - FR + max(EGP0 (1 - x3), 0)
dQ2/dt = x1 Q1 - (k12 + x2) Q2
dS1/dt = u(t) - S1/tmaxI
dS2/dt = (S1 - S2)/tmaxI
dI/dt  = S2/(tmaxI VI) - ke I
dxj/dt = -kaj xj + kaj SIj I,   j = 1, 2, 3   (SI1 = SIT, SI2 = SID, SI3 = SIE)
```

El primer término de dQ1/dt es F01c/(VG G) Q1, que es igual a F01c porque Q1 = VG G. Con los volúmenes y flujos escalados por el peso:

- F01c = F01 si G ≥ 4,5 mmol/L. Si no, F01c = F01 G / 4,5.
- FR = 0,003 (G - 9) VG si G ≥ 9 mmol/L. Si no, FR = 0.
- EGP0 = 0,0161, F01 = 0,0097 (mmol/kg/min), VG = 0,16 y VI = 0,12 (L/kg).
- k12 = 0,066, ka1 = 0,006, ka2 = 0,06, ka3 = 0,03, ke = 0,138 (1/min) y tmaxI = 55 min.
- SIT = 51,2e-4, SID = 8,2e-4 y SIE = 520e-4 (1/min por mU/L).

Variables: Q1 y Q2 (masa de glucosa, mmol), S1 y S2 (insulina subcutánea, mU), I (insulina plasmática, mU/L), x1, x2 y x3 (acción de la insulina sobre transporte, eliminación y producción hepática).

### Basal correcta y escala relativa

Cada persona sortea Gb ~ U(6,0, 7,5) mmol/L. Su basal correcta es la infusión constante u* (mU/min) cuyo equilibrio da G = Gb. En equilibrio x_j = SI_j I, Q2 = x1 Q1 / (k12 + x2) y dQ1/dt = 0, lo que deja una ecuación en I que se resuelve numéricamente (brentq). Luego u* = I VI ke.

La infusión u(t) de la simulación es relativa: 1 es u*, 0 es suspendida y f es f veces u*. Un bolo de D minutos de basal suma D u* mU a S1 de golpe.

### Estado inicial y variabilidad

- Insulina en equilibrio con u = 1: S1 = S2 = tmaxI u*, I = u* / (VI ke), x_j = SI_j I.
- Glucosa inicial G0 ~ U(110, 170) mg/dL, distinta de Gb. Q2 parte en su cuasi-equilibrio x1 Q1 / (k12 + x2).
- Variabilidad entre noches: un solo factor lognormal con desviación 0,2 en log multiplica SIT, SID y SIE.

Integración: Runge-Kutta de orden 4 con paso de 1 min, con u constante dentro de cada paso. Después de cada paso se aplica un piso G ≥ 20 mg/dL. Un bolo se aplica al inicio del minuto t_on.

Tipos de noche, en proporciones exactas 40 %, 20 %, 25 % y 15 % barajadas:

- estable (40 %): u = 1 toda la noche.
- basal excesiva (20 %): u = f desde el inicio, con f ~ U(f_min, f_max).
- después de ejercicio (25 %): u = 1 (la basal correcta) y la sensibilidad a la insulina aumentada, ver más abajo.
- bolo de corrección (15 %): u = 1 y un bolo D ~ U(bolo_min, bolo_max) en t_on = piso de U(0, 180).

### Noche después de ejercicio

El ejercicio de la tarde aumenta la demanda de glucosa durante la noche (McMahon et al. 2007 describieron más demanda de glucosa 7 a 11 h después del ejercicio de la tarde). Se modela multiplicando SIT y SID, y no SIE, por

```
m(t) = 1 + (Mmax - 1) (1 - exp(-t / tau_e)),   t en min desde las 23:00
```

con Mmax ~ U(Mmax_min, Mmax_max) y tau_e ~ U(60, 180) min. Las dos ecuaciones afectadas pasan a dx1/dt = -ka1 x1 + ka1 SIT m(t) I y dx2/dt = -ka2 x2 + ka2 SID m(t) I. En las demás noches Mmax = 1 y m(t) = 1, de modo que una noche de ejercicio con Mmax = 1 es idéntica a una estable. La forma de m(t) y los rangos de Mmax y tau_e son supuestos.

## 2. Sensor

Glucosa intersticial por difusión de primer orden desde la sangre (en mg/dL):

```
dGi/dt = (G - Gi)/tau,   Gi(0) = G(0)
Gi[k+1] = a Gi[k] + (1 - a) G[k] + (1 - tau (1 - a)/dt) (G[k+1] - G[k]),   a = exp(-dt/tau)
```

Es la solución exacta cuando G es lineal entre muestras de 1 min. El tau real de cada noche es U(4,8, 9,8), o un valor fijo en el barrido.

Lectura del CGM en el minuto t, que se toma cada 5 min (t = 0, 5, ..., 480):

```
y(t) = redondeo( clip( g (Gi(t) + e(t)) - a(t), 40, 400 ) )
```

- e(t): ruido AR(1) con e[t] = 0,95 e[t-1] + w[t], de desviación estacionaria sigma (nominal 5, barrido 3, 5 y 8).
- g ~ N(1, 0,05): error de ganancia por noche.
- a(t): artefacto de compresión, solo en el escenario que lo activa. En 20 % de las noches es un hundimiento trapezoidal de 30 a 50 mg/dL, duración total de 20 a 40 min con rampas de 5 min, en un instante inicial uniforme tal que quepa en la noche. La sangre no cambia.

## 3. Algoritmos

Todos son causales. En el instante k solo usan lecturas hasta k. Cada uno entrega una estimación de la glucosa en sangre (est), una pendiente (pend) y una proyección a 30 min (proy).

- **A, CGM simple.** La señal es la lectura y.
- **B, proyección del CGM.** Recta de mínimos cuadrados sobre las últimas 7 lecturas (30 min). est es el valor de la recta en k, pend su pendiente y proy = est + 30 pend. Vale NaN hasta tener 7 lecturas.
- **C, nuestro.** Filtro de Kalman con estado [Gs, s, Gi, n]. Gs es la glucosa en sangre, s su pendiente, Gi la intersticial y n el ruido de color del sensor:

  ```
  dGs/dt = s,   ds/dt = w (ruido blanco, densidad q),   dGi/dt = (Gs - Gi)/tau
  n[k+1] = phi n[k] + v,   phi = 0,95^5,   var(v) = sigma² (1 - phi²)
  y = Gi + n + r,   var(r) = 1/12
  ```

  - tau = 7 min fijo. Las tres primeras ecuaciones se discretizan de forma exacta con el método de Van Loan para dt = 5 min. n se discretiza en pasos de 5 min a partir de su ecuación por minuto (0,95 y sigma = 5 mg/dL son propiedades conocidas del sensor). r es la varianza residual de la medición, el redondeo a 1 mg/dL.
  - El filtro no modela el error de ganancia por noche.
  - Inicio: Gs = Gi = primera lectura, s = 0, n = 0, covarianza diagonal con desviaciones 20, 1, 20 y 5.
  - Salidas: est = Gs, pend = s y proy = Gs + 30 s.
  - El valor de q se afina con `calibrar_kalman.py` (ver sección 6).
- **C-oráculo.** Igual que C, pero con el tau real de cada noche.
- **D, derivada directa.** est = y[k] + 7 (y[k] - y[k-1]) / 5, sin filtro.

### Reglas de alarma (fase 1)

La señal es la lectura para A, la proyección para B y la estimación para C, C-oráculo y D. Suena una alarma cuando la señal baja de 70. Se vuelve a armar solo cuando la señal vuelve a ser 80 o más.

## 4. Bomba (fase 2)

Se evalúa cada 5 min con la proyección y la pendiente del algoritmo de la política (B o C):

1. Si la bomba está activa y proy < 80, se suspende (u = 0).
2. Si está suspendida y lleva al menos 30 min, con proy >= 80 y pend >= 0, se reanuda.
3. Si lleva 120 min suspendida, se reanuda sin más condiciones.
4. Al reanudar, u vuelve al valor de la noche (1 o f). La suspensión se vuelve a evaluar recién en la decisión siguiente.

El bolo ya inyectado no se retira. La fisiología se integra por tramos de 5 min entre decisiones, así que la suspensión cambia la sangre y el sensor mide esa sangre. Las tres políticas son 0 (sin suspensión), B y C.

## 5. Métricas

- **Evento de hipoglucemia:** G < 70 durante al menos 15 min consecutivos. El instante del cruce es el primer minuto bajo 70.
- **Detección y adelanto:** un evento está detectado si hay una alarma entre 60 min antes del cruce y 30 min después. El adelanto es el cruce menos la primera alarma de esa ventana. Positivo es antes del cruce real.
- **Falsa alarma:** alarma sin G < 70 en ningún minuto entre su instante y 30 min después.
- **MARD:** media de |est - G| / G × 100 sobre las muestras desde el minuto 30. Para A, la estimación es la lectura. Para B, el valor de la recta en k.
- **Sesgo en caída:** media ponderada de (est - G) / G × 100 en las muestras donde la pendiente central de la sangre es menor que -2 mg/dL/min (caída rápida) o menor que -1 mg/dL/min (caída moderada, umbral adicional informativo). Vale n/d si no hay ninguna muestra.
- **Fase 2, por tipo de noche:** las mismas métricas se resumen también dentro de cada tipo, con IC por bootstrap sobre las noches de ese tipo y las diferencias contra la política 0 emparejadas por noche.
- **Fase 2, por noche:**
  - sangre < 70 en algún minuto y sangre ≤ 60 en algún minuto.
  - CGM ≤ 60 en alguna lectura.
  - minutos < 70 y < 54 en los 480 min.
  - nadir.
  - minutos con u = 0.
  - G a los 480 min y si es mayor que 180.
  - si la Gs estimada por C baja de 70 en algún momento.
- **Cota de hiperglucemia:** cada noche parte en equilibrio con G0 = Gb, se suspende la bomba 120 min y luego se reanuda la basal hasta los 480 min. Se mide la subida a los 120 min y la subida máxima posterior.
- **Incertidumbre:** media, desviación estándar e IC 95 % por percentil con 1000 remuestreos bootstrap sobre las noches. Las diferencias entre algoritmos o políticas usan los mismos índices de remuestreo, es decir, están emparejadas por noche. Las medianas de adelanto se remuestrean por evento.

## 6. Ajuste de q y números aleatorios

**Ajuste de q.** Con una semilla distinta de la de evaluación (777) y 500 noches nominales sin suspensión, se prueba una grilla de q. Se elige el q que maximiza el adelanto mediano de la alarma de C (Gs < 70, con histéresis), sujeto a que las falsas alarmas por noche de C en todas las noches no pasen de las de A más 0,05. El empate se resuelve por menos falsas alarmas. Cuando cambia el generador de noches, el q vigente solo se reajusta si deja de cumplir ese tope.

**Calibración de las noches.** `calibrar_noches.py` recorre una grilla de (a, b) = (Mmax_min, Mmax_max) en bucle abierto y elige el par con mayor margen relativo respecto de los criterios: entre 40 % y 70 % de las noches no estables bajan de 70, nadir mediano de las que bajan entre 45 y 60 mg/dL y mediana de su pendiente máxima de caída entre 0,5 y 2 mg/dL/min.

**Números aleatorios.** Una semilla maestra deriva flujos independientes: noches, sensor, compresión, bootstrap, eventos y figuras. Todos los escenarios y políticas usan las mismas noches y los mismos sorteos del sensor. El ruido se sortea con varianza 1 y se escala por sigma, de modo que los escenarios de ruido comparten la misma forma de ruido.
