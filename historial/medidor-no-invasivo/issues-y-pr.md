# Issues y PR del repositorio anterior

Copia hecha antes de eliminar `Stenon5/simulacion-retraso-glucosa`. Los que figuran abiertos quedaron sin hacer: el diseño se abandonó.

## Issue 1: [impl] Implementar el generador de datos sintéticos

Estado: cerrado

Se acepta cuando: `model.simulate_blood_glucose`, `model.diffuse` y `model.add_noise` existen, una semilla fija reproduce un registro exactamente, y `test_the_same_seed_reproduces_the_same_record` deja de estar omitido.

Fase: Fase 0, antes de cualquier resultado

Esta tarea viene de `docs/backlog-de-issues.md`. Nada está implementado todavía: el repositorio es un andamiaje.

Comentario:

Resuelto en el commit 2b0c02d: primera replicación en simulación. Las pruebas correspondientes ya no se omiten y pasan. `python run_all.py --seed 1` regenera los resultados de forma idéntica.

## Issue 2: [impl] Implementar el estimador de la varianza del ruido

Estado: cerrado

Se acepta cuando: la estimación obtenida con la segunda diferencia coincide con el ruido inyectado en datos sintéticos, y el test correspondiente deja de estar omitido.

Fase: Fase 0, antes de cualquier resultado

Esta tarea viene de `docs/backlog-de-issues.md`. Nada está implementado todavía: el repositorio es un andamiaje.

Comentario:

Resuelto en el commit 2b0c02d: primera replicación en simulación. Las pruebas correspondientes ya no se omiten y pasan. `python run_all.py --seed 1` regenera los resultados de forma idéntica.

## Issue 3: [impl] Implementar el estimador del retraso con la corrección del error en las variables

Estado: cerrado

Se acepta cuando: sin ruido, el estimador devuelve ambas constantes de tiempo reales, una constante de tiempo negativa se informa como falla en vez de recortarse, se devuelve el número de condición, y los tres tests correspondientes dejan de estar omitidos.

Fase: Fase 0, antes de cualquier resultado

Esta tarea viene de `docs/backlog-de-issues.md`. Nada está implementado todavía: el repositorio es un andamiaje.

Comentario:

Resuelto en el commit 2b0c02d: primera replicación en simulación. Las pruebas correspondientes ya no se omiten y pasan. `python run_all.py --seed 1` regenera los resultados de forma idéntica.

## Issue 4: [impl] Implementar la reconstrucción causal

Estado: cerrado

Se acepta cuando: truncar el registro no cambia los valores reconstruidos anteriores, que es lo que demuestra que el filtro nunca usó muestras futuras, y el test correspondiente deja de estar omitido.

Fase: Fase 0, antes de cualquier resultado

Esta tarea viene de `docs/backlog-de-issues.md`. Nada está implementado todavía: el repositorio es un andamiaje.

Comentario:

Resuelto en el commit 2b0c02d: primera replicación en simulación. Las pruebas correspondientes ya no se omiten y pasan. `python run_all.py --seed 1` regenera los resultados de forma idéntica.

## Issue 5: [impl] Escribir el archivo de configuración de escenarios

Estado: cerrado

Se acepta cuando: la grilla de la sección 7 de `docs/especificacion.md` existe como archivo de configuración en el repositorio, de modo que la grilla se pueda leer sin leer el código fuente.

Fase: Fase 0, antes de cualquier resultado

Esta tarea viene de `docs/backlog-de-issues.md`. Nada está implementado todavía: el repositorio es un andamiaje.

Comentario:

Resuelto en el commit 2b0c02d: primera replicación en simulación. Las pruebas correspondientes ya no se omiten y pasan. `python run_all.py --seed 1` regenera los resultados de forma idéntica.

## Issue 6: [impl] Hacer que run_all.py produzca resultados, figuras y el informe de umbrales

Estado: cerrado

Se acepta cuando: un CSV por escenario y una tabla resumen quedan en `results/`, la figura queda en `figures/`, y un registro legible por máquina indica qué criterios de `umbrales.yaml` se cumplieron.

Fase: Fase 0, antes de cualquier resultado

Esta tarea viene de `docs/backlog-de-issues.md`. Nada está implementado todavía: el repositorio es un andamiaje.

Comentario:

