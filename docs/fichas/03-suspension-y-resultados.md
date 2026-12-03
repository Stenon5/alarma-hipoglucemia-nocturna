---
revisado: 5eafe94 2026-12-03
archivos: [simulacion/src/alarma_nocturna/control.py, simulacion/src/alarma_nocturna/simulacion.py, simulacion/src/alarma_nocturna/metricas.py, simulacion/run_all.py, simulacion/parametros.yaml]
---

# Suspensión de la insulina y resultados

Junta el cuerpo simulado (ficha [01](01-modelo-fisiologico.md)), el sensor y los algoritmos (ficha [02](02-sensor-y-algoritmos.md)) con una bomba que suspende la insulina basal, y mide cuántas hipoglucemias se evitan. Es lo que produce las cifras del pitch.

## Entender

**Por qué existe.** La idea del trabajo es que, si la glucosa proyectada baja de 80 mg/dL, la bomba deje de entregar insulina basal antes de que la sangre baje de 70. Esta pieza prueba esa idea en 1000 noches sintéticas, con y sin suspensión.

**Cómo funciona por dentro**, desde `simular()`:

1. Crea los 5 algoritmos, la bomba y el estado inicial del cuerpo (`simulacion/src/alarma_nocturna/simulacion.py:44-47`).
2. Cada 5 min toma una lectura del CGM y actualiza los 5 algoritmos (`simulacion/src/alarma_nocturna/simulacion.py:57-62`).
3. La política `0` no suspende nunca. Las políticas `B` y `C` le piden a la bomba la infusión, con la proyección y la pendiente de ese algoritmo (`simulacion/src/alarma_nocturna/simulacion.py:63-66`).
4. `Bomba.decidir()` suspende si la proyección baja de 80. Reanuda si lleva 30 min suspendida, la proyección vuelve a 80 o más y la pendiente no es negativa, o si lleva 120 min (`simulacion/src/alarma_nocturna/control.py:26-36`).
5. Con esa infusión avanza 5 min el cuerpo y el sensor, minuto a minuto (`simulacion/src/alarma_nocturna/simulacion.py:69-74`).
6. `run_all.py` repite esto para 4 escenarios de ruido, 4 valores de tau y las 3 políticas, y escribe los resultados (`simulacion/run_all.py:60-90`, `simulacion/run_all.py:252`).
7. Las métricas cuentan eventos de hipoglucemia de 15 min o más con la sangre bajo 70, el adelanto de la alarma, las falsas alarmas y los minutos bajo 70 (`simulacion/src/alarma_nocturna/metricas.py:30-74`, `simulacion/src/alarma_nocturna/metricas.py:268-285`). Los intervalos de confianza de 95 % salen de un bootstrap, que repite el cálculo con noches remuestreadas (`simulacion/src/alarma_nocturna/metricas.py:100-138`).

**Suspender no elimina la insulina ya administrada.** Con `u = 0` solo se deja de agregar insulina al depósito S1. Lo que ya está en S1 y S2 sigue pasando a la sangre con constante de 55 min, y sus efectos tienen retraso propio (`simulacion/src/alarma_nocturna/fisiologia.py:171-176`). La bomba decide solo con la proyección y la pendiente, sin mirar cuánta insulina queda a bordo (`simulacion/src/alarma_nocturna/control.py:26-36`). El resultado se ve en las noches con bolo: 100,0 % bajan de 70 sin suspensión y 98,0 % con C, aunque el tiempo bajo 70 baja de 249,9 a 149,8 min (`simulacion/results/resumen.md:267-268`).

**Suspender no restablece la contrarregulación.** El cuerpo simulado no tiene glucagón ni adrenalina (`simulacion/README.md:171`). Lo único que lo recupera es que la insulina se vaya acabando: entonces el efecto x3 cae y la producción de glucosa del hígado vuelve (`simulacion/src/alarma_nocturna/fisiologia.py:167`).

**Qué sí modela y qué no, del lado de los riesgos de suspender:**

