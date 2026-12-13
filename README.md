# Alarma de hipoglucemia nocturna

Proyecto del grupo 1 del ramo Fisiología y Anatomía Humana (UTEM, Ingeniería Civil Biomédica, 2026), para el Challenge de Ingeniería Biomédica.

**La propuesta.** Un complemento para el monitor continuo de glucosa (CGM) y la bomba de insulina que la persona con diabetes tipo 1 ya usa. Corrige el retraso del sensor, proyecta la glucosa a 30 min y, si la proyección baja de 80 mg/dL, suspende la insulina basal. Si la glucosa sigue cayendo, activa una alarma que sube de intensidad y solo se detiene cuando la persona confirma que despertó.

**La alarma con confirmación está en el diseño y no en el código.** La simulación prueba la corrección del retraso y la suspensión de la insulina. El despertar de la persona no se simula (`simulacion/README.md:181`).

**No es un dispositivo médico.** Es un trabajo académico. No diagnostica, no trata ni monitorea nada, y no debe usarse para decidir sobre la salud de nadie.

## Para qué existe

Una persona con diabetes tipo 1 puede tener una hipoglucemia (glucosa bajo 70 mg/dL) mientras duerme y no despertar. En un estudio, despertó 1 de 16 personas con diabetes tipo 1, frente a 10 de 16 sanas (`challenge/02-documento-final.md:24`). Este proyecto propone un complemento que actúe antes de que la glucosa baje y que intente despertar a la persona.

## Estado

**Cerrado.** La propuesta se presentó en diciembre de 2026 y no se sigue desarrollando. La simulación cubre las fases 1 y 2. La fase 3 es solo diseño. Detalle en [`docs/ESTADO.md`](docs/ESTADO.md).

## Empieza aquí

1. [`CONTRIBUTING.md`](CONTRIBUTING.md): la puerta de entrada. Tiene 2 caminos, leer y presentar sin instalar nada, o correr la simulación.
2. [`docs/en-5-minutos.md`](docs/en-5-minutos.md): cómo encajan las partes del sistema.
3. [`docs/glosario.md`](docs/glosario.md): los términos explicados.
4. [`docs/fichas/`](docs/fichas/README.md): 3 fichas técnicas de la simulación.

## Qué hay aquí

| Carpeta | Qué tiene |
|---|---|
| [`challenge/`](challenge/) | Lo que se entrega en el ramo: el documento de una página, el pitch con su diapositiva, las fuentes y el generador del Word |
| [`simulacion/`](simulacion/) | 1000 noches sintéticas: cuánto adelanta la alarma corregir el retraso del sensor (fase 1) y qué logra suspender la insulina (fase 2), con código, pruebas y resultados |
| [`docs/`](docs/) | La documentación para quien llega: explicación de 5 minutos, glosario, estado y fichas técnicas |
| [`historial/`](historial/medidor-no-invasivo/) | El diseño anterior, un medidor de glucosa no invasivo, con su análisis de viabilidad y la entrega del problema |

## De dónde viene

El proyecto partió como un medidor de glucosa no invasivo. El análisis de viabilidad concluyó que ese diseño no funcionaba, y el grupo cambió a esta propuesta. Ese trabajo, con la entrega del problema del Challenge, está en [`historial/medidor-no-invasivo/`](historial/medidor-no-invasivo/), con su historial de cambios completo.

## Cómo se usa

Para correr la simulación hace falta Python 3.10 o superior. Desde la carpeta `simulacion/`:

```
pip install -e ".[dev]"   # instala el paquete y sus dependencias
python run_all.py         # simula las 1000 noches y escribe los resultados (unos 10 s)
```

Los pasos completos, con la comprobación de que funcionó, están en [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Licencia

Código bajo licencia MIT, en [`LICENSE`](LICENSE).

La idea es de Stenon5. El texto se redactó con ayuda de IA y lo revisó Stenon5.
