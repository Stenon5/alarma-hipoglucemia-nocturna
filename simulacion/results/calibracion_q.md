# Calibración de q del filtro C

Conjunto de calibración: 500 noches, semilla 777, escenario nominal sin suspensión.
Criterio: máximo adelanto mediano de C sujeto a falsas alarmas por noche de C menores o iguales que las de A (0,084) más 0,05. El empate se resuelve por menos falsas alarmas.

| q | Adelanto mediano de C (min) | Detectados (%) | Falsas alarmas por noche de C (todas) | Cumple el tope | Adelanto mediano de A (min), referencia |
|---|---|---|---|---|---|
| 0,0001 | -11 | 82,4 | 0,080 | sí | -6 |
| 0,0003 | -9 | 89,4 | 0,096 | sí | -6 |
| 0,001 | -4 | 90,1 | 0,104 | sí | -6 |
| 0,003 | -1 | 88,0 | 0,118 | sí (vigente) | -6 |
| 0,01 | 1 | 89,4 | 0,152 | no | -6 |
| 0,03 | 3 | 89,4 | 0,188 | no | -6 |
| 0,1 | 4 | 91,5 | 0,244 | no | -6 |
| 0,3 | 6 | 93,7 | 0,312 | no | -6 |
| 1 | 10 | 95,8 | 0,410 | no | -6 |
| 3 | 11 | 96,5 | 0,536 | no | -6 |


q vigente en parametros.yaml: 0,003, cumple el tope. El mejor valor por el criterio en este conjunto es 0,003. No se cambia el q vigente porque sigue cumpliendo el tope.
