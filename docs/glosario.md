# Glosario

Solo términos del proyecto o que un estudiante de ingeniería no suele conocer. En orden alfabético.

## Fisiología y simulación

| Término | En simple | Ejemplo | Dónde aparece |
| --- | --- | --- | --- |
| Adelanto de la alarma | Minutos entre que suena la alarma y que la glucosa de la sangre cruza 70 mg/dL. Si es negativo, sonó tarde | El algoritmo B adelanta 23 min y el A suena 6 min tarde | [Ficha 02](fichas/02-sensor-y-algoritmos.md) |
| Algoritmos A, B, C, C-oráculo y D | Las 5 formas de estimar la glucosa de la sangre a partir del sensor | A usa la lectura tal cual. C usa el filtro de Kalman | [Ficha 02](fichas/02-sensor-y-algoritmos.md) |
| AR(1) | AutoRegresivo de orden 1: un ruido en que cada valor depende del anterior | El ruido del sensor simulado | [Ficha 02](fichas/02-sensor-y-algoritmos.md) |
| Basal | Insulina que la bomba entrega sin parar para cubrir las necesidades del cuerpo en reposo | Suspender la basal es que la bomba deje de entregar | [Ficha 01](fichas/01-modelo-fisiologico.md) |
| Bolo | Dosis de insulina que se entrega de una vez | Una noche «con bolo» recibe una dosis extra al comienzo | [Ficha 01](fichas/01-modelo-fisiologico.md) |
| Bomba de insulina | Aparato que entrega insulina bajo la piel de forma continua | La que el complemento le pide que suspenda | [Ficha 03](fichas/03-suspension-y-resultados.md) |
| Bootstrap | Repetir un cálculo con noches sorteadas al azar para ver cuánto varía el resultado | De ahí salen los intervalos de confianza | [Ficha 03](fichas/03-suspension-y-resultados.md) |
| Bucle abierto y bucle cerrado | Abierto: la simulación solo observa. Cerrado: lo observado cambia lo que hace la bomba | La fase 1 es abierta y la fase 2 es cerrada | [Ficha 03](fichas/03-suspension-y-resultados.md) |
| Cetoacidosis | Complicación grave por falta de insulina: el cuerpo produce cuerpos cetónicos y la sangre se acidifica | Es el riesgo de dejar la basal suspendida mucho rato. La simulación no la modela | [Ficha 03](fichas/03-suspension-y-resultados.md) |
| CGM | Continuous Glucose Monitor, monitor continuo de glucosa. Un sensor bajo la piel que mide cada 5 min | Mide el líquido intersticial, no la sangre | [Ficha 02](fichas/02-sensor-y-algoritmos.md) |
| Compresión del sensor | Si la persona se acuesta sobre el sensor, la presión baja la lectura sin que baje la glucosa | Un hundimiento falso de 30 a 50 mg/dL | [Ficha 02](fichas/02-sensor-y-algoritmos.md) |
| Contrarregulación | Las defensas del cuerpo cuando la glucosa baja: secretar menos insulina y liberar glucagón y adrenalina | El cuerpo simulado no las tiene | [Ficha 01](fichas/01-modelo-fisiologico.md) |
| Diabetes tipo 1 | El cuerpo no produce insulina, así que la persona la recibe con inyecciones o con una bomba | La población para la que se diseña el complemento | [En 5 minutos](en-5-minutos.md) |
| Falsa alarma | Alarma que suena sin que la glucosa de la sangre haya bajado de 70 | B da 0,454 por noche y C da 0,106 | [Ficha 02](fichas/02-sensor-y-algoritmos.md) |
| Fases 1, 2 y 3 | 1: ver cuánto antes avisa cada algoritmo. 2: ver qué logra suspender la insulina. 3: la alarma que exige confirmar, que solo existe como diseño | Las fases 1 y 2 están en el código. La 3 no | [Ficha 03](fichas/03-suspension-y-resultados.md) |
| Filtro de Kalman | Método que mezcla lo que predice un modelo con lo que mide el sensor, según cuánto confía en cada uno | El algoritmo C | [Ficha 02](fichas/02-sensor-y-algoritmos.md) |
| Gs y Gi | Gs es la glucosa de la sangre. Gi es la del líquido intersticial, que es la que lee el sensor | Gs se estima a partir de Gi | [Ficha 02](fichas/02-sensor-y-algoritmos.md) |
| Hipoglucemia | Glucosa en sangre bajo 70 mg/dL | Aquí cuenta si dura 15 min o más | [Ficha 03](fichas/03-suspension-y-resultados.md) |
| Insulina a bordo | Insulina ya inyectada que todavía no pasó a la sangre | Suspender la bomba no la quita | [Ficha 01](fichas/01-modelo-fisiologico.md) |
| Intervalo de confianza de 95 % | Rango en que, con 95 % de confianza, cae el valor verdadero | 15,1 [13,2 a 17,4] significa que el valor probable va de 13,2 a 17,4 | [Ficha 03](fichas/03-suspension-y-resultados.md) |
| Líquido intersticial | El líquido que baña a las células, entre ellas y los capilares. La glucosa llega ahí desde la sangre con atraso | Es donde mide el CGM | [En 5 minutos](en-5-minutos.md) |
| MARD | Mean Absolute Relative Difference, error medio del sensor respecto a la sangre, en porcentaje | 5,94 % para el sensor solo | [Ficha 02](fichas/02-sensor-y-algoritmos.md) |
| mg/dL | Miligramos de glucosa por decilitro de sangre | El umbral de hipoglucemia es 70 mg/dL | [En 5 minutos](en-5-minutos.md) |
| Mínimos cuadrados | Ajustar una recta a varios puntos de modo que quede lo más cerca posible de todos | El algoritmo B la ajusta a las últimas 7 lecturas | [Ficha 02](fichas/02-sensor-y-algoritmos.md) |
| Noche sintética | Una noche inventada por el generador de la simulación, no medida en una persona | Se simulan 1000 | [Ficha 01](fichas/01-modelo-fisiologico.md) |
| Política 0, B y C | Las 3 reglas que usa la bomba en la fase 2. 0 nunca suspende. B y C suspenden con la proyección del algoritmo del mismo nombre | La política C es la del proyecto | [Ficha 03](fichas/03-suspension-y-resultados.md) |
| Proyección a 30 min | Estimación de cuánto valdrá la glucosa 30 min después, siguiendo su tendencia | Si baja de 80 mg/dL, la bomba suspende | [Ficha 02](fichas/02-sensor-y-algoritmos.md) |
| RK4 | Runge-Kutta de orden 4, un método numérico para resolver ecuaciones paso a paso | Avanza el cuerpo simulado minuto a minuto | [Ficha 01](fichas/01-modelo-fisiologico.md) |
| Semilla | Número que fija los sorteos al azar para que 2 corridas den lo mismo | La semilla maestra es 20261128 | [Ficha 01](fichas/01-modelo-fisiologico.md) |
| Tau | Constante de tiempo del atraso entre la sangre y el líquido intersticial. No es un retraso fijo | Va de 4,8 a 9,8 min según la persona | [Ficha 02](fichas/02-sensor-y-algoritmos.md) |
| Umbral de suspensión | Valor de la proyección bajo el cual la bomba suspende la basal | 80 mg/dL | [Ficha 03](fichas/03-suspension-y-resultados.md) |

