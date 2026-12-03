# Time lag of glucose from intravascular to interstitial compartment in type 1 diabetes

| Campo | Valor |
| --- | --- |
| Id | basu-2015 |
| Autores u organización | Basu, A., Dube, S., Veettil, S., Slama, M., Kudva, Y. C., Peyser, T., Carter, R. E., Cobelli, C. y Basu, R. |
| Año y medio | 2015, Journal of Diabetes Science and Technology, 9(1), 63 a 68 |
| Enlace | https://doi.org/10.1177/1932296814554797 |
| Consultada | No consultada. Los datos salen del repo, revisado el 2026-12-03 |
| Licencia | No se sabe |
| Derechos | No evaluados. No se copia texto |
| Texto íntegro | Pendiente. No se guardó copia |
| Tipo de respaldo | C |
| Qué se leyó | Un resumen, según el repo (`challenge/fuentes-investigacion-2026-11-24.md:71`) |

## Qué usa el repo

- **Cifra.** El rango del tau real del sensor, de 4,8 a 9,8 min, medido en diabetes tipo 1 con trazadores (`simulacion/parametros.yaml:68-69`). El repo anota una mediana de 6,8 min en 6 personas, y de 5,3 a 6,2 min en personas sanas (`challenge/fuentes-investigacion-2026-11-24.md:71`).
- **Contexto.** El mismo documento cita Basu et al. 2013 en esa fila, que el código no usa.

## Límites

- Son 6 personas. Tau es una constante de tiempo de un modelo de primer orden y varía entre personas, no es un retraso fijo.
- El tau poblacional de 7 min que usan los algoritmos no sale de este estudio, es una decisión del trabajo (`simulacion/parametros.yaml:95`).

## Sin verificar

- Todas las cifras, contra el artículo. El repo las marca «Verificado en el resumen».
