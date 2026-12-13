# El proyecto en 5 minutos

Lee esto antes que las fichas. Explica qué hace el sistema y cómo encajan sus partes. Para instalar algo o correr la simulación, ve a [CONTRIBUTING.md](../CONTRIBUTING.md). Las siglas y términos nuevos están en el [glosario](glosario.md).

## El problema

Una persona con diabetes tipo 1 se duerme con una bomba que le entrega insulina sin parar. Si la glucosa baja de 70 mg/dL durante la noche (hipoglucemia), el cuerpo debería avisarle. Dormida, le cuesta despertar: en un estudio despertó 1 de 16 personas con diabetes tipo 1, frente a 10 de 16 sanas (`challenge/02-documento-final.md:24`).

## Cómo encajan las partes

```mermaid
flowchart LR
  P["Persona con diabetes tipo 1, dormida"]
  CGM["CGM: mide la glucosa del líquido intersticial cada 5 min"]
  ALG["Complemento propuesto: corrige el retraso del sensor y proyecta la glucosa a 30 min"]
  BOMBA["Bomba de insulina: suspende la basal"]
  ALARMA["Alarma progresiva: vibra, suena y avisa al cuidador"]
  CUID["Cuidador"]
  P -- "glucosa intersticial" --> CGM
  CGM -- "lecturas" --> ALG
  ALG -- "proyección bajo 80 mg/dL" --> BOMBA
  BOMBA -- "deja de entregar insulina nueva" --> P
  ALG -- "glucosa estimada bajo 70 mg/dL" --> ALARMA
  ALARMA -- "pide confirmar con botón y movimiento" --> P
  ALARMA -- "sin respuesta" --> CUID
  classDef solodiseno stroke-dasharray: 5 5
  class ALARMA,CUID solodiseno
```

Los recuadros de borde punteado son la fase 3, que está en el diseño y no en la simulación.

El complemento se conecta a lo que la persona ya usa: el sensor y la bomba. Son 4 ideas.

## Idea 1: el sensor llega tarde

**Analogía.** Una bañera y un vaso unidos por un tubo angosto. La bañera es la sangre. El vaso es el líquido entre las células. Si el nivel de la bañera baja, el del vaso baja un rato después. El sensor mide el vaso.

**La idea.** El monitor continuo de glucosa (CGM, Continuous Glucose Monitor) no mide la sangre. Mide el líquido intersticial, al que la glucosa llega con atraso (`simulacion/src/alarma_nocturna/sensor.py:11`). El código modela ese atraso con una constante de tiempo, tau, que va de 4,8 a 9,8 min según la persona (`simulacion/parametros.yaml:68-69`). Tau no es un retraso fijo: suaviza y atrasa a la vez. El código la supone constante toda la noche (`simulacion/README.md:176`). Si la glucosa cae rápido, la alarma suena tarde.

## Idea 2: corregir el atraso y mirar adelante

**Analogía.** Un auto que frena. Si conoces su velocidad, no solo dónde está, puedes calcular dónde estará en 30 segundos.

**La idea.** La rapidez con que baja la lectura permite estimar la glucosa real de la sangre y proyectarla a 30 min. Pero calcular esa rapidez con solo 2 lecturas amplifica el ruido del sensor. Por eso el proyecto compara 5 algoritmos. El propio, llamado C, usa un filtro de Kalman: mezcla lo que predice el modelo con lo que midió el sensor, según cuánto confía en cada uno (`simulacion/src/alarma_nocturna/algoritmos.py:77-134`). En las simulaciones dio 0,106 falsas alarmas por noche. La derivada directa con 2 lecturas dio 0,412 (`simulacion/results/resumen.md:51`, `simulacion/results/resumen.md:53`).

## Idea 3: frenar la insulina

**Analogía.** Cerrar la llave de una tina que se llena. Evita que entre más agua, pero el agua que ya cayó sigue ahí.

**La idea.** Si la proyección baja de 80 mg/dL, la bomba suspende la insulina basal (`simulacion/parametros.yaml:106`). La reanuda tras un mínimo de 30 min, y a más tardar a los 120 (`simulacion/src/alarma_nocturna/control.py:26-36`). Pero lo ya inyectado sigue pasando a la sangre (`simulacion/src/alarma_nocturna/fisiologia.py:171-176`). Y suspender no devuelve las defensas hormonales que el cuerpo perdió: en la simulación lo único que recupera la glucosa es que la insulina se acabe (`simulacion/src/alarma_nocturna/fisiologia.py:167`). Es una decisión de la bomba, no la regulación normal del cuerpo. La simulación tampoco modela la cetoacidosis ni las fallas de comunicación (ver la [ficha 03](fichas/03-suspension-y-resultados.md)).

## Idea 4: una alarma que exige respuesta

**Analogía.** Un despertador que no se apaga de un golpe: hay que mantener un botón apretado mientras te mueves.

**La idea.** Si la glucosa estimada baja de 70 mg/dL, el diseño prevé una alarma que sube: vibra, suena y avisa a un cuidador. Se detiene cuando la persona confirma con botón y movimiento (`challenge/02-documento-final.md:45`). Una alarma simple no basta: en un estudio con niños y adolescentes, solo 29 % de las alarmas nocturnas los despertó (`challenge/02-documento-final.md:45`).

Esta parte no está en el código (`simulacion/README.md:181`). Y confirmar una respuesta no es resolver la hipoglucemia. Deducción: pulsar un botón y moverse muestran que la persona respondió, no que esté lúcida ni que su glucosa suba.

## Qué mostró la simulación

Se simularon 1000 noches sintéticas, con y sin suspensión. En el escenario nominal (`simulacion/results/resumen.md:213`):

- Las noches con glucosa real bajo 70 bajaron de 28,3 % a 15,1 % con el algoritmo C.
- Casi todo el efecto está en las noches después de ejercicio: de 49,2 % a 1,6 % (`simulacion/results/resumen.md:277`).
- En 19,8 % de las noches la glucosa estimada igual baja de 70 y sonaría la alarma (`simulacion/results/resumen.md:222`). Esas son las noches que la fase 3 tendría que atender.

Lo que no demuestra:

- Las noches salen de un generador, no de personas (`simulacion/README.md:170`). El equipo eligió cuántas noches bajan (`simulacion/parametros.yaml:59-65`).
- El cuerpo simulado no tiene glucagón ni adrenalina (`simulacion/README.md:171`).
- Una simulación no prueba seguridad ni eficacia (`simulacion/README.md:180`).

## Dónde seguir

1. [Glosario](glosario.md), para cualquier término que no conozcas.
2. [Fichas técnicas](fichas/README.md), en orden: el cuerpo simulado, el sensor y sus algoritmos, la bomba y los resultados.
3. [Estado](ESTADO.md), para saber cómo quedó y qué no se probó.
4. [CONTRIBUTING.md](../CONTRIBUTING.md), para empezar a trabajar.
