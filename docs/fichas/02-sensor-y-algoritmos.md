---
revisado: 5eafe94 2026-12-03
archivos: [simulacion/src/alarma_nocturna/sensor.py, simulacion/src/alarma_nocturna/algoritmos.py, simulacion/parametros.yaml]
---

# Sensor de glucosa y algoritmos de estimación

Simula lo que lee un monitor continuo de glucosa (CGM, Continuous Glucose Monitor) y compara 5 algoritmos que intentan adivinar la glucosa real de la sangre a partir de esas lecturas. Parte de la glucosa que produce la ficha [01](01-modelo-fisiologico.md).

## Entender

**Por qué existe.** El CGM no mide la sangre. Mide el líquido entre las células, al que la glucosa llega con atraso. Si la glucosa cae, la lectura va detrás y la alarma suena tarde. Los algoritmos tratan de corregir ese atraso sin amplificar el ruido del sensor.

**Qué es tau.** El código modela el sensor con un sistema de primer orden: dGi/dt = (G - Gi)/tau, con G la glucosa de la sangre y Gi la del líquido intersticial (`simulacion/src/alarma_nocturna/sensor.py:11`). Tau es la constante de tiempo: cuánto tarda Gi en recorrer cerca de dos tercios de un salto de G (la prueba del escalón lo comprueba en `simulacion/tests/test_sensor.py:6-12`). No es un retraso fijo que corre la curva entera. Suaviza y atrasa a la vez. Tau varía entre personas: el código sortea uno por noche entre 4,8 y 9,8 min (`simulacion/src/alarma_nocturna/sensor.py:60`, `simulacion/parametros.yaml:68-69`).

**Hipótesis que usa el código.** Es una aproximación y estas son sus suposiciones:

- Un solo compartimento lineal, con el mismo tau al subir y al bajar la glucosa (`simulacion/src/alarma_nocturna/sensor.py:27-31`).
- Tau constante toda la noche. No cambia con la perfusión, con la postura ni con la compresión (`simulacion/README.md:176`, `simulacion/src/alarma_nocturna/sensor.py:60`).
- La glucosa de la sangre es una recta entre un minuto y el siguiente (`simulacion/src/alarma_nocturna/sensor.py:11`).
- El sensor parte en equilibrio con la sangre (`simulacion/src/alarma_nocturna/sensor.py:14`).
- Los algoritmos suponen el mismo tau poblacional de 7 min para todos, aunque el real varíe (`simulacion/parametros.yaml:95`, `simulacion/src/alarma_nocturna/algoritmos.py:162`).

**Cómo funciona el sensor**, desde `generar_sensor()`:

1. Sortea por noche el tau, un error de ganancia de 5 % y un ruido AR(1) (autorregresivo de orden 1: cada valor depende del anterior, con coeficiente 0,95 por minuto) (`simulacion/src/alarma_nocturna/sensor.py:60-68`).
2. Avanza el líquido intersticial con la solución exacta de la difusión, minuto a minuto (`simulacion/src/alarma_nocturna/sensor.py:27-31`, `simulacion/src/alarma_nocturna/simulacion.py:73`).
3. `lectura()` entrega ganancia por (intersticial más ruido), menos el artefacto de compresión si el escenario lo pide, limitada a 40 y 400 mg/dL y redondeada a entero (`simulacion/src/alarma_nocturna/sensor.py:81-88`).

**Cómo funcionan los algoritmos**, desde `crear_algoritmos()` (`simulacion/src/alarma_nocturna/algoritmos.py:156-179`). Cada uno recibe la lectura cada 5 min con `paso()` y devuelve la estimación, la pendiente y la proyección a 30 min (`simulacion/src/alarma_nocturna/algoritmos.py:3-9`):

- A: la lectura cruda (`simulacion/src/alarma_nocturna/algoritmos.py:41-49`).
- B: una recta de mínimos cuadrados sobre las últimas 7 lecturas, proyectada a 30 min. Hasta tener 7 lecturas entrega NaN (`simulacion/src/alarma_nocturna/algoritmos.py:52-74`).
- C: filtro de Kalman. Mantiene una estimación y su incertidumbre. En cada lectura mezcla lo que predice el modelo con lo que midió el sensor, en proporción a cuánto confía en cada uno. Su estado es [Gs, pendiente, Gi, n], con n el ruido del sensor como un estado más (`simulacion/src/alarma_nocturna/algoritmos.py:77-134`). Usa tau de 7 min.
- CO, C-oráculo: igual que C pero con el tau real de cada noche. No existe en la práctica y sirve para medir cuánto cuesta equivocarse de tau (`simulacion/src/alarma_nocturna/algoritmos.py:177`).
- D: derivada directa entre 2 lecturas seguidas, Gs = lectura + tau (lectura - lectura anterior)/5 (`simulacion/src/alarma_nocturna/algoritmos.py:137-153`).