- Tiempo máximo de suspensión: sí, 120 min, y mínimo de 30 (`simulacion/parametros.yaml:107-108`, `simulacion/src/alarma_nocturna/control.py:20-21`). Son valores «diseño del trabajo», sin fuente.
- Hiperglucemia por suspender: solo como glucosa a las 07:00 y noches sobre 180 mg/dL (`simulacion/src/alarma_nocturna/metricas.py:283`) y una prueba de cota (`simulacion/src/alarma_nocturna/metricas.py:301-330`). La subida es de 14,6 mg/dL a los 120 min y de 65,4 como máximo después (`simulacion/results/resumen.md:32-38`).
- Cetoacidosis: no. El código no tiene cetonas ni ácidos. Nada de lo que mide la simulación la detectaría (búsqueda en `simulacion/src/alarma_nocturna/`).
- Fallas de comunicación: no. La bomba obedece al instante y sin pérdidas, y el sensor nunca deja de leer salvo al inicio (`simulacion/src/alarma_nocturna/simulacion.py:66-74`, `simulacion/src/alarma_nocturna/algoritmos.py:67-69`).

**La fase 3 no está en el código.** El despertar y la confirmación de la persona no se simulan (`simulacion/README.md:9`, `simulacion/README.md:181`). La alarma solo se cuenta como métrica, nunca cambia la glucosa ni apaga nada (`simulacion/src/alarma_nocturna/metricas.py:284`). Confirmar una respuesta tampoco es resolver la hipoglucemia: despertar a la persona no baja nada por sí solo, falta que trate la baja. El diseño que describe el documento del Challenge no tiene esa parte medida (`challenge/02-documento-final.md:45`).

**Qué dicen los resultados** (escenario nominal, fase 2, `simulacion/results/resumen.md:213-222`):

- Noches con sangre bajo 70: de 28,3 % sin suspensión a 15,4 % con B y 15,1 % con C. B y C no se distinguen en esto.
- Casi todo el efecto está en las noches después de ejercicio: de 49,2 % a 2,4 % con B y 1,6 % con C (`simulacion/results/resumen.md:277`).
- Glucosa a las 07:00: de 100,6 a 115,0 con B y 115,9 con C. Ninguna noche pasa de 180 mg/dL.
- Con C, en 19,8 % de las noches la estimación igual baja de 70 y sonaría la alarma (`simulacion/results/resumen.md:222`). Es el dato de entrada de la fase 3.

**La simulación es sintética y no demuestra eficacia clínica.** Las noches salen de un generador y no de personas (`simulacion/README.md:170`, `simulacion/README.md:180`). El equipo eligió cuántas noches bajan (entre 40 % y 70 % de las no estables) y ajustó el generador para lograrlo (`simulacion/parametros.yaml:59-65`). Entonces la reducción de hipoglucemias depende de esas elecciones.

## Consultar

| Elemento | Qué es | Valor por defecto | Dónde |
| --- | --- | --- | --- |
| `umbral_suspension` | Proyección bajo la cual se suspende | 80 mg/dL | `simulacion/parametros.yaml:106` |
| `suspension_min` | Mínimo suspendida antes de reanudar | 30 min | `simulacion/parametros.yaml:107` |
| `suspension_max` | Máximo suspendida | 120 min | `simulacion/parametros.yaml:108` |
| `umbral_hipo` | Sangre que cuenta como hipoglucemia | 70 mg/dL | `simulacion/parametros.yaml:111` |
| `umbral_hipo_severa` | Hipoglucemia de nivel 2 | 54 mg/dL | `simulacion/parametros.yaml:112` |
| `evento_min_duracion` | Duración mínima de un evento | 15 min | `simulacion/parametros.yaml:114` |
| `ventana_antes`, `ventana_despues` | Ventana para contar el adelanto | 60 y 30 min | `simulacion/parametros.yaml:115-116` |
| `falsa_alarma_horizonte` | Una alarma es falsa si no baja de 70 en este plazo | 30 min | `simulacion/parametros.yaml:117` |
| `umbral_alto` | Glucosa alta a las 07:00 | 180 mg/dL | `simulacion/parametros.yaml:121` |
| `n_remuestreos_bootstrap` | Remuestreos para los intervalos | 1000 | `simulacion/parametros.yaml:10` |

