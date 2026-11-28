# Pitch de 3 minutos

**Cuándo:** Feria del Challenge. **Peso:** 5 %. La fecha de la feria, el resumen del guion y los pesos generales están en el [README de esta carpeta](README.md). La pauta completa del curso no es pública y no se reproduce en el repositorio.

## Nuestro guion

Unas 450 palabras en total. Se corta a los tres minutos. Esta versión, del 26 de noviembre de 2026, tiene 451: 74, 116, 151, 73 y 37 por bloque, contando «9,5» como 3 palabras y «%» como 2.

Si en el ensayo pasa de 2:50, se quitan primero estas 2 frases, de 11 palabras cada una: «Y si nadie la detecta, puede alterar el ritmo del corazón.» y «Esa alarma reemplaza el aviso que el cuerpo no da dormido.»

| Tiempo | Momento | Nuestro texto |
|---|---|---|
| 0:00 a 0:30 | El problema | Esta noche, 9,5 millones de personas con diabetes tipo 1, que dependen de la insulina, se van a dormir con un riesgo: que su glucosa baje demasiado y no se den cuenta. Cuando se provocó una hipoglucemia durante el sueño, despertó solo 1 de 16 personas con diabetes, frente a 10 de 16 sanas. Y si nadie la detecta, puede alterar el ritmo del corazón. Ese es nuestro problema: la hipoglucemia nocturna. |
| 0:30 a 1:15 | La base fisiológica | ¿Por qué ocurre? Lo explican 3 mecanismos de esta asignatura. Primero, la homeostasis. En una persona sana, cuando la glucosa baja se secreta menos insulina, y suben el glucagón y la adrenalina. En la diabetes tipo 1, la insulina inyectada no se puede retirar y el glucagón se pierde. Segundo, el sistema nervioso autónomo. La descarga simpática da el aviso con taquicardia, temblor y sudor. Pero el sueño y las hipoglucemias recientes la debilitan, y la persona no despierta. Tercero, el transporte. El monitor mide el líquido intersticial, adonde la glucosa llega por difusión con 5 a 10 minutos de retraso. Si la glucosa cae rápido, el sensor marca de más y la alarma suena tarde. |
| 1:15 a 2:15 | La solución de ingeniería | Nuestra propuesta complementa el monitor y la bomba de insulina que la persona ya usa. La variable que medimos es la glucosa del líquido intersticial, cada 5 minutos durante el sueño. El principio de transducción es electroquímico: la enzima glucosa oxidasa reacciona con la glucosa y produce peróxido de hidrógeno, que al oxidarse en un electrodo genera una corriente proporcional a la glucosa. Con esa señal, el dispositivo corrige el retraso con el modelo y proyecta la glucosa de la sangre a 30 minutos. Si la proyección baja de 80, suspende la insulina basal de la bomba: repone la primera defensa que el cuerpo perdió. Y si la glucosa sigue cayendo, activa una alarma que sube de vibración a sonido y a aviso al cuidador. Solo se detiene cuando la persona confirma que despertó, con un botón y un acelerómetro. Esa alarma reemplaza el aviso que el cuerpo no da dormido. |
| 2:15 a 2:45 | Viabilidad y evidencia | ¿Funciona? En un ensayo, la suspensión predictiva bajó las noches con hipoglucemia de 33 a 21 %. En otro estudio, las alarmas despertaron a niños y adolescentes solo 29 % de las veces: por eso confirmamos el despertar. Para probarlo compararíamos la glucosa estimada con mediciones capilares y contaríamos las falsas alarmas. Reconocemos límites: la suspensión exige bomba, el retraso cambia entre personas y dormir sobre el sensor da lecturas falsas. |
| 2:45 a 3:00 | Cierre | En una frase: un complemento para el monitor y la bomba que le devuelve a la persona con diabetes tipo 1 las 2 defensas que le faltan mientras duerme: frenar la insulina y despertar a tiempo. Gracias. |

## La diapositiva

Una sola, legible desde el fondo de la sala, sin videos. Versión del 26 de noviembre de 2026, con el mismo estilo del documento (Literata, Montserrat y el azul de los informes de laboratorio).

![Diapositiva del pitch](03-pitch-diapositiva.png)

