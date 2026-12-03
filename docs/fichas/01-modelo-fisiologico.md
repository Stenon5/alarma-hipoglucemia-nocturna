---
revisado: 5eafe94 2026-12-03
archivos: [simulacion/src/alarma_nocturna/fisiologia.py, simulacion/src/alarma_nocturna/parametros.py, simulacion/parametros.yaml]
---

# Modelo fisiológico y generador de noches

Simula la glucosa en sangre de una persona con diabetes tipo 1 durante una noche de 8 horas, con insulina de una bomba, y fabrica las 1000 noches sintéticas con que se prueba todo lo demás. Es la base: el sensor (ficha [02](02-sensor-y-algoritmos.md)) y la bomba (ficha [03](03-suspension-y-resultados.md)) trabajan sobre lo que sale de aquí.

## Entender

**Por qué existe.** El trabajo no tiene pacientes, así que necesita un cuerpo simulado. Una primera versión con el modelo mínimo de Bergman hacía crecer la glucosa sin límite cuando bajaba la insulina, y se cambió por el modelo de Hovorka 2004 en la forma de Wilinska 2010 (`simulacion/docs/decisiones.md:12`). Las ecuaciones están en el docstring (`simulacion/src/alarma_nocturna/fisiologia.py:1-15`).

**Qué es el modelo, en palabras.** La glucosa vive en dos compartimentos: Q1 (plasma, la que mide la sangre) y Q2 (tejidos). La insulina inyectada pasa por dos depósitos bajo la piel, S1 y S2, y de ahí a la sangre como I (`simulacion/src/alarma_nocturna/fisiologia.py:35`). La insulina en sangre activa tres efectos con retraso propio: x1 aumenta el paso de glucosa a los tejidos, x2 aumenta su eliminación desde ellos y x3 frena la producción de glucosa del hígado (`simulacion/src/alarma_nocturna/fisiologia.py:174-176`). Esa es la fisiología del curso: la insulina baja la glucosa por captación y por freno hepático.

**Cómo funciona por dentro**, desde `generar_noches()`:

1. `parametros.cargar()` lee `simulacion/parametros.yaml` en un diccionario, y `semilla()` deriva un generador aleatorio independiente por flujo desde la semilla maestra (`simulacion/src/alarma_nocturna/parametros.py:13-22`).
2. `generar_noches()` reparte los 4 tipos de noche en proporciones exactas y los baraja (`simulacion/src/alarma_nocturna/fisiologia.py:89-101`). Luego sortea todas las variables de todas las noches y después las enmascara por tipo, así cambiar un rango no mueve los números del resto (`simulacion/src/alarma_nocturna/fisiologia.py:102-111`).
3. `basal_correcta()` calcula, por persona, la infusión constante de insulina que deja la glucosa en equilibrio en su valor Gb. Resuelve una ecuación con `brentq` (`simulacion/src/alarma_nocturna/fisiologia.py:63-82`).
4. `estado_inicial()` parte con insulina en equilibrio y glucosa G0, que no coincide con Gb (`simulacion/src/alarma_nocturna/fisiologia.py:134-148`).
5. `integrar_minutos()` avanza minuto a minuto. Si toca el bolo, lo suma al depósito S1 (`simulacion/src/alarma_nocturna/fisiologia.py:206-207`). Calcula el multiplicador del ejercicio (`simulacion/src/alarma_nocturna/fisiologia.py:208-209`) y da un paso de Runge-Kutta de orden 4 (RK4, método numérico para integrar ecuaciones) con `paso_rk4()` (`simulacion/src/alarma_nocturna/fisiologia.py:180-190`).
6. La glucosa se entrega en mg/dL, multiplicando por 18 (`simulacion/src/alarma_nocturna/fisiologia.py:151-153`).

**Los 4 tipos de noche** (`simulacion/src/alarma_nocturna/fisiologia.py:28-33`):