## Hacer

Ejemplo: suspender bajo 75 mg/dL en vez de 80.

1. Cambia `umbral_suspension` en `simulacion/parametros.yaml:106`. La bomba lo lee al crearse (`simulacion/src/alarma_nocturna/control.py:19`).
2. El 80 también está escrito a mano en `simulacion/docs/especificacion.md:111` y en `simulacion/README.md:9`. Corrígelo ahí.
3. Desde la carpeta `simulacion`, comprueba:

```
python -m pytest -q tests/test_control.py   # la bomba respeta mínimo 30 y máximo 120 min
python run_all.py                           # regenera results/resumen.md con el umbral nuevo
```

4. Las tablas del README de la simulación se copiaron a mano de `results/resumen.md`, así que hay que actualizarlas (`simulacion/README.md:88-158`). No edites `results/` a mano, lo regenera `simulacion/run_all.py:252`.

Las pruebas que protegen la bomba están en `simulacion/tests/test_control.py:20`, `simulacion/tests/test_control.py:30` y `simulacion/tests/test_control.py:41`. Una semilla fija da resultados idénticos (`simulacion/tests/test_metricas_y_reproducibilidad.py:13`).

## Trampas

- La alarma y la suspensión usan umbrales distintos: la alarma suena con la estimación bajo 70 y la bomba suspende con la proyección bajo 80 (`simulacion/parametros.yaml:91`, `simulacion/parametros.yaml:106`).
- La hipoglucemia se mide en la sangre simulada, no en la lectura del CGM. Para el CGM hay una métrica aparte, lectura de 60 o menos (`simulacion/src/alarma_nocturna/metricas.py:277`).
- La simulación casi no reproduce la glucosa alta de la mañana. Ninguna noche pasa de 180, mientras en el ensayo de Maahs et al. 2014 fueron 27 % con suspensión y 21 % sin ella (`simulacion/README.md:107`). El repo también anota que otro estudio vio 191 contra 141 mg/dL por la mañana (`challenge/fuentes-investigacion-2026-11-24.md:70`). La simulación subestima este costo.
- Tras reanudar, la bomba reevalúa recién a los 5 min, y también decide en t = 0 (`simulacion/src/alarma_nocturna/control.py:13-15`, `simulacion/docs/decisiones.md:121-122`).
- La pendiente para reanudar es la del algoritmo de la política, no la de la sangre real (`simulacion/docs/decisiones.md:123`).
- Con C hay algo de suspensión sin motivo en noches estables, 1,0 min por noche contra 0,2 de B (`simulacion/results/resumen.md:251`).
- La política `0` es la misma corrida de la fase 1 nominal, y el código lo exige (`simulacion/run_all.py:103-104`).
- Los criterios de las noches se calibraron con las mismas noches que se evalúan (`simulacion/README.md:174`).

## Sin verificar

- La eficacia real. Todo es simulación sintética y no hay datos de personas en este repo (`simulacion/README.md:170`).
- Las cifras de Maahs et al. 2014 y de Sherr et al. 2014 las tomé de las notas del repo, no de los artículos (`simulacion/README.md:106-107`, `challenge/fuentes-investigacion-2026-11-24.md:70`). Ver [ficha de Maahs](../fuentes/estudios/maahs-2014/ficha.md).
- Los límites de 30 y 120 min de suspensión no están contrastados con ningún sistema real. El código los llama «diseño del trabajo» (`simulacion/parametros.yaml:107-108`).
- Que no hay cetoacidosis ni fallas de comunicación lo concluyo de no encontrarlas en `simulacion/src/alarma_nocturna/`. No hay una prueba que lo afirme.
- No corrí las pruebas ni los comandos en esta etapa, porque numpy no está instalado en el Python del sistema.
- La duración de unos 10 s de `run_all.py` sale de `simulacion/README.md:34`.
