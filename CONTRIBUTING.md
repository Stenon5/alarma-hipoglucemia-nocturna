# Cómo colaborar

El proyecto está cerrado. Esta guía sirve para leerlo o reproducirlo.

Hay 2 caminos. Elige uno al empezar, no necesitas los dos.

| Camino | Para quién | Qué necesitas instalar |
| --- | --- | --- |
| 1. Leer y presentar | Quien revisa el documento y el pitch, o ayuda a presentarlos | Nada. Un navegador basta |
| 2. Correr la simulación | Quien quiere reproducir las cifras o cambiar el código | Git y Python 3.10 o superior |

Si no sabes cuál, empieza por el 1. Puedes pasar al 2 cuando quieras.

Antes de cualquier camino, lee [docs/en-5-minutos.md](docs/en-5-minutos.md). Si un término te suena raro, está en el [glosario](docs/glosario.md).

## Prepara tu entorno

### Camino 1: leer y presentar

No se instala nada. Abre estos archivos en GitHub:

- El documento de una página: [challenge/02-documento-final.md](challenge/02-documento-final.md). El mismo texto en Word está en [challenge/02-documento-final.docx](challenge/02-documento-final.docx).
- El guion del pitch: [challenge/03-pitch.md](challenge/03-pitch.md).
- La diapositiva: [challenge/03-pitch-diapositiva.pdf](challenge/03-pitch-diapositiva.pdf).
- Cómo quedó el proyecto y qué no se probó: [docs/ESTADO.md](docs/ESTADO.md).

Comprueba que funcionó: ves el guion con una tabla de 5 filas, desde «El problema» hasta «Cierre».

### Camino 2: correr la simulación

Necesitas Git y Python 3.10 o superior. Revisa si ya los tienes:

```
git --version      # muestra la versión de Git, o un error si no está instalado
python --version   # muestra la versión de Python, que debe ser 3.10 o superior
```