- Para proyectar: [`03-pitch-diapositiva.pdf`](03-pitch-diapositiva.pdf), de 1 página en 16:9 y con las fuentes incrustadas.
- Fuente: [`generador/diapositiva.html`](generador/diapositiva.html). Se exporta a PNG y PDF con [`generador/exportar_diapositiva.ps1`](generador/exportar_diapositiva.ps1).
- Sigue el orden del guion: problema (casilla 01), mecanismo y núcleos (02 y 03), solución (04 a 06) y, al pie, evidencia y límites.

## Quién dice qué

_Por repartir entre los integrantes del grupo 1._

## Preguntas que podría hacer el panel

El panel reúne a la jefatura de carrera y a docentes de Informática y Computación. Son 2 minutos, así que alcanzan 3 o 4 preguntas: cada respuesta debe caber en unos 20 segundos. Preparadas el 26 de noviembre de 2026. El respaldo de cada una está en [`fuentes-investigacion-2026-11-24.md`](fuentes-investigacion-2026-11-24.md) y [`fuentes-innovacion-2026-11-26.md`](fuentes-innovacion-2026-11-26.md).

**Sobre lo que ya existe**

| Pregunta | Respuesta corta | Respaldo |
|---|---|---|
| ¿Esto no existe ya? | En parte sí. Algunas bombas ya suspenden la insulina cuando predicen una baja, y corregir el retraso del sensor con un modelo también está hecho. Lo que agregamos es confirmar que la persona despertó. No encontramos un dispositivo que lo haga. | Müller 2019. Patentes de Abbott de 2008 y 2012 |
| ¿Por qué no miden la glucosa sin pinchar? | Lo evaluamos y lo descartamos. Hoy ninguna tecnología no invasiva está autorizada para decidir dosis de insulina, y no encontramos ninguna que publique su exactitud bajo 70 mg/dL, que es justo donde la necesitamos. | Aviso de la FDA de 2024. Barrido del 26 de noviembre |
| ¿Los sensores actuales no corrigen ya el retraso? | Solo en parte. En un estudio de 2025, cuando la glucosa caía a más de 2 mg/dL por minuto, 2 de los 3 sensores actuales marcaron 14 a 16 % sobre el valor real. | Eichenlaub 2025 |
| ¿Por qué no detectan el sudor o el pulso? | Porque en nuestra población esa señal llega débil: el sueño y las hipoglucemias repetidas atenúan la descarga simpática. Un detector de sudor de los años 80 detectó 42 de 46 hipoglucemias, pero dio 150 falsas alarmas. | Cryer 2008. Sejling 2015. Hansen y Duck 1983 |

**Sobre la fisiología**

| Pregunta | Respuesta corta | Respaldo |
|---|---|---|
| ¿Por qué se pierde el glucagón en la diabetes tipo 1? | La célula alfa sube el glucagón cuando baja la insulina dentro del islote. Sin células beta esa señal no existe, así que la segunda defensa se pierde junto con la primera. | Cryer 2008 |
| ¿Por qué la persona no despierta? | Durante el sueño la respuesta simpática a la hipoglucemia es menor y cuesta más despertar. Las hipoglucemias recientes la debilitan todavía más. En el estudio que citamos despertó 1 de 16. | Cryer 2008. Schultes 2007 |
| ¿De dónde sale el retraso y cuánto vale? | La glucosa llega al líquido intersticial por difusión. La constante de tiempo es τ = V/(P·A). Medida con trazadores en diabetes tipo 1 fue de 4,8 a 9,8 min. Cambia entre personas, y lo reconocemos como límite. | Basu 2015 |
| ¿Por qué 80 mg/dL y 30 min? | Es la regla que usan las bombas con suspensión predictiva. Y coincide con la fisiología: en una persona sana la insulina empieza a bajar a los 80 a 85 mg/dL. | Müller 2019. Cryer 2008 |

**Sobre el algoritmo (panel de Informática)**

