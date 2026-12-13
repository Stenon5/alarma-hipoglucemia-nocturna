# Estado

Decidido por Stenon5 el 2026-12-03.

Qué falta, en orden de urgencia. Sin fechas por hilo: la única fecha dura es la de la feria del Challenge.

## Ahora

Todo esto sale de la retroalimentación del documento final (borrador 1), que pide precisiones puntuales y no rehacer el proyecto. Cada fila es una tarea que se puede repartir.

**Al 3 de diciembre:** las correcciones ya están aplicadas en [`challenge/02-documento-final.md`](../challenge/02-documento-final.md) (una página con 5 referencias), en el guion de [`challenge/03-pitch.md`](../challenge/03-pitch.md) y en la diapositiva. Falta que el grupo las revise, decida el reparto del guion, confirme la fecha de la feria, suba el documento y ensaye.

| Hilo | Por qué | Siguiente paso | Issue |
| --- | --- | --- | --- |
| H1. Entrega definitiva del documento | El borrador 1 necesita ajustes antes de la entrega | Aplicar los 5 grupos de correcciones de la sección siguiente a `challenge/02-documento-final.md` y regenerar el Word con `challenge/generador/README.md` | Sin issue |
| H1. Pitch de 3 minutos | El guion tiene el contenido de la versión anterior | Ajustar los 5 bloques al formato de la sección «Pitch», en `challenge/03-pitch.md` | Sin issue |
| H1. Frase del 20 % del pitch | Dice «en 2 de cada 10 noches la glucosa igual bajó» (`challenge/03-pitch.md:61`), pero ese 20 % es de noches en que sonaría la alarma (`simulacion/results/resumen.md:222`). La glucosa real bajo 70 con suspensión queda en 15 % (`simulacion/results/resumen.md:213`) | Reescribir la frase con las 2 cifras separadas | Sin issue |
| H1. Reparto del guion | La sección «Quién dice qué» sigue vacía (`challenge/03-pitch.md:31`) | Asignar a cada integrante uno o más de los 5 bloques | Sin issue |
| H1. Fecha de la feria | Figura «por confirmar» (`challenge/README.md:21`) | Confirmar la fecha con la docente y quitar la marca | Sin issue |
| H6. Cifras sin verificar | Algunas cifras de las tablas de fuentes siguen «Sin verificar» y el documento puede usarlas (`challenge/fuentes-investigacion-2026-11-24.md:3`) | Abrir en su fuente cada cifra que use el documento final y corregir su estado en la tabla | Sin issue |

### Correcciones para la entrega definitiva

**Precisiones fisiológicas**

- Contrarregulación: en la diabetes tipo 1 suele fallar la respuesta del glucagón a la hipoglucemia, no su producción. La adrenalina importa mucho, pero también puede responder menos. No presentarla como la única defensa que queda (`challenge/02-documento-final.md:30`).
- Tau: decir que no es un retraso fijo y que la glucosa de la sangre que se estima depende de las hipótesis del modelo (`challenge/02-documento-final.md:34`).
- Neuroglucopenia: agregar los síntomas por falta de glucosa en el cerebro (confusión, somnolencia, dificultad para concentrarse, deterioro cognitivo). Explican por qué alguien puede despertar confundido, responder a medias y no comer.
- Suspensión de la insulina: distinguirla de la regulación normal del cuerpo. Suspender la basal no elimina la insulina ya administrada ni devuelve la contrarregulación.
- Suspensión predictiva: apoyarse en sistemas existentes y validados, sin atribuirle al dispositivo efectos terapéuticos que nadie demostró.
- Confirmación del despertar: botón y movimiento muestran una respuesta, no que la persona esté bien despierta. Cambiar «asegurar que la persona despierte» (`challenge/02-documento-final.md:40`) por «aumentar la probabilidad de despertar y verificar que ocurra una respuesta».
- Resolución del episodio: responder a la alarma no significa que la hipoglucemia terminó. Proponer que la alarma se reactive si la glucosa no empieza a recuperarse en un plazo definido, por ejemplo 15 min.

**Precisiones tecnológicas y de seguridad**

