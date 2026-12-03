# Challenge de Ingeniería Biomédica

Resumen de cómo se desarrolla el Challenge del ramo Fisiología y Anatomía Humana (Ingeniería Civil Biomédica, UTEM, 2026). Está escrito con palabras propias a partir de los documentos del curso, que no son públicos y se citan al final. Si la profesora cambia algo, se corrige aquí. Las fechas del Challenge viven solo en este archivo, y los demás enlazan en vez de repetirlas.

## En una mirada

| Qué | Dato |
|---|---|
| Qué se pide | Un problema real de salud, el mecanismo del cuerpo que lo explica y una solución de ingeniería biomédica que actúe sobre una variable medible |
| Peso en la nota del ramo | 10 %: documento de una página (5 %) y pitch de 3 minutos (5 %) |
| Equipos | Los mismos de los seminarios, de tres o cuatro integrantes. Este es el grupo 1 de la sección 572 |
| Propósito | Darle un uso aplicado a la fisiología y la anatomía del curso |
| Qué no se evalúa | La formulación de proyectos, que se ve en otros ramos de la carrera |

## Hitos y fechas

| Hito | Fecha para la sección 572 (viernes) | Peso | Qué se entrega | Archivo | Estado |
|---|---|---|---|---|---|
| Entrega del problema | Viernes 6 de noviembre, bloque 4, en clase | Formativa, sin nota | Media página: qué problema y qué mecanismo lo explica. Se devuelve con comentarios | [`01-problema.md`](https://github.com/Stenon5/simulacion-retraso-glucosa/blob/main/4-challenge/01-problema.md), con [PDF](https://github.com/Stenon5/simulacion-retraso-glucosa/blob/main/4-challenge/01-problema-entrega.pdf) y [Word](https://github.com/Stenon5/simulacion-retraso-glucosa/blob/main/4-challenge/01-problema-entrega.docx), en el repositorio anterior | Entregada, con comentarios |
| Documento de una página | Antes de la feria, en el aula virtual | 5 % | Problema, base fisiológica y solución, con al menos dos referencias | [`02-documento-final.md`](02-documento-final.md), con [Word](02-documento-final.docx) | Borrador listo |
| Pitch de 3 minutos | Feria del Challenge, viernes 4 de diciembre (por confirmar) | 5 % | Presentación oral ante el curso y un panel, con una sola diapositiva | [`03-pitch.md`](03-pitch.md), con la [diapositiva](03-pitch-diapositiva.pdf) | Guion y diapositiva listos |

**Por qué hay fechas dobles.** La recalendarización (versión 3, del 26 de octubre) trae dos calendarios: el de los miércoles, que pone la entrega del problema el 4 de noviembre y la feria el 2 de diciembre, y el de los viernes, que pone el 6 de noviembre y el 4 de diciembre. La sección 572 tiene clase los viernes, así que valen las segundas, pero conviene confirmarlo con la profesora. Las fechas de la presentación original del ramo (octubre y 9 u 11 de diciembre) ya no rigen.

**Acompañamiento.** La recalendarización dedicó la clase del 30 de octubre a relanzar el Challenge y resolver consultas. El bloque 4 de las clases se usa para seminarios o para el trabajo del Challenge con la docente.

## El requisito central: la trazabilidad fisiológica

El equipo tiene que poder nombrar tres cosas: el mecanismo del cuerpo que origina el problema, la variable medible sobre la que actúa la solución y el principio de transducción, es decir, cómo esa variable biológica se convierte en una señal eléctrica o digital. La pauta es explícita: sin esa cadena la propuesta no cumple, por atractiva que sea la tecnología.

La herramienta para ordenarlo es la **cadena de trazabilidad**, de seis casillas. Se completa antes de preparar el documento y la diapositiva. Si una casilla queda vacía, la propuesta no está lista.

| # | Casilla | Qué responde |
|---|---|---|
| 01 | Problema de salud | A quién afecta y con qué magnitud |
| 02 | Mecanismo fisiológico | Qué proceso del organismo lo origina |
| 03 | Contenido de la asignatura | En qué núcleo del curso se vio ese mecanismo |
| 04 | Variable medible | Qué se mide o se modula, y en qué ventana de tiempo |
| 05 | Principio de transducción | Qué fenómeno físico convierte esa variable en señal |
| 06 | Salida esperada | Qué entrega el dispositivo y a quién va dirigido |

## El pitch

El guion de los tres minutos recorre el problema, la base fisiológica (el núcleo del pitch y lo que más pesa), la solución de ingeniería, la viabilidad con su evidencia y un cierre de una frase. Se apoya en una sola diapositiva.

## Cómo se evalúa

El documento de una página y el pitch pesan 5 % cada uno en la nota del ramo, 10 % en total. En el pitch, la pertinencia fisiológica y anatómica es el criterio de mayor peso. La pauta completa, los casos de ejemplo del curso y la composición de la nota del ramo no se reproducen aquí porque los documentos del curso no son públicos. Se citan sus páginas en Fuentes.

## Cómo se trabaja en esta carpeta

- Cada hito tiene su archivo, y GitHub guarda cada versión.
- Las cifras salen del análisis en [`3-analisis-de-viabilidad/`](https://github.com/Stenon5/simulacion-retraso-glucosa/tree/main/3-analisis-de-viabilidad) y de las guías en [`docs/`](https://github.com/Stenon5/simulacion-retraso-glucosa/tree/main/docs), ambos en el repositorio anterior. También salen de [`fuentes-investigacion-2026-11-24.md`](fuentes-investigacion-2026-11-24.md) y de [`simulacion/results/resumen.md`](../simulacion/results/resumen.md). Si una cifra no está ahí, se verifica en su fuente antes de usarla.
- Los comentarios que la profesora haga a cada entrega se anotan en el archivo de esa entrega.
- Los mensajes de commit de esta carpeta deberían describirla, porque GitHub muestra el último junto a su nombre.

## Fuentes

Documentos del curso, publicados en su aula virtual. No se enlazan porque no son públicos.

- *Presentación de la asignatura*, Fisiología y Anatomía Humana, UTEM 2026. Páginas 14 a 21. Lo que este README no reproduce está en la página 14 (esquema de evaluación del ramo y peso del Challenge), la 18 (guion del pitch y reglas de tiempo y diapositiva), la 19 (pauta del pitch con sus pesos), la 20 (caso de referencia, propuestas que no cumplen y equivalencia a nota) y la 21 (feria). Los requisitos y la cadena de trazabilidad están en las páginas 16 y 17.
- *RE-Calendarización de Fisiología y Anatomía Humana*, versión 3, 26 de octubre de 2026. Páginas 2 a 8: fechas nuevas, hitos y ponderación (p. 7), guion (p. 7), pauta y reglas de la feria (p. 8) y esquema de evaluación del ramo (p. 8). Rige sobre la presentación en lo que cambie.
- *Tema 5, Excitabilidad, células y sinapsis*, página 23, y *Tema 7*, página 13: diapositivas que relacionan los contenidos con el Challenge. El segundo ejemplo que dio el curso, de ceguera por retinitis pigmentosa, está en el Tema 7.