Si falta alguno, instálalo desde [git-scm.com](https://git-scm.com) y [python.org](https://www.python.org/downloads/). En Windows, marca «Add python.exe to PATH» al instalar Python. En Mac y Linux usa `python3` y `pip3` donde estas instrucciones dicen `python` y `pip`.

Luego descarga el proyecto e instálalo:

```
git clone https://github.com/Stenon5/alarma-hipoglucemia-nocturna.git   # descarga el repositorio
cd alarma-hipoglucemia-nocturna/simulacion                              # entra a la carpeta de la simulación
pip install -e ".[dev]"                                                 # instala el paquete y sus dependencias
```

`pip` instala solo lo que pide el proyecto: numpy, scipy, matplotlib y pyyaml, más pytest para las pruebas y ruff para revisar el estilo.

El último paso comprueba que funcionó:

```
python -m pytest -q   # corre las pruebas automáticas
```

La última línea debe decir `28 passed` y no debe decir `failed` ni `error`. Si falla, no sigas: abre un issue con el mensaje completo.

## Tu primera tarea

### Camino 1: comprueba una cifra del pitch

El guion cita cifras de la simulación. Compruébalas tú:

1. Abre [challenge/03-pitch.md](challenge/03-pitch.md) y busca la fila «¿Lo simularon?». Dice que suspender la insulina bajó las noches bajo 70 de 28 % a 15 %, y que en 2 de cada 10 noches igual sonaría la alarma.
2. Abre [simulacion/results/resumen.md](simulacion/results/resumen.md) y busca el título «Fase 2: suspensión en bucle cerrado (escenario nominal)».
3. En esa tabla, mira las columnas «0 sin suspensión» y «C nuestro» en 2 filas: «Noches con sangre < 70 (%)» y «Noches con Gs de C < 70, sonaría la alarma (%)».

Resultado que debes ver: 15,1 en la primera fila y 19,8 en la segunda. La glucosa real bajo 70 con suspensión queda en 15 %, desde cerca de 28 % sin ella. El «2 de cada 10» sale de la segunda fila, que son noches en que sonaría la alarma.

### Camino 2: cambia el umbral de suspensión

Vas a probar qué pasa si la bomba suspende la insulina bajo 75 mg/dL y no bajo 80.

1. Abre `simulacion/parametros.yaml` en un editor de texto y busca la línea 106, `umbral_suspension: 80.0`. Cámbiala a `umbral_suspension: 75.0` y guarda.
2. Corre las pruebas. Deben pasar igual:

```
python -m pytest -q   # corre las pruebas con el umbral nuevo
```

3. Corre la simulación completa:

```
python run_all.py   # simula las 1000 noches y reescribe results/ y figuras/ (unos 10 s)
```

   `run_all.py` hace, en orden: genera las 1000 noches y las lecturas del sensor, corre la fase 1 (4 escenarios y el barrido de tau), comprueba la calibración del generador, corre la fase 2 (políticas 0, B y C) y escribe los csv, `results/resumen.md` y las 5 figuras. Termina con `Listo en 11 s. Calibración cumple: True`.

4. Abre `simulacion/results/resumen.md` y busca otra vez la tabla «Fase 2». La columna «0 sin suspensión» queda igual, porque esa política nunca suspende. Las columnas B y C cambian, porque ahora suspenden con otro umbral: con 75, las noches bajo 70 con C suben de 15,1 % a 16,0 %.
5. Deshaz el cambio:

```
git restore parametros.yaml results figuras   # vuelve esos archivos a como estaban
git status --short                            # lista los archivos con cambios
```

Resultado que debes ver: `git status --short` no lista ningún archivo de `simulacion/`, y el umbral vuelve a 80. Para que este cambio fuera real, habría que corregir además el 80 que está escrito en `simulacion/docs/especificacion.md` y en `simulacion/README.md`.

## Cómo proponer un cambio

Un cambio por rama. Así se revisa más fácil.

```
git switch -c mi-primer-cambio                       # crea una rama y se cambia a ella
git add .                                            # marca todos tus cambios para guardarlos
git commit -m "Corrige una errata del pitch"    # guarda los cambios con una frase que dice qué hiciste
git push -u origin mi-primer-cambio                  # sube tu rama a GitHub
```

Después abre la página del repositorio en GitHub. Te ofrecerá crear un Pull Request. Descríbelo en 2 o 3 frases. Si `git push` responde que no tienes permiso, abre un issue y pide que te agreguen como colaborador.

Antes de subir, si tocaste código de `simulacion/`, corre desde esa carpeta:

```
python -m pytest -q       # las pruebas deben pasar
python -m ruff check .    # revisa el estilo del código
```

Reglas del repositorio:

- Si cambias código, cambia en el mismo commit la ficha de `docs/fichas/` que lo describe.
- No edites a mano los archivos de `simulacion/results/`. Los genera `python run_all.py`.
- `challenge/02-documento-final.md` es la fuente del Word. Si cambias el texto, el Word se regenera con [challenge/generador/README.md](challenge/generador/README.md).
- La alarma con confirmación es solo diseño. No la presentes como algo ya probado.

## A quién preguntar

- Dudas del código, de la documentación o de qué hacer: abre un issue en el repositorio.
- Dudas de lo que pide el Challenge: pregunta en el grupo 1 del ramo. Lo que se sabe del Challenge está en [challenge/README.md](challenge/README.md).

## Mapa de la documentación

| Archivo | Qué tiene |
| --- | --- |
| [README.md](README.md) | De qué trata el proyecto, en una página |
| [docs/en-5-minutos.md](docs/en-5-minutos.md) | Cómo encajan las partes del sistema, sin código |
| [docs/glosario.md](docs/glosario.md) | Términos explicados |
| [docs/ESTADO.md](docs/ESTADO.md) | Cómo quedó el proyecto y qué no se probó |
| [docs/fichas/README.md](docs/fichas/README.md) | 3 fichas técnicas de la simulación y sus fuentes |
| [challenge/README.md](challenge/README.md) | Qué pide el Challenge y sus fechas |
| [simulacion/README.md](simulacion/README.md) | Todos los comandos y resultados de la simulación |

## Dónde está el código

Todo el código central está en `simulacion/src/alarma_nocturna/`:

| Archivo | Qué hace |
| --- | --- |
| `fisiologia.py` | El cuerpo simulado y el generador de las 1000 noches |
| `sensor.py` | El CGM: retraso, ruido y compresión |
| `algoritmos.py` | Los 5 algoritmos (A, B, C, C-oráculo y D) |
| `control.py` | La bomba: cuándo suspende y cuándo reanuda |
| `simulacion.py` | El bucle que une cuerpo, sensor, algoritmos y bomba cada 5 min |
| `metricas.py` | Las cifras de los resultados y sus intervalos de confianza |

Los valores numéricos viven en `simulacion/parametros.yaml` y el comando principal es `simulacion/run_all.py`.