Resuelto en el commit 2b0c02d: primera replicación en simulación. Las pruebas correspondientes ya no se omiten y pasan. `python run_all.py --seed 1` regenera los resultados de forma idéntica.

## Issue 7: [resultado] Rellenar la tabla de resultados del README con la corrida

Estado: cerrado

Se acepta cuando: cada marca `(rellenar desde la ejecución)` del README se reemplaza por una cifra trazable a una semilla y un escenario, con la desviación estándar junto a cada sesgo.

Fase: Fase 1, la corrida base y su informe honesto

Esta tarea viene de `docs/backlog-de-issues.md`. Nada está implementado todavía: el repositorio es un andamiaje.

Comentario:

Resuelto en el commit 2b0c02d. La tabla del README sale de results/resumen.md, con la desviación estándar junto a cada media.

## Issue 8: [doc] Agregar la figura al inicio del README

Estado: cerrado

Se acepta cuando: `figures/delay-recovery.png` existe, la genera `src/glucose_delay/figures.py`, y su leyenda nombra el escenario, la semilla y el nivel de ruido.

Fase: Fase 1, la corrida base y su informe honesto

Esta tarea viene de `docs/backlog-de-issues.md`. Nada está implementado todavía: el repositorio es un andamiaje.

Comentario:

Resuelto en el commit 2b0c02d. La figura figures/delay-recovery.png está arriba en el README, con escenario, semilla y nivel de ruido en la leyenda.

## Issue 9: [doc] Conciliar la bitácora de agentes con las cifras reproducidas

Estado: abierto

Se acepta cuando: la entrada pendiente de `BITACORA_DE_AGENTES.md` se cierra con las cifras que el código realmente reproduce. Si no coinciden con la corrida exploratoria original, gana la reproducción y la discrepancia recibe su propia entrada.

Fase: Fase 1, la corrida base y su informe honesto

Esta tarea viene de `docs/backlog-de-issues.md`. Nada está implementado todavía: el repositorio es un andamiaje.

Comentario:

Avance: la replicación no reproduce las cifras exploratorias (ver results/comparacion-con-corrida-exploratoria.md). Falta cerrar la entrada pendiente de la bitácora con esa discrepancia.

## Issue 10: [doc] Escribir el informe de factibilidad

Estado: abierto

Se acepta cuando: cada sección de `informe/factibilidad.md` se rellena a partir de archivos de `results/`, incluida la sección de resultados negativos, y los umbrales se citan tal como quedaron registrados antes de mostrar los resultados.

Fase: Fase 1, la corrida base y su informe honesto

Esta tarea viene de `docs/backlog-de-issues.md`. Nada está implementado todavía: el repositorio es un andamiaje.

## Issue 11: [barrido] 1. Retraso variable

Estado: abierto

Se acepta cuando: se indica la velocidad de cambio a la que el estimador deja de cumplir los criterios, y se muestra si una variante con ventana deslizante ayuda o no.

Fase: Fase 2, dónde se rompe

Esta tarea viene de `docs/backlog-de-issues.md`. Nada está implementado todavía: el repositorio es un andamiaje.

## Issue 12: [barrido] 2. Ruido correlacionado entre profundidades

Estado: abierto

Se acepta cuando: el sesgo se informa en función de la correlación, y se dice con claridad si la corrección del error en las variables empeora las cosas cuando falla su supuesto de independencia.

Fase: Fase 2, dónde se rompe

Esta tarea viene de `docs/backlog-de-issues.md`. Nada está implementado todavía: el repositorio es un andamiaje.

## Issue 13: [barrido] 3. Deriva del sensor

Estado: abierto

Se acepta cuando: se indica si la estimación de ruido se mantiene correcta mientras la estimación del retraso se equivoca, porque eso sería una falla silenciosa.

Fase: Fase 2, dónde se rompe

Esta tarea viene de `docs/backlog-de-issues.md`. Nada está implementado todavía: el repositorio es un andamiaje.

## Issue 14: [barrido] 4. Cinéticas que no son de primer orden

Estado: abierto

Se acepta cuando: se corren al menos dos generadores equivocados, y se indica si alguna cantidad que el estimador ya calcula advierte que el modelo está equivocado.

Fase: Fase 2, dónde se rompe

