# Documento de una página

**Cuándo:** se sube al aula virtual antes del inicio de la Feria del Challenge. **Peso:** 5 %. Fechas y requisitos en el [README de esta carpeta](README.md).

## Qué pide la pauta

Una página con:

1. El problema.
2. La base fisiológica.
3. La solución propuesta.
4. Al menos dos referencias.

Antes de escribirlo, completar las seis casillas de la cadena de trazabilidad. Están en [`03-pitch.md`](03-pitch.md).

## Borrador 1 (26 de noviembre de 2026)

Responde a los comentarios de la profesora a la entrega del problema (tabla en [`01-problema.md`](https://github.com/Stenon5/simulacion-retraso-glucosa/blob/main/4-challenge/01-problema.md)). Las cifras y sus fuentes están en [`fuentes-investigacion-2026-11-24.md`](fuentes-investigacion-2026-11-24.md). Este texto es la fuente del Word. Todo el cuerpo ocupa la primera página y en la segunda van solo las referencias.

**Encabezado.** Challenge de Ingeniería Biomédica · Documento final (borrador 1). Fisiología y Anatomía Humana · Ingeniería Civil Biomédica · UTEM · Sección 572 · Grupo 1 · Docente: María de Jesús Triolo. Integrantes: Eddie Andrés Ríos Elgueta, Lucas Valdebenito Maldonado y Nicolás Frieri · 26 de noviembre de 2026.

### 1. El problema

Abordamos la hipoglucemia nocturna en personas con diabetes tipo 1, que dependen de la insulina y que en 2025 eran 9,5 millones en el mundo (Ogle et al., 2025). Es frecuente: en un ensayo, 1 de cada 3 noches sin intervención tuvo al menos 1 lectura de 60 mg/dL o menos (Maahs et al., 2014). Lo grave es que la persona dormida no la percibe: cuando se indujo una hipoglucemia durante el sueño, despertó solo 1 de 16 personas con diabetes tipo 1, frente a 10 de 16 sanas (Schultes et al., 2007). Y si nadie la detecta, puede alterar el ritmo del corazón, como ocurrió en 8 de 13 episodios nocturnos, una posible explicación de la muerte súbita nocturna (Gill et al., 2009).

### 2. Base fisiológica

Lo explican 3 mecanismos de la asignatura: 2 originan el problema y 1 es la limitación que toda solución debe superar.

**Origen 1: el control falla (núcleo 2, homeostasis).** En una persona sana, la glucosa se regula por retroalimentación negativa. Cuando empieza a bajar, la primera defensa es secretar menos insulina (80 a 85 mg/dL). Si sigue bajando aumentan el glucagón y la adrenalina (65 a 70 mg/dL), y los síntomas aparecen recién a 50 a 55 mg/dL (Cryer, 2008). En la diabetes tipo 1 esta secuencia se rompe: la insulina inyectada no se puede retirar, porque ya está bajo la piel y se sigue absorbiendo. Además se pierde el glucagón y solo queda la adrenalina, que también responde menos.

**Origen 2: el aviso no llega (núcleo 6, sistema nervioso autónomo).** Queda entonces la conducta: sentir los síntomas, despertar y comer. Esos síntomas vienen de la descarga del sistema simpático. La adrenalina y la noradrenalina aceleran el corazón (receptores β1), la adrenalina produce temblor (receptores β2 del músculo) y fibras simpáticas que liberan acetilcolina activan el sudor. Esta descarga se debilita después de hipoglucemias recientes, y durante el sueño todavía más (Cryer, 2008). Por eso la persona dormida no recibe el aviso.

**Limitación: la medición llega con retraso (núcleo 3, membrana y transporte).** Como el cuerpo no avisa, la persona depende de un monitor continuo de glucosa (CGM). Pero este no mide la sangre, sino el líquido intersticial, al que la glucosa llega desde el capilar por difusión. Un modelo de primer orden describe ese retraso: dG/dt = (Gs − G)/τ. G es la glucosa intersticial, Gs la de la sangre y τ la constante de tiempo, que indica cuánto se atrasa G. A su vez, τ = V/(P·A): más volumen intersticial (V), o menos permeabilidad del capilar (P) o área de intercambio (A), alargan el retraso. En diabetes tipo 1 se midió entre 4,8 y 9,8 min (Basu et al., 2015). No depende solo de la difusión: también influyen el consumo de glucosa de las células y el filtrado del sensor. Si la glucosa cae rápido, el sensor muestra un valor más alto que el real: con τ de 7 min y una caída de 2 mg/dL por minuto marca unos 14 mg/dL de más, y la alarma suena tarde.

Faltan entonces 3 cosas: una lectura a tiempo, un freno para la insulina y un aviso que despierte a la persona.

### 3. Solución propuesta

**Objetivo.** Elegimos 1 solo objetivo: complementar el monitor continuo y la bomba de insulina que la persona ya usa, para actuar antes de que llegue la hipoglucemia y asegurar que la persona despierte si hace falta.

- **Variable medida y principio de transducción.** Medimos la glucosa del líquido intersticial cada 5 min durante el sueño, con el sensor enzimático y amperométrico del CGM. La enzima glucosa oxidasa reacciona con la glucosa y produce peróxido de hidrógeno. Este se oxida en un electrodo y genera una corriente proporcional a la glucosa.
- **Información que entrega.** Para superar el retraso, el dispositivo invierte el modelo y estima la glucosa de la sangre a partir de la lectura del sensor: Gs ≈ G + τ·dG/dt. Con esa estimación y su tendencia proyecta la glucosa a 30 min.
- **Acción 1: frenar la insulina.** Si la proyección baja de 80 mg/dL, el dispositivo suspende la insulina basal de la bomba. Así repone la primera defensa que la persona perdió (origen 1). En el ensayo ya citado, esta suspensión redujo las noches con lecturas de 60 mg/dL o menos de 33 % a 21 % (Maahs et al., 2014).
- **Acción 2: despertar a la persona.** Si aun así la glucosa sigue cayendo, se activa una alarma que sube de intensidad: primero vibra, luego suena y al final avisa a un cuidador. Solo se detiene cuando la persona confirma que despertó, manteniendo apretado un botón mientras un acelerómetro detecta que se mueve. Esta alarma reemplaza el aviso que el cuerpo no da durante el sueño (origen 2). Hace falta porque una alarma simple no basta: en un estudio con niños y adolescentes, solo 29 % de las alarmas nocturnas los despertó (Buckingham et al., 2005).

Suspender la insulina y corregir el retraso ya existen. Nuestro aporte es confirmar que la persona despertó.

### 4. Viabilidad y limitaciones

- **Cómo comprobar que funciona.** Durante varias noches se compara la glucosa estimada con mediciones capilares. Se cuenta cuántas hipoglucemias detecta, cuántas alarmas son falsas y cuántos minutos se adelanta.
- **Qué puede causar errores o falsas alarmas.** El valor de τ cambia de una persona a otra, calcular la tendencia amplifica el ruido de la señal y dormir apoyado sobre el sensor produce lecturas falsamente bajas.
- **Límites.** La suspensión exige bomba de insulina, no retira la insulina ya inyectada y puede dejar la glucosa más alta al amanecer. La alarma, en cambio, sirve a cualquier persona que use un monitor continuo.

**En resumen.** Proponemos un complemento para el monitor y la bomba que le devuelve a la persona con diabetes tipo 1 las 2 defensas que le faltan mientras duerme: frenar la insulina antes de la baja y despertar si baja igual.

### Referencias

Basu, A., Dube, S., Veettil, S., Slama, M., Kudva, Y. C., Peyser, T., Carter, R. E., Cobelli, C., & Basu, R. (2015). Time lag of glucose from intravascular to interstitial compartment in type 1 diabetes. *Journal of Diabetes Science and Technology, 9*(1), 63–68. https://doi.org/10.1177/1932296814554797

Buckingham, B., Block, J., Burdick, J., Kalajian, A., Kollman, C., Choy, M., Wilson, D. M., Chase, P., & Diabetes Research in Children Network. (2005). Response to nocturnal alarms using a real-time glucose sensor. *Diabetes Technology & Therapeutics, 7*(3), 440–447. https://doi.org/10.1089/dia.2005.7.440

Cryer, P. E. (2008). The barrier of hypoglycemia in diabetes. *Diabetes, 57*(12), 3169–3176. https://doi.org/10.2337/db08-1084

Gill, G. V., Woodward, A., Casson, I. F., & Weston, P. J. (2009). Cardiac arrhythmia and nocturnal hypoglycaemia in type 1 diabetes—the "dead in bed" syndrome revisited. *Diabetologia, 52*(1), 42–45. https://doi.org/10.1007/s00125-008-1177-7

Maahs, D. M., Calhoun, P., Buckingham, B. A., Chase, H. P., Hramiak, I., Lum, J., Cameron, F., Bequette, B. W., Aye, T., Paul, T., Slover, R., Wadwa, R. P., Wilson, D. M., Kollman, C., Beck, R. W., & In Home Closed Loop Study Group. (2014). A randomized trial of a home system to reduce nocturnal hypoglycemia in type 1 diabetes. *Diabetes Care, 37*(7), 1885–1891. https://doi.org/10.2337/dc13-2159

Ogle, G. D., Wang, F., Haynes, A., Gregory, G. A., King, T. W., Deng, K., Dabelea, D., James, S., Jenkins, A. J., Li, X., Ma, R. C. W., Maahs, D. M., Oram, R. A., Pihoker, C., Svensson, J., Zhou, Z., Magliano, D. J., & Maniam, J. (2025). Global type 1 diabetes prevalence, incidence, and mortality estimates 2025: Results from the International Diabetes Federation Atlas, 11th edition, and the T1D Index version 3.0. *Diabetes Research and Clinical Practice, 225*, Article 112277. https://doi.org/10.1016/j.diabres.2025.112277

Schultes, B., Jauch-Chara, K., Gais, S., Hallschmid, M., Reiprich, E., Kern, W., Oltmanns, K. M., Peters, A., Fehm, H. L., & Born, J. (2007). Defective awakening response to nocturnal hypoglycemia in patients with type 1 diabetes mellitus. *PLoS Medicine, 4*(2), Article e69. https://doi.org/10.1371/journal.pmed.0040069
