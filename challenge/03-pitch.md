# Pitch de 3 minutos

**Cuándo:** Feria del Challenge. **Peso:** 5 %. La fecha de la feria, el resumen del guion y los pesos generales están en el [README de esta carpeta](README.md). La pauta completa del curso no es pública y no se reproduce en el repositorio.

## Nuestro guion

Unas 450 palabras en total. Se corta a los tres minutos. Esta versión, del 3 de diciembre de 2026, sigue los 5 bloques que pidió la profesora y tiene 456 palabras: 104, 115, 132, 72 y 33 por bloque, con los números escritos como se dicen. Prioriza la fisiología sobre las matemáticas.

Si en el ensayo pasa de 2:50, se quita primero esta frase, de 14 palabras: «Y en un ensayo, una de cada tres noches sin ayuda bajó de sesenta.»

| Tiempo | Momento | Nuestro texto |
|---|---|---|
| 0:00 a 0:30 | Problema, población y cifra | Esta noche, nueve millones y medio de personas con diabetes tipo 1 se van a dormir con un riesgo: la hipoglucemia nocturna. Viven con insulina inyectada, y si de noche hay más insulina de la que el cuerpo necesita, la glucosa baja demasiado. El cerebro depende de esa glucosa: sin ella puede haber convulsiones, coma y hasta la muerte. Lo grave es que dormidas no se dan cuenta. Cuando se provocó una hipoglucemia durante el sueño, despertó solo una de dieciséis personas con diabetes, frente a diez de dieciséis sanas. Y en un ensayo, una de cada tres noches sin ayuda bajó de sesenta. |
| 0:30 a 1:15 | Contrarregulación, sueño y glucosa intersticial | ¿Por qué pasa? Primero, la contrarregulación. Cuando la glucosa baja, una persona sana secreta menos insulina y luego sube el glucagón y la adrenalina. En la diabetes tipo 1 la insulina inyectada no se puede retirar, la respuesta del glucagón a la baja falla y la adrenalina también puede responder menos. Segundo, el sueño. El aviso simpático, con taquicardia, temblor y sudor, se debilita durmiendo. Y la falta de glucosa en el cerebro trae confusión y somnolencia: la persona puede despertar y no reaccionar bien. Tercero, el sensor mide el líquido intersticial, adonde la glucosa llega por difusión con minutos de atraso. Si la glucosa cae rápido, el sensor marca de más y avisa tarde. |
| 1:15 a 2:15 | Monitor, transducción y alertas progresivas | Nuestra propuesta complementa el monitor continuo de glucosa y la bomba de insulina que la persona ya usa. En el monitor, la enzima glucosa oxidasa reacciona con la glucosa del líquido intersticial y genera una corriente eléctrica proporcional, cada cinco minutos. Con la tendencia de varias lecturas, el dispositivo estima la glucosa de la sangre y la proyecta a treinta minutos. Si la proyección baja de ochenta, suspende la insulina basal, como ya hacen bombas validadas, por dos horas como máximo. Si la glucosa sigue cayendo, una alarma vibra, luego suena y al final avisa al cuidador. Para apagarla, la persona mantiene un botón apretado mientras un acelerómetro, que detecta movimiento por un cambio de capacitancia, confirma que se mueve. Y si en quince minutos la glucosa no sube, la alarma vuelve. |
| 2:15 a 2:45 | Validación, evidencia y límites | ¿Tiene respaldo? En un ensayo, suspender la insulina bajó las noches con hipoglucemia de treinta y tres a veintiún por ciento. Y las alarmas solas despertaron a niños y adolescentes solo el veintinueve por ciento de las veces. Probaríamos cuántas alarmas despiertan a la persona y cuánto tarda en responder. Límites: suspender mucho rato arriesga cetoacidosis, confirmar no prueba que la persona esté lúcida y dormir sobre el sensor da lecturas falsas. |
| 2:45 a 3:00 | Síntesis | En una frase: para las personas con diabetes tipo 1 y sus cuidadores, devolvemos las dos defensas que faltan de noche: frenar la insulina a tiempo y verificar que la persona responda. Gracias. |

## La diapositiva

Una sola, legible desde el fondo de la sala, sin videos. Versión del 3 de diciembre de 2026, con el mismo estilo del documento (Literata, Montserrat y el azul de los informes de laboratorio).

![Diapositiva del pitch](03-pitch-diapositiva.png)

- Para proyectar: [`03-pitch-diapositiva.pdf`](03-pitch-diapositiva.pdf), de 1 página en 16:9 y con las fuentes incrustadas.
- Fuente: [`generador/diapositiva.html`](generador/diapositiva.html). Se exporta a PNG y PDF con [`generador/exportar_diapositiva.ps1`](generador/exportar_diapositiva.ps1).
- Sigue los 5 bloques del guion: problema en el panel azul (casilla 01), mecanismo y núcleos (02 y 03), solución en cuatro pasos, Mide, Anticipa, Frena y Alerta (04 a 06), evidencia y límites y, en la franja azul del pie, el aporte.

