# Estado

**Proyecto cerrado.** El grupo 1 presentó la propuesta en el Challenge de Ingeniería Biomédica en diciembre de 2026 y no la sigue desarrollando. Decidido por Stenon5 el 2026-12-12.

## Qué quedó hecho

- El [documento de una página](../challenge/02-documento-final.md), en la versión presentada, también en [Word](../challenge/02-documento-final.docx).
- El [guion del pitch](../challenge/03-pitch.md) de 3 minutos y su [diapositiva](../challenge/03-pitch-diapositiva.pdf).
- La [simulación](../simulacion/README.md) de 1000 noches sintéticas, fases 1 y 2, con código, pruebas y resultados.
- El [diseño anterior](../historial/medidor-no-invasivo/README.md), un medidor no invasivo, con su análisis de viabilidad.

## Qué no se probó

- La alarma que pide confirmar el despertar es solo diseño. No tiene código ni medición.
- Las noches salen de un generador, no de personas, y el cuerpo simulado no tiene glucagón ni adrenalina.
- La simulación no modela la cetoacidosis que puede causar suspender la insulina.
- El rango de 4,8 a 9,8 min de Basu 2015 es el tiempo hasta detectar un trazador. Usarlo como tau del modelo es una aproximación del grupo.
- Los parámetros de Hovorka se confirmaron en una fuente secundaria, no en el artículo original.
- Algunas cifras de las [tablas de fuentes](../challenge/fuentes-investigacion-2026-11-24.md) siguen «Sin verificar».

## Si alguien lo retoma

1. Simular la alarma con confirmación del despertar.
2. Contrastar los parámetros con los artículos originales.
3. Verificar en su fuente las cifras marcadas «Sin verificar».
