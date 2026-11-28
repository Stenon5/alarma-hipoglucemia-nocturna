# Alarma de hipoglucemia nocturna

Proyecto del grupo 1 del ramo Fisiología y Anatomía Humana (UTEM, Ingeniería Civil Biomédica, 2026), para el Challenge de Ingeniería Biomédica.

**La propuesta.** Un complemento para el monitor continuo de glucosa (CGM) y la bomba de insulina que la persona con diabetes tipo 1 ya usa. Corrige el retraso del sensor, proyecta la glucosa a 30 min y, si la proyección baja de 80 mg/dL, suspende la insulina basal. Si la glucosa sigue cayendo, activa una alarma que sube de intensidad y solo se detiene cuando la persona confirma que despertó.

**No es un dispositivo médico.** Es un trabajo académico. No diagnostica, no trata ni monitorea nada, y no debe usarse para decidir sobre la salud de nadie.

## Qué hay aquí

| Carpeta | Qué tiene |
|---|---|
| [`challenge/`](challenge/) | Lo que se entrega en el ramo: el documento de una página, el pitch con su diapositiva, las fuentes y el generador del Word |
| [`simulacion/`](simulacion/) | 1000 noches sintéticas: cuánto adelanta la alarma corregir el retraso del sensor (fase 1) y qué logra suspender la insulina (fase 2), con código, pruebas y resultados |

## De dónde viene

El proyecto partió como un medidor de glucosa no invasivo. El análisis de viabilidad concluyó que ese diseño no funcionaba, y el grupo cambió a esta propuesta. Ese trabajo, con la entrega del problema del Challenge, sigue en [simulacion-retraso-glucosa](https://github.com/Stenon5/simulacion-retraso-glucosa).

## Licencia

Código bajo licencia MIT, en [`LICENSE`](LICENSE).