La alarma usa la proyección para B y la estimación para los demás (`simulacion/src/alarma_nocturna/algoritmos.py:194-196`). Suena bajo 70 y se rearma sobre 80 (`simulacion/parametros.yaml:91-92`, `simulacion/src/alarma_nocturna/metricas.py:13-27`).

**Derivar con 2 lecturas amplifica el ruido.** D multiplica la diferencia entre 2 lecturas por tau/dt, que es 1,4 (`simulacion/src/alarma_nocturna/algoritmos.py:150-152`, `simulacion/parametros.yaml:12`). Un error en una de las dos lecturas entra grande en la estimación. Con el ruido nominal D sube el error medio (MARD, Mean Absolute Relative Difference) de 5,94 % en A a 7,50 %, y las falsas alarmas por noche de 0,084 a 0,412 (`simulacion/results/resumen.md:49`, `simulacion/results/resumen.md:53`). Con ruido alto el MARD pasa de 7,60 % a 10,58 % (`simulacion/results/resumen.md:117`, `simulacion/results/resumen.md:121`). Cómo lo enfrentan los otros:

- B promedia 7 lecturas en vez de 2 (`simulacion/src/alarma_nocturna/algoritmos.py:55-74`). Su MARD queda en 5,97 %, mejor que D (`simulacion/results/resumen.md:50`). Pero al proyectar 30 min multiplica la pendiente por 30 y recupera el ruido: 0,454 falsas alarmas por noche, más que D (`simulacion/results/resumen.md:50`, `simulacion/results/resumen.md:53`). Adelanta la alarma 23 min contra 7 de D.
- C filtra con un modelo del sensor, el ruido AR(1) incluido (`simulacion/src/alarma_nocturna/algoritmos.py:78-82`). Queda con MARD 5,92 % y 0,106 falsas alarmas por noche (`simulacion/results/resumen.md:51`). Paga con menos adelanto, 0 min contra 23 de B. Ese trato lo fijó la calibración de q: máximo adelanto sin pasar de las falsas alarmas de A más 0,05 (`simulacion/calibrar_kalman.py:1-8`).

**Compresión del sensor durante el sueño.** Si la persona se acuesta sobre el sensor, la presión baja la lectura sin que baje la glucosa. Lo que hace el código: en el 20 % de las noches inserta un hundimiento de 30 a 50 mg/dL, de 20 a 40 min, con rampas de 5 min, en un instante al azar (`simulacion/src/alarma_nocturna/sensor.py:70-77`, `simulacion/parametros.yaml:75-81`). Se resta de la lectura solo en el escenario `compresion` (`simulacion/src/alarma_nocturna/sensor.py:85-86`). Lo que no hace:

- Ningún algoritmo detecta ni descarta lecturas por compresión (`simulacion/src/alarma_nocturna/algoritmos.py:120-134`).
- El episodio no depende de la postura, ni de la glucosa, ni del tipo de noche (`simulacion/src/alarma_nocturna/sensor.py:71-75`).
- Solo se simula en la fase 1, sin bomba. En la fase 2 la compresión está apagada, así que no se mide cuánta insulina se suspendería por una caída falsa (`simulacion/run_all.py:63`, `simulacion/run_all.py:83`).

Con compresión, las falsas alarmas en noches estables suben de 0,003 a 0,175 en B y de 0,000 a 0,145 en D, y casi no cambian en A (0,015) y C (0,018) (`simulacion/results/resumen.md:151-155`). Deducción: B y D reaccionan más porque proyectan una pendiente falsa, mientras C alarma con la estimación.

## Consultar