- Estable: basal correcta. No debería bajar.
- Basal excesiva: la bomba entrega entre 1,1 y 1,4 veces la basal correcta toda la noche (`simulacion/src/alarma_nocturna/fisiologia.py:113`).
- Bolo: se suma una dosis de 180 a 420 minutos de basal en algún minuto de las primeras 3 horas (`simulacion/src/alarma_nocturna/fisiologia.py:122-123`).
- Después de ejercicio: la sensibilidad a la insulina sube de forma gradual con `factor_ejercicio()`, m(t) = 1 + (Mmax - 1)(1 - exp(-t/tau_e)) (`simulacion/src/alarma_nocturna/fisiologia.py:129-131`).

**Hipótesis que usa el código.** El modelo es una aproximación y estas son sus suposiciones, no hechos medidos:

- Un solo cuerpo de referencia de 70 kg. Lo que cambia entre personas es un factor de sensibilidad lognormal que multiplica SIT, SID y SIE a la vez, y la glucosa de equilibrio Gb (`simulacion/parametros.yaml:18`, `simulacion/parametros.yaml:36-38`).
- Sin contrarregulación. La producción hepática solo puede bajar con la insulina, con piso en 0, y no hay término de glucagón ni de adrenalina (`simulacion/src/alarma_nocturna/fisiologia.py:167`, `simulacion/README.md:171`). El cuerpo simulado no se defiende de la hipoglucemia, así que toda recuperación sale de quitar insulina.
- Sin comidas ni cena absorbiéndose. La noche parte con G0 entre 110 y 170 mg/dL y no hay ingreso de carbohidratos en las derivadas (`simulacion/parametros.yaml:40-41`, `simulacion/src/alarma_nocturna/fisiologia.py:156-177`).
- Los parámetros no cambian en la noche, salvo el multiplicador del ejercicio (`simulacion/src/alarma_nocturna/fisiologia.py:208-210`).
- La insulina ya inyectada no se puede retirar. Un bolo entra a S1 y sigue pasando a la sangre aunque la bomba se detenga (`simulacion/src/alarma_nocturna/fisiologia.py:171-173`, `simulacion/src/alarma_nocturna/fisiologia.py:206-207`). Esto es la insulina a bordo, y es central para la ficha 03.

**Qué depende de qué.** Depende solo de `simulacion/parametros.yaml` y de `simulacion/src/alarma_nocturna/parametros.py`. De él dependen el sensor, los algoritmos y la bomba.

## Consultar

| Elemento | Qué es | Valor por defecto | Dónde |
| --- | --- | --- | --- |
| `n_noches` | Noches simuladas | 1000 | `simulacion/parametros.yaml:8` |
| `duracion_min` | Largo de la noche, de 23:00 a 07:00 | 480 min | `simulacion/parametros.yaml:11` |
| `semilla_maestra` | Hace repetibles las noches | 20261128 | `simulacion/parametros.yaml:5` |
| `peso` | Peso del cuerpo simulado | 70 kg | `simulacion/parametros.yaml:18` |
| `tmaxI` | Tiempo de absorción de la insulina bajo la piel | 55 min | `simulacion/parametros.yaml:31` |
| `Gb_min`, `Gb_max` | Rango de la glucosa de equilibrio | 6,0 a 7,5 mmol/L | `simulacion/parametros.yaml:36-37` |
| `G0_min`, `G0_max` | Rango de la glucosa inicial | 110 a 170 mg/dL | `simulacion/parametros.yaml:40-41` |
| `SI_sd_log` | Variación de sensibilidad entre personas | 0,2 en escala log | `simulacion/parametros.yaml:38` |
| `proporcion_basal_excesiva`, `proporcion_bolo`, `proporcion_ejercicio` | Reparto de tipos | 20 %, 15 %, 25 % | `simulacion/parametros.yaml:45-47` |
| `Mmax_min`, `Mmax_max` | Rango del multiplicador de ejercicio | 1,0 a 3,0 | `simulacion/parametros.yaml:48-49` |
| `tau_e_min`, `tau_e_max` | Constante de tiempo del ejercicio | 60 a 180 min | `simulacion/parametros.yaml:50-51` |
| `piso_G` | Glucosa mínima que permite el cálculo | 20 mg/dL | `simulacion/parametros.yaml:39` |