| Pregunta | Respuesta corta | Respaldo |
|---|---|---|
| ¿Qué algoritmo usan? | Un modelo de primer orden. El intersticio sigue a la sangre con una constante τ, así que despejamos la sangre: Gs ≈ G + τ·dG/dt. Después extendemos la tendencia a 30 min. | Documento, sección 2 |
| Derivar una señal amplifica el ruido. ¿Cómo lo resuelven? | Es cierto, y lo declaramos como fuente de error. Por eso usamos un filtro de Kalman, que ya se probó para predecir a 30 min con 90 % de sensibilidad y 79 % de especificidad. En nuestra simulación, derivar directo dio 4 veces más falsas alarmas que el filtro (0,41 contra 0,11 por noche). | Palerm y Bequette 2007. Simulación del repositorio |
| ¿Lo simularon? | Sí, en 1000 noches sintéticas. Corregir el retraso hizo sonar la alarma 5 min antes que el monitor solo, con 0,02 falsas alarmas más por noche. Suspender la insulina bajó las noches bajo 70 de 28 % a 15 %. Pero en 2 de cada 10 noches la glucosa igual bajó: ahí hace falta despertar a la persona. | Simulación del repositorio. Es sintética y no reemplaza un ensayo |
| ¿Cómo probarían que funciona? | Durante varias noches comparamos la glucosa estimada con mediciones capilares y contamos hipoglucemias detectadas, falsas alarmas y minutos de adelanto. Además, cada alarma registra si la persona despertó, un dato que no encontramos medido desde 2005. | Documento, sección 4 |

**Sobre la seguridad y el alcance**

| Pregunta | Respuesta corta | Respaldo |
|---|---|---|
| ¿Suspender la insulina no es peligroso? | En el ensayo en casa no aumentó la cetosis de la mañana, que fue menor a 1 % en los 2 grupos. Sí subió algo la glucosa matinal: quedó sobre 180 mg/dL tras 27 % de las noches, frente a 21 %. | Maahs 2014 |
| ¿Y si la persona despierta pero no reacciona? | Por eso no basta con apagar la alarma: hay que mantener un botón y moverse. Si no confirma, avisa al cuidador. El paso siguiente sería confirmar también que la glucosa sube: con una alarma, de 8 personas que despertaron solo 4 corrigieron la hipoglucemia solas. | Snogdal 2012 |
| ¿Y quien no usa bomba? | La suspensión exige bomba. La alarma con confirmación sirve a cualquiera que use un monitor continuo. Sin bomba, despertar a tiempo es la única defensa. | Documento, sección 4 |
| ¿Qué pasa con las falsas alarmas por dormir sobre el sensor? | Es un límite real: la presión da lecturas falsamente bajas. El mismo acelerómetro que confirma el despertar podría reconocer esa postura. Es una extensión, no algo que ya resolvimos. | Baysal 2014, sin segunda revisión |
| ¿Quién accede a esto en Chile? | La Ley Ricarte Soto cubre la bomba con sensor para la diabetes tipo 1 inestable severa, que incluye las hipoglucemias graves sin aviso. | Minsal y Superintendencia de Salud |
| ¿Qué sonido despierta mejor? | En estudios de alarmas de incendio, un tono grave de 520 Hz despertó a 92 % de las personas en sueño profundo, frente a 56 % con una alarma aguda. No se ha probado en diabetes. | Bruck y Thomas 2009 |

Si no sabemos una respuesta, lo decimos y contamos cómo lo averiguaríamos. La pauta pide responder con precisión, no saberlo todo.

## Cadena de trazabilidad para la diapositiva (25 de noviembre de 2026)

Salió del documento de una página para que cupiera. Corresponde a la solución del borrador 1 de [`02-documento-final.md`](02-documento-final.md).

| # | Casilla | Contenido |
|---|---|---|
| 01 | Problema | Hipoglucemia nocturna en diabetes tipo 1 (9,5 millones de personas) |
| 02 | Mecanismo | Insulina inyectada que no se reduce, glucagón perdido y respuesta simpática atenuada por el sueño |
| 03 | Contenido | Núcleos 2 (homeostasis), 6 (sistema autónomo) y 3 (transporte) |
| 04 | Variable | Glucosa intersticial y su pendiente, cada 5 min durante el sueño y proyectada a 30 min (medida), e insulina basal (modulada) |
| 05 | Transducción | Sensor enzimático amperométrico (glucosa oxidasa, corriente en un electrodo) |
| 06 | Salida | Suspensión de la insulina y alarma escalonada con confirmación del despertar, para la persona con diabetes tipo 1 y su cuidador |