## Quién dice qué

**Propuesta, a decidir en el grupo:** integrante 1 dice los bloques 1 y 2 (1:15), integrante 2 el bloque 3 (1:00) e integrante 3 los bloques 4 y 5 (0:45). Así cada uno habla entre 45 s y 1:15.

## Preguntas que podría hacer el panel

El panel reúne a la jefatura de carrera y a docentes de Informática y Computación. Son 2 minutos, así que alcanzan 3 o 4 preguntas: cada respuesta debe caber en unos 20 segundos. Preparadas el 26 de noviembre de 2026. El respaldo de cada una está en [`fuentes-investigacion-2026-11-24.md`](fuentes-investigacion-2026-11-24.md) y [`fuentes-innovacion-2026-11-26.md`](fuentes-innovacion-2026-11-26.md).

**Sobre lo que ya existe**

| Pregunta | Respuesta corta | Respaldo |
|---|---|---|
| ¿Esto no existe ya? | En parte sí. Algunas bombas ya suspenden la insulina cuando predicen una baja, y corregir el retraso del sensor con un modelo también está hecho. Lo que agregamos es verificar que la persona responda y seguir vigilando la glucosa después. No encontramos un dispositivo que lo haga, pero no podemos asegurar que no exista. | Müller 2019. Patentes de Abbott de 2008 y 2012 |
| ¿Por qué no miden la glucosa sin pinchar? | Lo evaluamos y lo descartamos. Hoy ninguna tecnología no invasiva está autorizada para decidir dosis de insulina, y no encontramos ninguna que publique su exactitud bajo 70 mg/dL, que es justo donde la necesitamos. | Aviso de la FDA de 2024. Barrido del 26 de noviembre |
| ¿Los sensores actuales no corrigen ya el retraso? | Solo en parte. En un estudio de 2025, cuando la glucosa caía a más de 2 mg/dL por minuto, 2 de los 3 sensores actuales marcaron 14 a 16 % sobre el valor real. | Eichenlaub 2025 |
| ¿Por qué no detectan el sudor o el pulso? | Porque en nuestra población esa señal llega débil: el sueño y las hipoglucemias repetidas atenúan la descarga simpática. Un detector de sudor de los años 80 detectó 42 de 46 hipoglucemias, pero dio 150 falsas alarmas. | Cryer 2008. Sejling 2015. Hansen y Duck 1983 |

**Sobre la fisiología**

| Pregunta | Respuesta corta | Respaldo |
|---|---|---|
| ¿Por qué falla el glucagón en la diabetes tipo 1? | La célula alfa sube el glucagón cuando baja la insulina dentro del islote. Sin células beta esa señal no existe, así que la respuesta del glucagón a la hipoglucemia falla, aunque la hormona se siga produciendo. Queda la adrenalina, que también puede responder menos. | Cryer 2008. Retroalimentación del documento final |
| ¿Por qué la persona no despierta? | Durante el sueño la respuesta simpática a la hipoglucemia es menor y cuesta más despertar. Las hipoglucemias recientes la debilitan todavía más. En el estudio que citamos despertó 1 de 16. | Cryer 2008. Schultes 2007 |
| ¿De dónde sale el retraso y cuánto vale? | La glucosa llega al líquido intersticial por difusión. La constante de tiempo es τ = V/(P·A). Medida con trazadores en diabetes tipo 1 fue de 4,8 a 9,8 min. No es un retraso fijo: cambia con la perfusión, entre personas y en el tiempo. Es una aproximación y lo reconocemos como límite. | Basu 2015 |
| ¿Por qué 80 mg/dL y 30 min? | Es la regla de una bomba aprobada: Basal-IQ de Tandem suspende si predice menos de 80 mg/dL en 30 minutos. Y coincide con la fisiología: en una persona sana la insulina empieza a bajar a los 80 a 85 mg/dL. | FDA, SSED P180008 (Basal-IQ). Cryer 2008 |

**Sobre el algoritmo (panel de Informática)**