- Ruido de la derivada: derivar con 2 lecturas amplifica el ruido. Proponer cómo se enfrenta, con filtrado o con la pendiente de una recta de mínimos cuadrados sobre 3 lecturas o más. La simulación ya compara estas opciones en la [ficha 02](fichas/02-sensor-y-algoritmos.md).
- CGM de referencia: nombrar uno y comprobar que su principio de transducción es el descrito, porque algunos sensores usan mediadores redox y no detectan peróxido de hidrógeno.
- Tres cosas distintas: separar la corriente eléctrica medida, la concentración intersticial estimada y la glucosa de la sangre que se infiere. Aclarar si se usan datos procesados o la señal original.
- Cetoacidosis: nombrarla como el riesgo principal de suspender mucho rato la insulina basal. En la diabetes tipo 1 la falta de insulina es total, y sin basal el cuerpo produce cuerpos cetónicos. La simulación no la modela ([ficha 03](fichas/03-suspension-y-resultados.md)).
- Fallas de comunicación: reconocerlas y fijar un tiempo máximo de suspensión, con reanudación automática segura. El código ya tiene un máximo de 120 min, que es una decisión del trabajo sin fuente (`simulacion/parametros.yaml:108`).
- Acelerómetro: indicar su principio de transducción, por ejemplo un MEMS capacitivo, que cambia de capacitancia al moverse.
- Otras limitaciones: lecturas falsamente bajas por compresión del sensor según la postura al dormir, interferencia de medicamentos como el paracetamol, fatiga de alarmas, pérdida de comunicación entre dispositivos y personas sin cuidador cerca.

**Validación**

- Probar el aporte propio: proporción de alarmas que despiertan a la persona, tiempo hasta que responde, detección de movimientos involuntarios y confiabilidad del aviso al cuidador. Comparar con Buckingham 2005, donde despertó solo 29 %.
- Explicar cómo se mediría la glucosa de referencia de noche sin romper el sueño. Por ejemplo, muestras venosas por catéter en un estudio supervisado, o señales simuladas y pruebas seguras.

**Documento de una página**

- Dejarlo en 1 página con al menos 2 referencias. Acortar el texto antes que bajar la letra o los márgenes.
- Escribir con letras los números pequeños dentro del texto («un solo objetivo», «tres mecanismos»).
- Actualizar el encabezado, que aún dice «Documento final (borrador 1)».
- Revisar las referencias y no afirmar originalidad ni eficacia clínica que no esté demostrada.

**Pitch: 5 bloques**

El guion actual ya usa estos tiempos. Falta ajustar el contenido de cada bloque.

| Tiempo | Bloque |
| --- | --- |
| 30 s | Problema, población y cifra respaldada |
| 45 s | Contrarregulación, sueño y glucosa intersticial |
| 1 min | CGM, transducción y sistema de alertas progresivas |
| 30 s | Validación, evidencia y limitaciones, con la cetoacidosis incluida |
| 15 s | Síntesis del aporte y de quiénes se benefician |

En el pitch, explicar primero los mecanismos fisiológicos y después el desarrollo matemático.

## Después

| Hilo | Por qué | Siguiente paso | Issue |
| --- | --- | --- | --- |
| H3. Fase 3, la alarma con confirmación | Es el aporte propio del documento (`challenge/02-documento-final.md:47`), pero solo existe como diseño y no tiene código ni medición (`simulacion/README.md:181`) | **Propuesta:** decidir si se simula después del Challenge. Mientras tanto, el despertar queda como diseño sin código en toda la documentación | Sin issue |
| H2. Fichas que faltan | El tope fue de 3 fichas en esta corrida (`docs/fichas/README.md`) | Escribir fichas de las calibraciones, de las figuras e informes, del generador del Word y de las fuentes del documento final | Sin issue |
| H4. Calibraciones | Sin ellas los resultados no se reproducen (`simulacion/calibrar_noches.py:53`, `simulacion/calibrar_kalman.py:48`) | Anotar en su ficha cuándo repetirlas: cuando cambie el generador de noches, como pasó con q (`simulacion/docs/decisiones.md:93`) | Sin issue |
| H5. Word y diapositiva | El Word sale del markdown y se desactualiza si alguien no lo regenera | Regenerarlo cada vez que cambie el borrador, con el comando de `challenge/generador/README.md:13` | Sin issue |
| H2. Parámetros del modelo | Los valores de Hovorka se confirmaron en una fuente secundaria, no en el artículo (`simulacion/README.md:178`) | **Propuesta:** contrastarlos con el original y actualizar las [fichas de fuentes](fuentes/estudios/hovorka-2004/ficha.md) | Sin issue |

## Estacionado

| Hilo | Qué intentaba | Decidido el | Revisar en |
| --- | --- | --- | --- |
| H7. Medidor de glucosa no invasivo | Medir la glucosa sin pinchar, el diseño original. El análisis de viabilidad concluyó que no funcionaba y su trabajo vive en el [repositorio anterior](https://github.com/Stenon5/simulacion-retraso-glucosa) (`README.md:18`) | 2026-12-03 | La próxima vez que se documente este repo |
