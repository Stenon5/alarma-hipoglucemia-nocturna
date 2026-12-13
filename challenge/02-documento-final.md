# Documento de una página

**Cuándo:** se sube al aula virtual antes del inicio de la Feria del Challenge. **Peso:** 5 %. Fechas y requisitos en el [README de esta carpeta](README.md).

## Qué pide la pauta

Una página con:

1. El problema.
2. La base fisiológica.
3. La solución propuesta.
4. Al menos dos referencias.

Antes de escribirlo, completar las seis casillas de la cadena de trazabilidad. Están en [`03-pitch.md`](03-pitch.md).

## Versión final (3 de diciembre de 2026)

Responde a la retroalimentación del borrador 1: precisiones fisiológicas, de seguridad y de validación, una sola página con las referencias, números pequeños con letras y sin afirmar originalidad ni eficacia clínica. Las cifras y sus fuentes están en [`fuentes-investigacion-2026-11-24.md`](fuentes-investigacion-2026-11-24.md). Este texto es la fuente del Word. El borrador 1 quedó en el historial de git.

**Encabezado.** Challenge de Ingeniería Biomédica · Documento final. Fisiología y Anatomía Humana · Ingeniería Civil Biomédica · UTEM · Sección 572 · Grupo 1 · Docente: María de Jesús Triolo. Integrantes: Eddie Andrés Ríos Elgueta, Lucas Valdebenito Maldonado y Nicolás Frieri · 3 de diciembre de 2026.

### 1. El problema

Abordamos la hipoglucemia nocturna en personas con diabetes tipo 1, que dependen de la insulina. La persona dormida no la percibe: ante una hipoglucemia inducida durante el sueño despertó una de dieciséis personas con diabetes tipo 1, frente a diez de dieciséis sanas (Schultes et al., 2007).

### 2. Base fisiológica

**Origen 1: la contrarregulación falla (núcleo 2, homeostasis).** En una persona sana, la primera defensa ante la baja es secretar menos insulina (80 a 85 mg/dL), y después suben el glucagón y la adrenalina (Cryer, 2008). En la diabetes tipo 1 la insulina inyectada no se puede retirar. La respuesta del glucagón a la hipoglucemia suele fallar aunque la hormona se siga produciendo, y la adrenalina gana importancia, pero también puede atenuarse.

**Origen 2: el aviso no llega (núcleo 6, sistema nervioso autónomo).** Los síntomas autonómicos vienen de la descarga simpática: taquicardia (β1), temblor (β2) y sudor (fibras simpáticas colinérgicas). Esta descarga se debilita tras hipoglucemias recientes y más aún durante el sueño (Cryer, 2008). Además, la falta de glucosa en el sistema nervioso central causa síntomas neuroglucopénicos, como confusión y somnolencia: la persona puede no despertar, o despertar confundida, responder a medias y no comer.

**Limitación: la medición llega tarde (núcleo 3, transporte).** El monitor continuo de glucosa (CGM) mide el líquido intersticial, adonde la glucosa llega desde el capilar por difusión. Lo aproximamos con un modelo de primer orden, dG/dt = (Gs − G)/τ, con G la glucosa intersticial, Gs la sanguínea y τ una constante de tiempo de 4,8 a 9,8 min en diabetes tipo 1 (Basu et al., 2015). τ no es un retraso fijo: varía con la perfusión, entre personas y en el tiempo, y la estimación depende de estas hipótesis. Si la glucosa cae rápido, el sensor marca más que la sangre y la alarma suena tarde.

### 3. Solución: un complemento para el CGM y la bomba

- **Variable y transducción.** Glucosa intersticial cada 5 min. En el CGM de referencia, Dexcom G7, la glucosa oxidasa produce peróxido de hidrógeno, que se oxida en el electrodo y da una corriente proporcional. Distinguimos esa corriente, la glucosa intersticial que el CGM calcula (la que usamos) y la sanguínea que inferimos.
- **Estimación.** Para no amplificar el ruido, la pendiente m sale de una recta de mínimos cuadrados sobre al menos tres lecturas, no de dos: Gs ≈ G + τ·m, proyectada a 30 min.
- **Acción 1: frenar la insulina.** Si la proyección baja de 80 mg/dL, la bomba suspende la insulina basal, como los sistemas validados de suspensión predictiva, que bajaron las noches con 60 mg/dL o menos de 33 % a 21 % (Maahs et al., 2014). No retira la insulina ya inyectada ni restablece la contrarregulación, y prolongada arriesga cetoacidosis, porque sin insulina aumentan la lipólisis y los cuerpos cetónicos: dura como máximo dos horas y se reanuda sola, también si se pierde la comunicación.
- **Acción 2: alarma progresiva.** Si la glucosa sigue cayendo, la alarma vibra, suena y luego avisa a un cuidador, para aumentar la probabilidad de despertar. Se apaga solo si la persona mantiene un botón apretado mientras un acelerómetro MEMS capacitivo (su masa móvil cambia una capacitancia) detecta movimiento. Eso verifica una respuesta conductual, no lucidez ni que el riesgo pasó: si la glucosa no sube en 15 min, la alarma vuelve.

### 4. Validación y límites

- **Validación.** Proporción de alarmas que despiertan y tiempo de respuesta, frente al 29 % de alarmas simples en niños y adolescentes (Buckingham et al., 2005), rechazo de movimientos involuntarios y aviso al cuidador, primero con señales simuladas y luego en un estudio supervisado con glucosa de referencia por catéter venoso.
- **Límites.** Lecturas falsamente bajas al dormir sobre el sensor, interferencia del paracetamol, fatiga de alarmas, fallas de comunicación, personas sin cuidador y suspensión solo con bomba. Sin eficacia clínica demostrada.

### Referencias

Basu, A., Dube, S., Veettil, S., Slama, M., Kudva, Y. C., Peyser, T., Carter, R. E., Cobelli, C., & Basu, R. (2015). Time lag of glucose from intravascular to interstitial compartment in type 1 diabetes. *Journal of Diabetes Science and Technology, 9*(1), 63–68. https://doi.org/10.1177/1932296814554797

Buckingham, B., Block, J., Burdick, J., Kalajian, A., Kollman, C., Choy, M., Wilson, D. M., Chase, P., & Diabetes Research in Children Network. (2005). Response to nocturnal alarms using a real-time glucose sensor. *Diabetes Technology & Therapeutics, 7*(3), 440–447. https://doi.org/10.1089/dia.2005.7.440

Cryer, P. E. (2008). The barrier of hypoglycemia in diabetes. *Diabetes, 57*(12), 3169–3176. https://doi.org/10.2337/db08-1084

Maahs, D. M., Calhoun, P., Buckingham, B. A., Chase, H. P., Hramiak, I., Lum, J., Cameron, F., Bequette, B. W., Aye, T., Paul, T., Slover, R., Wadwa, R. P., Wilson, D. M., Kollman, C., Beck, R. W., & In Home Closed Loop Study Group. (2014). A randomized trial of a home system to reduce nocturnal hypoglycemia in type 1 diabetes. *Diabetes Care, 37*(7), 1885–1891. https://doi.org/10.2337/dc13-2159

Schultes, B., Jauch-Chara, K., Gais, S., Hallschmid, M., Reiprich, E., Kern, W., Oltmanns, K. M., Peters, A., Fehm, H. L., & Born, J. (2007). Defective awakening response to nocturnal hypoglycemia in patients with type 1 diabetes mellitus. *PLoS Medicine, 4*(2), Article e69. https://doi.org/10.1371/journal.pmed.0040069