| Pregunta | Respuesta corta | Respaldo |
|---|---|---|
| ¿Qué algoritmo usan? | Un modelo de primer orden. El intersticio sigue a la sangre con una constante τ, así que despejamos la sangre: Gs ≈ G + τ·m, con m la pendiente de una recta sobre al menos tres lecturas. Después extendemos la tendencia a 30 min. | Documento, sección 3 |
| Derivar una señal amplifica el ruido. ¿Cómo lo resuelven? | Es cierto. Por eso no derivamos con dos lecturas: usamos la pendiente de varias, o un filtro de Kalman, que ya se probó para predecir a 30 min con 90 % de sensibilidad y 79 % de especificidad. En nuestra simulación, derivar directo dio 4 veces más falsas alarmas que el filtro (0,41 contra 0,11 por noche). | Palerm y Bequette 2007. Simulación del repositorio |
| ¿Lo simularon? | Sí, en 1000 noches sintéticas. Corregir el retraso hizo sonar la alarma 5 min antes que el monitor solo, con 0,02 falsas alarmas más por noche. Suspender la insulina bajó las noches bajo 70 de 28 % a 15 %. Pero en 2 de cada 10 noches igual sonaría la alarma: ahí hace falta despertar a la persona. | Simulación del repositorio. Es sintética y no reemplaza un ensayo |
| ¿Cómo probarían que funciona? | Durante varias noches comparamos la glucosa estimada con mediciones capilares y contamos hipoglucemias detectadas, falsas alarmas y minutos de adelanto. Además, cada alarma registra si la persona despertó, un dato que no encontramos medido desde 2005. | Documento, sección 4 |

**Sobre la seguridad y el alcance**

| Pregunta | Respuesta corta | Respaldo |
|---|---|---|
| ¿Suspender la insulina no es peligroso? | Si se prolonga, sí: el riesgo principal es la cetoacidosis, porque sin insulina aumentan la lipólisis y los cuerpos cetónicos. Por eso dura entre 30 min y 2 h y se reanuda sola, como en SmartGuard de Medtronic. En el ensayo en casa la cetosis matinal fue menor a 1 % en los 2 grupos. | Maahs 2014. FDA, SSED P160017/S031 (MiniMed 670G) |
| ¿Y si la persona despierta pero no reacciona? | El botón y el movimiento muestran una respuesta, no que esté lúcida: la falta de glucosa en el cerebro confunde. Por eso, si en 15 min la glucosa no empieza a subir, la alarma vuelve y avisa al cuidador. Con una alarma, de 8 personas que despertaron solo 4 corrigieron la hipoglucemia solas. | Snogdal 2012. Retroalimentación del documento final |
| ¿Y quien no usa bomba? | La suspensión exige bomba. La alarma con confirmación sirve a cualquiera que use un monitor continuo. Sin bomba, despertar a tiempo es la única defensa. | Documento, sección 4 |
| ¿Cómo convierte el sensor la glucosa en una señal? | En el Dexcom G7, la glucosa oxidasa produce peróxido de hidrógeno, que se oxida en el electrodo y da una corriente. Otros sensores, como FreeStyle Libre, usan un mediador de osmio. El acelerómetro es MEMS capacitivo: una masa móvil cambia una capacitancia. | FDA, 510(k) K243214. PMC10490447 |
| ¿Qué pasa con las falsas alarmas por dormir sobre el sensor? | Es un límite real: la presión da lecturas falsamente bajas. El mismo acelerómetro que confirma el despertar podría reconocer esa postura. Es una extensión, no algo que ya resolvimos. | Baysal 2014, sin segunda revisión |
| ¿Quién accede a esto en Chile? | La Ley Ricarte Soto cubre la bomba con sensor para la diabetes tipo 1 inestable severa, que incluye las hipoglucemias graves sin aviso. | Minsal y Superintendencia de Salud |
| ¿Qué sonido despierta mejor? | En estudios de alarmas de incendio, un tono grave de 520 Hz despertó a 92 % de las personas en sueño profundo, frente a 56 % con una alarma aguda. No se ha probado en diabetes. | Bruck y Thomas 2009 |

Si no sabemos una respuesta, lo decimos y contamos cómo lo averiguaríamos. La pauta pide responder con precisión, no saberlo todo.

## Cadena de trazabilidad para la diapositiva (3 de diciembre de 2026)

Salió del documento de una página para que cupiera. Corresponde a la versión final de [`02-documento-final.md`](02-documento-final.md).

| # | Casilla | Contenido |
|---|---|---|
| 01 | Problema | Hipoglucemia nocturna en diabetes tipo 1 (9,5 millones de personas) |
| 02 | Mecanismo | Insulina inyectada que no se retira, respuesta del glucagón deteriorada, aviso simpático atenuado por el sueño y confusión por falta de glucosa en el cerebro |
| 03 | Contenido | Núcleos 2 (homeostasis), 6 (sistema autónomo) y 3 (transporte) |
| 04 | Variable | Glucosa intersticial y su pendiente, cada 5 min durante el sueño y proyectada a 30 min (medida), e insulina basal (modulada) |
| 05 | Transducción | Sensor enzimático amperométrico del Dexcom G7 (glucosa oxidasa, peróxido de hidrógeno y corriente en un electrodo) y acelerómetro MEMS capacitivo para verificar la respuesta |
| 06 | Salida | Suspensión de la insulina por 2 h como máximo y alarma escalonada que verifica una respuesta y vuelve si la glucosa no sube, para la persona con diabetes tipo 1 y su cuidador |