| Elemento | Qué es | Valor por defecto | Dónde |
| --- | --- | --- | --- |
| `tau_real_min`, `tau_real_max` | Rango del tau real del sensor | 4,8 a 9,8 min | `simulacion/parametros.yaml:68-69` |
| `tau_poblacional` | Tau que suponen C y D | 7 min | `simulacion/parametros.yaml:95` |
| `sigma_nominal` | Desviación del ruido del sensor | 5 mg/dL | `simulacion/parametros.yaml:71` |
| `ar1_coef` | Memoria del ruido por minuto | 0,95 | `simulacion/parametros.yaml:70` |
| `horizonte_proyeccion` | Cuánto se proyecta | 30 min | `simulacion/parametros.yaml:93` |
| `B_ventana_puntos` | Lecturas que usa B | 7 | `simulacion/parametros.yaml:94` |
| `q_pendiente` | Cuánto puede cambiar la pendiente según C | 0,003 | `simulacion/parametros.yaml:97` |
| `umbral_alarma`, `umbral_rearme` | Cuándo suena y se rearma la alarma | 70 y 80 mg/dL | `simulacion/parametros.yaml:91-92` |
| `escenarios` | Ruido bajo, nominal, alto y con compresión | sigma 3, 5, 8 y 5 | `simulacion/parametros.yaml:83-87` |
| `tau_barrido` | Taus reales que se prueban | 4,8, 7, 9,8 y 12 | `simulacion/parametros.yaml:88` |

Resultados nominales, 1000 noches (`simulacion/results/resumen.md:49-53`): A detecta 87,0 % con adelanto mediano de -6 min. B 90,6 % y 23 min. C 89,5 % y 0 min. D 96,0 % y 7 min. El adelanto negativo es una alarma que suena después de que la sangre ya bajó de 70.

## Hacer

1. Para cambiar el tau poblacional, edita `simulacion/parametros.yaml:95`. Lo leen C y D (`simulacion/src/alarma_nocturna/algoritmos.py:162-178`).
2. Para un algoritmo nuevo, crea una clase con `paso(y)` que devuelva estimación, pendiente y proyección, y agrégala a `NOMBRES` y a `crear_algoritmos()` (`simulacion/src/alarma_nocturna/algoritmos.py:23`, `simulacion/src/alarma_nocturna/algoritmos.py:173-179`).
3. Desde la carpeta `simulacion`, comprueba:

```
python -m pytest -q tests/test_algoritmos.py tests/test_sensor.py   # causalidad, fórmulas y difusión
python calibrar_kalman.py   # revisa q de C, solo propone cambiarlo si pasa el tope de falsas alarmas
python run_all.py           # regenera results/resumen.md
```

La prueba de causalidad exige que ningún algoritmo use lecturas futuras (`simulacion/tests/test_algoritmos.py:28`).

## Trampas

- Con un tau real distinto de 7 min, C pierde adelanto. Con 9,8 min queda en -3 min contra 1 del oráculo (`simulacion/results/resumen.md:190-191`).
- El filtro de C no corrige el error de ganancia de 5 % por noche (`simulacion/README.md:177`).
- Con hundimiento profundo el CGM marca 40 aunque la sangre esté más baja (`simulacion/src/alarma_nocturna/sensor.py:87`, `simulacion/docs/decisiones.md:80`).
- Los adelantos son múltiplos de 5 min porque las alarmas ocurren en las lecturas, por eso varios intervalos salen sin ancho (`simulacion/docs/decisiones.md:111`, `simulacion/docs/decisiones.md:115`).
- No hay caídas de más de 2 mg/dL/min, así que el sesgo en caída rápida da n/d. Se informa con 1 mg/dL/min (`simulacion/README.md:175`).
- B y los demás no se comparan en igualdad: B alarma con la proyección y el resto con la estimación (`simulacion/src/alarma_nocturna/algoritmos.py:196`).
- Una lectura NaN no dispara alarma ni suspensión (`simulacion/src/alarma_nocturna/metricas.py:17`, `simulacion/tests/test_control.py:54`).

## Sin verificar

- El rango de tau de 4,8 a 9,8 min viene de Basu et al. 2015, que el repo resume como 6 personas con trazador (`simulacion/parametros.yaml:68-69`, `challenge/fuentes-investigacion-2026-11-24.md:71`). No abrí el artículo. Ver [ficha](../fuentes/estudios/basu-2015/ficha.md).
- La forma y los valores del hundimiento por compresión vienen de Baysal et al. 2014, que el repo marca «sin segunda revisión» (`simulacion/parametros.yaml:75`). Ver [ficha](../fuentes/estudios/baysal-2014/ficha.md).
- Que el tau real cambia con la perfusión y entre personas es una corrección de la profesora, no está en el código. El código solo sortea un tau fijo por noche.
- La cifra de 1,4 para tau/dt es aritmética sobre los valores del código, no una medición.
- No corrí las pruebas ni los comandos en esta etapa, porque numpy no está instalado en el Python del sistema.