## Para colaborar

| Término | En simple | Ejemplo | Dónde aparece |
| --- | --- | --- | --- |
| Clonar | Descargar una copia del repositorio a tu computador | `git clone` con la dirección del repositorio | [CONTRIBUTING](../CONTRIBUTING.md) |
| Commit | Una foto guardada de tus cambios, con una frase que dice qué hiciste | «Corrige la frase del 20 % del pitch» | [CONTRIBUTING](../CONTRIBUTING.md) |
| Git | Programa que guarda cada versión de los archivos y quién cambió qué | El historial de este repositorio | [CONTRIBUTING](../CONTRIBUTING.md) |
| Issue | Una tarea o pregunta anotada en la página del repositorio en GitHub | «Falta el reparto del guion» | [CONTRIBUTING](../CONTRIBUTING.md) |
| pip | Instalador de los paquetes de Python | Instala numpy y las demás dependencias | [CONTRIBUTING](../CONTRIBUTING.md) |
| Pull Request (PR) | Solicitud para que otros revisen tus cambios y los sumen al proyecto | Es lo que abres al terminar tu rama | [CONTRIBUTING](../CONTRIBUTING.md) |
| pytest | Programa que corre las pruebas automáticas y dice si pasan | Comprueba que la instalación funcionó | [CONTRIBUTING](../CONTRIBUTING.md) |
| Rama | Una línea de trabajo paralela, para cambiar cosas sin tocar la versión principal | Una rama por cada tarea | [CONTRIBUTING](../CONTRIBUTING.md) |
| Repositorio | La carpeta del proyecto con todo su historial | Esta carpeta | [CONTRIBUTING](../CONTRIBUTING.md) |
| ruff | Programa que revisa el estilo del código | Se corre antes de proponer un cambio | [CONTRIBUTING](../CONTRIBUTING.md) |
| YAML | YAML Ain't Markup Language: formato de texto para guardar datos. Aquí guarda los parámetros de la simulación | `simulacion/parametros.yaml` | [CONTRIBUTING](../CONTRIBUTING.md) |