Esta tarea viene de `docs/backlog-de-issues.md`. Nada está implementado todavía: el repositorio es un andamiaje.

## Issue 15: [barrido] 5. Intervalo de muestreo y largo del registro

Estado: abierto

Se acepta cuando: se informa el registro más corto que todavía identifica ambas constantes de tiempo.

Fase: Fase 2, dónde se rompe

Esta tarea viene de `docs/backlog-de-issues.md`. Nada está implementado todavía: el repositorio es un andamiaje.

## Issue 16: [barrido] 6. Separación entre las dos profundidades

Estado: abierto

Se acepta cuando: se informa la separación bajo la cual el problema no es identificable, expresada como un requisito sobre dónde se ubican las profundidades.

Fase: Fase 2, dónde se rompe

Esta tarea viene de `docs/backlog-de-issues.md`. Nada está implementado todavía: el repositorio es un andamiaje.

## Issue 17: [doc] Escribir la sección de dominio de validez

Estado: abierto

Se acepta cuando: el informe dice dónde funciona el método y dónde no, en una sección corta que permita actuar a quien la lea.

Fase: Fase 2, dónde se rompe

Esta tarea viene de `docs/backlog-de-issues.md`. Nada está implementado todavía: el repositorio es un andamiaje.

## Issue 18: [doc] Revisar qué modelos matemáticos sirven para combinar mediciones de distintos aparatos

Estado: abierto

Se acepta cuando: hay una tabla corta de familias de modelos candidatas para combinar mediciones de distintos aparatos, con los supuestos de cada una, las fuentes que las describen y dónde se espera que fallen. No dice cuál es la mejor antes de probarlas.

Fase: Fase 2, dónde se rompe

Esta tarea viene de `docs/backlog-de-issues.md`. Nada está implementado todavía: el repositorio es un andamiaje.

## PR 19: Guía del proyecto y una entrada más simple para estudiantes

Estado: integrado

#### Qué cambia
- Agrega docs/resumen-para-la-profesora.pdf y .docx: un documento de trabajo para la profesora con las propuestas que estamos evaluando, lo que hemos desarrollado, las opciones si hay que cambiar de rumbo y preguntas para su retroalimentación.
- Agrega docs/guia-del-proyecto.pdf y .docx: la guía completa del equipo, con el análisis dry lab (límites por tecnología, fusión de biomarcadores, rango de efectividad, comparación con el mercado y un veredicto frente a GlucoWatch con reglas fijadas antes de ver los datos), los cálculos paso a paso y cómo sumarse.
- El README gana la sección Por dónde empezar y agrupa la estructura del repositorio por uso.
- Se borra docs/backlog-de-issues.md, porque los issues de GitHub ya son la lista de tareas.
- Limpieza menor: dos .gitkeep, una constante sin uso y la plantilla de implementación al día.
#### Qué no cambia
- Ninguna cifra, umbral ni resultado de la simulación. python run_all.py --seed 1 reproduce los mismos resultados y las 16 pruebas pasan.
#### Cómo revisarlo
- Abre docs/resumen-para-la-profesora.pdf para la lectura corta y docs/guia-del-proyecto.pdf para el detalle.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

## PR 20: Informe: extensiones que el modelo actual no puede integrar

Estado: cerrado

Agrega la sección 13 a `informe/factibilidad.md`.

Reúne lo que más podría mejorar el estudio pero que hoy no cabe en la simulación por una limitación técnica concreta, ordenado por la mejora que promete:

1. Modelo óptico directo de la piel
2. Filtro de latido
3. Datos reales con selección de profundidad (candidato: mμSORS, a pedido)
4. Modelo fisiológico dentro del filtro
5. Segunda vía de alarma por EEG

Incluye una tabla de ideas evaluadas y no incluidas (quiralidad, aquafotómica, peine de frecuencias) y las fuentes de cada cifra.

No toca código ni resultados. No modifica las secciones existentes.

---
_Generated by [Claude Code](https://claude.ai/code/session_01RoeaLEzAzfUjsMMh3e4WUm)_

Comentario:

Su contenido quedó integrado en main con el commit b8926b0, en 2-simulacion/informe/factibilidad.md (sección 13), con dos ajustes: el estudio de EEG en el oído se describe completo y se quita la referencia al backlog. Se cierra para dejar solo la rama principal.