## Hacer

Para cambiar un rango o una proporción sin romper nada:

1. Edita el valor en `simulacion/parametros.yaml`. Es la única fuente de números (`simulacion/src/alarma_nocturna/parametros.py:1`).
2. Desde la carpeta `simulacion`, corre las pruebas del modelo:

```
python -m pytest -q tests/test_fisiologia.py   # comprueba equilibrio, integración y tipos de noche
```

3. Si cambiaste el generador, repite la calibración, porque los criterios de las noches se ajustaron con él (`simulacion/docs/decisiones.md:42-50`):

```
python calibrar_noches.py   # grilla de Mmax, escribe results/calibracion_noches.md
python run_all.py           # vuelve a generar todos los resultados
```

Las pruebas que protegen el modelo: equilibrio en Gb (`simulacion/tests/test_fisiologia.py:28`), integración contra `solve_ivp` (`simulacion/tests/test_fisiologia.py:72`) y proporciones de tipos (`simulacion/tests/test_fisiologia.py:95`).

## Trampas

- `proporcion_estable` no se lee. Las noches estables son lo que sobra tras restar los otros 3 tipos, así que cambiarla no hace nada (`simulacion/parametros.yaml:44`, `simulacion/src/alarma_nocturna/fisiologia.py:92`).
- Hay 3 cosas llamadas tau y no son lo mismo. `tmaxI` es el tiempo de absorción de la insulina (`simulacion/parametros.yaml:31`), `tau_e` es el tiempo del efecto del ejercicio (`simulacion/parametros.yaml:50`) y el tau del sensor se explica en la ficha 02.
- Las noches estables parten con G0 distinta de Gb y se acercan a Gb durante la noche. No parten en equilibrio de glucosa (`simulacion/docs/decisiones.md:24`).
- La glucosa nunca baja de 20 mg/dL por un piso numérico, aunque el modelo pida menos (`simulacion/src/alarma_nocturna/fisiologia.py:187-189`).
- Casi toda la hipoglucemia rápida y profunda viene de los bolos. Las de ejercicio son lentas y leves, con pendiente máxima mediana de 0,30 mg/dL/min (`simulacion/README.md:173`).
- Los rangos de Mmax, tau_e, f y del bolo se ajustaron con las mismas noches con que se evalúa, por lo que las cifras de bucle abierto no son una validación independiente (`simulacion/README.md:174`).
- El bolo se aplica en un minuto entero, el piso del sorteo (`simulacion/src/alarma_nocturna/fisiologia.py:109`).

## Sin verificar

- Los parámetros de Hovorka no se compararon con el artículo original. Se confirmaron en la tabla de un preprint de arXiv que usa esos valores (`simulacion/parametros.yaml:15-17`). Ver [Hovorka 2004](../fuentes/estudios/hovorka-2004/ficha.md) y [el preprint](../fuentes/estudios/arxiv-2609-31259/ficha.md).
- El umbral de 4,5 mmol/L de F01c, el aclaramiento renal de 0,003 y el peso de 70 kg quedan sin verificar según el propio repo (`simulacion/parametros.yaml:32-34`).
- La forma de m(t) y los rangos de Mmax y tau_e son supuestos. Solo el fenómeno viene de McMahon et al. 2007 (`simulacion/parametros.yaml:48-51`, [ficha](../fuentes/estudios/mcmahon-2007/ficha.md)).
- No corrí las pruebas ni los comandos en esta etapa, porque numpy no está instalado en el Python del sistema. Los comandos salen de `simulacion/README.md:33-38`.
- Las cifras de basal por persona (0,20 a 0,72 U/h) vienen de `simulacion/docs/decisiones.md:22` y no las recalculé.
