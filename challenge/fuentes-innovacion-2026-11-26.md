# Fuentes sobre innovación (investigación del 26 de noviembre de 2026)

Pregunta: si en la línea del proyecto (medición no invasiva de glucosa, compensación del retraso con filtro de Kalman, detección y despertar en la hipoglucemia nocturna) queda espacio para algo innovador. Consulta hecha el 2026-11-26 con 4 búsquedas en paralelo, una por frente, y una verificación por muestreo. Complementa a [`fuentes-investigacion-2026-11-24.md`](fuentes-investigacion-2026-11-24.md).

**Cómo leer la columna Estado**

- **Verificado:** abierto ese día en PubMed, en PMC o en el texto de la patente.
- **Agente:** lo leyó el agente buscador en el resumen o en el texto completo, sin segunda revisión.
- **Sin verificar:** solo fragmento de buscador, nota de prensa o página informativa. No citar sin abrir la fuente.

## 1. Lo que ya está hecho

| Pieza | Quién y cuándo | Fuente | Estado |
|---|---|---|---|
| Corregir el retraso con valor + τ × velocidad de cambio, con τ de población | Abbott, prioridad 2012-09-26 | Patente US9907492B2, "Method and apparatus for improving lag correction during in vivo measurement of analyte concentration with analyte concentration variability and range data" | Verificado en el texto de la patente |
| Estimar la constante de retraso con lecturas del sensor y medidas de referencia | Abbott, prioridad 2008-01-31 | Patente US8473022B2, "Analyte sensor with time lag compensation" | Verificado el título y el método. Que sea por usuario y se actualice: Agente |
| Filtro de Kalman extendido en un CGM | Knobbe y Buckingham, 2005 | *Diabetes Technol Ther*. https://doi.org/10.1089/dia.2005.7.15 | Agente |
| Predicción a 30 min con filtro de Kalman | Palerm y Bequette, 2007 | Está en el archivo del 24 de noviembre | Verificado el 24 |
| Compresión del sensor durante el sueño, con acelerómetro y postura como señales de contexto | Dexcom, prioridad 2018 según el agente | Patente US12502107B2, "Systems, devices, and methods to compensate for temperature effects on sensors" | Verificado en los ejemplos de la memoria. Las reivindicaciones concedidas tratan de otra cosa: Agente |
| Detectar bajas falsas por compresión solo con la señal del CGM: detecta 88,34 % con 1,70 % de falsas | Baysal y cols., 2014 | *J Diabetes Sci Technol*. https://doi.org/10.1177/1932296814553267 | Agente |
| CGM más variabilidad de la frecuencia cardíaca: sensibilidad 79 %, especificidad 99 %, 16 de 16 eventos y 22 min de adelanto. 10 personas, de día | Cichosz y cols., 2014 | "A novel algorithm for prediction and detection of hypoglycemia based on continuous glucose monitoring and heart rate variability in patients with type 1 diabetes". *J Diabetes Sci Technol, 8*(4), 731-737. https://doi.org/10.1177/1932296814528838 | Verificado en el resumen |
| Modelo fisiológico más filtro de Kalman sobre una señal no invasiva de microondas, sin datos en personas | Ren y cols., 2025 | IEEE EMBC. https://doi.org/10.1109/EMBC58623.2025.11253995 | Agente |

## 2. El retraso y los sensores de hoy

| Dato | Fuente | Estado |
|---|---|---|
| 24 adultos con diabetes tipo 1 usaron a la vez Libre 3, Dexcom G7 y Simplera. Cuando la glucosa caía a más de 2 mg/dL por minuto, el sesgo frente al laboratorio fue +15,5 %, +13,9 % y +1,0 %. Con glucosa estable fue +9,9 %, +6,8 % y −4,5 %. Detección de valores de 70 mg/dL o menos: 73,0 %, 79,6 % y 93,1 % | Eichenlaub y cols. (2025). "Performance of three continuous glucose monitoring systems in adults with type 1 diabetes". *J Diabetes Sci Technol, 20*(4), 1131-1140. https://doi.org/10.1177/19322968251315459 | Verificado en las tablas 4 y 5 del texto completo |
| Lectura propia de esa tabla: en los 3 sensores el sesgo sube entre 5,5 y 7,1 puntos al pasar de estable a caída rápida. La huella del retraso sigue presente en los sensores actuales, aunque es menor que el retraso fisiológico sin compensar | Cálculo sobre la tabla 4 | Interpretación, no dato del artículo |
| Sensor en la dermis: 93 % de los sensores tuvo τ de 0 a 2 min, frente a −10 a más de 10 min en los CGM comerciales. 55 personas con diabetes tipo 1. Todos los autores son de la empresa que fabrica el sensor | Ahmad y cols. (2025). "Dermal glucose sensing has a shorter time lag relative to blood glucose: Implications for hypoglycemia detection and time in range". *J Diabetes Sci Technol*. https://doi.org/10.1177/19322968251389630 | Verificado en el resumen |
| Tras una hipoglucemia inducida, el flujo sanguíneo del tejido adiposo subcutáneo aumenta de forma transitoria por un mecanismo β-adrenérgico. Va en contra de la hipótesis de que la hipoglucemia reduce la perfusión y alarga el retraso | Bolinder y cols. (1996). "Stimulation of adipose tissue lipolysis following insulin-induced hypoglycaemia: evidence of increased beta-adrenoceptor-mediated lipolytic response in IDDM". *Diabetologia, 39*(7), 845-853. https://doi.org/10.1007/s001250050519 | Verificado en el resumen |
| Retraso total de 12,5 min en un sensor antiguo: 16,8 min con glucosa bajando y 9,9 min subiendo | Kovatchev y cols., 2009. https://doi.org/10.1089/dia.2008.0044 | Agente |
| Durante el ejercicio el CGM va 12 ± 11 min atrás | Zaharieva y cols., 2019. https://doi.org/10.1089/dia.2018.0364 | Agente |
| Una revisión de 2026 dice que el efecto del flujo local y la perfusión de cada paciente sobre el retraso sigue casi sin explorar | Ciarrocchi y cols., 2026. https://doi.org/10.3389/fbioe.2025.1717650 | Agente |

## 3. El despertar

| Dato | Fuente | Estado |
|---|---|---|
| En sueño profundo, un tono de onda cuadrada de 520 Hz despertó a 92 % a 75 dBA, frente a 56 % con la alarma aguda de 3100 Hz. Los vibradores de cama y de almohada despertaron a 80 a 84 %, y las luces a 27 %. 38 adultos con pérdida auditiva. Los autores dicen que el tono grave también gana en niños, adultos mayores y personas con alcohol | Bruck y Thomas (2009). "Smoke alarms for sleeping adults who are hard-of-hearing: comparison of auditory, visual, and tactile signals". *Ear Hear, 30*(1), 73-80. https://doi.org/10.1097/AUD.0b013e3181906f89 | Verificado en el resumen |
| 10 personas con diabetes tipo 1 e hipoglucemia inadvertida, con una alarma por EEG durante el sueño: 8 despertaron con la alarma. De esas 8, 4 corrigieron la hipoglucemia solas y 4 necesitaron glucosa por vía venosa. Hubo 2 falsas alarmas | Snogdal y cols. (2012). "Detection of hypoglycemia associated EEG changes during sleep in type 1 diabetes mellitus". *Diabetes Res Clin Pract, 98*(1), 91-97. https://doi.org/10.1016/j.diabres.2012.04.014 | Verificado en el resumen |
| 24 personas con diabetes tipo 1, 10 con percepción normal y 14 con hipoglucemia inadvertida. A 2,0 a 2,5 mmol/L, los cambios del EEG y la caída de la función cognitiva fueron iguales en los 2 grupos. La adrenalina y el cortisol subieron menos en el grupo con hipoglucemia inadvertida | Sejling y cols. (2015). "Hypoglycemia-associated changes in the electroencephalogram in patients with type 1 diabetes and normal hypoglycemia awareness or unawareness". *Diabetes, 64*(5), 1760-1769. https://doi.org/10.2337/db14-1359 | Verificado en el resumen |
| En Buckingham 2005 los participantes despertaron con 40 % de la primera alarma de la noche y con 28 % de las siguientes | Está en el archivo del 24 de noviembre | Verificado en el resumen |
| No apareció ningún estudio posterior a 2005 que mida cuántas alarmas de los CGM actuales despiertan a la persona | 2 búsquedas, el 24 y el 26 de noviembre | Hueco. Ausencia de resultados, no prueba |
| No apareció ningún dispositivo que exija confirmar el despertar con una tarea o una punción, ni una alarma médica que elija el momento según la etapa del sueño | Búsqueda del 26 de noviembre | Agente. Ausencia de resultados, no prueba |
| Chile: el GES cubriría el monitor continuo para menores de 18 años y gestantes con diabetes tipo 1 desde el 1 de diciembre de 2025 | Páginas informativas, sin el decreto | Sin verificar |

## 4. Medición no invasiva y señales sin glucosa

| Dato | Fuente | Estado |
|---|---|---|
| Ninguna tecnología no invasiva está autorizada para decidir dosis de insulina, y ninguna publica su exactitud bajo 70 mg/dL | Barrido del 26 de noviembre sobre Raman, infrarrojo medio, radiofrecuencia e iontoforesis | Agente |
| Biolinq Shine, con microelectrodos en la dermis, recibió autorización De Novo en septiembre de 2025. Solo cubre de 70 a 400 mg/dL y excluye la diabetes tipo 1 y el uso de insulina | Resumen de decisión de la FDA, DEN240080 | Agente, que leyó el documento completo |
| Raman de 3 bandas del MIT: MARD de 11,34 % en 6 personas sanas, sin diabetes ni hipoglucemia | Bresci y cols., 2026. https://doi.org/10.1177/19322968261445056 | Agente |
| Relojes con frecuencia cardíaca y conductancia de la piel detectan la hipoglucemia con AUC de 0,76 | Lehmann y cols., 2023. https://doi.org/10.2337/dc22-2290 | Agente |
| El intervalo QT cambia unos 7 ms en la hipoglucemia nocturna, menos que la variación entre personas | *J Clin Pharmacol*, 2023. https://doi.org/10.1002/jcph.2301 | Agente |
| El EEG subcutáneo detecta el cambio con la glucosa ya en 2,0 a 3,4 mmol/L | Juhl y cols., 2010. https://doi.org/10.1016/j.diabres.2010.01.007 | Agente |
| EEG de oído para hipoglucemia: un ensayo registrado en 2017 (NCT03022058), sin resultados publicados | ClinicalTrials.gov | Agente |
| Radar sin contacto junto a la cama: 78 estudios miden respiración y pulso, ninguno lo cruza con la glucosa | Ravaioli y cols., 2026. https://doi.org/10.1109/JBHI.2026.3663452 | Agente |
| Isopreno en el aliento: sube en la hipoglucemia inducida, en 8 mujeres, sin datos durante el sueño | Neupane y cols., 2016. https://doi.org/10.2337/dc16-0461 | Agente |

## 5. Ideas y su novedad

Todas son propuestas de Claude contrastadas con el arte previo. Ninguna está decidida.

| Idea | Qué existe ya | Hueco |
|---|---|---|
| Confirmar la recuperación y no solo el despertar: si la glucosa no sube, la alarma vuelve y avisa al cuidador | Avisos a cuidadores y llamadas telefónicas. Ninguno comprueba que la persona actuó | Sí |
| Tono grave de 520 Hz más vibración bajo la almohada | Evidencia en alarmas de incendio. No se encontró su uso en alarmas de glucosa | Sí, como aplicación |
| Usar el acelerómetro también para reconocer que la persona duerme sobre el sensor | Divulgado en la memoria de una patente de Dexcom. Sin validación publicada | Parcial |
| Módulo de alarma para quien usa inyecciones, con la suspensión como añadido para quien tiene bomba | Alarmas de CGM comunes | Es un cambio de foco, no una técnica nueva |
| Registrar en cada alarma si la persona despertó, para medir lo que no se mide desde 2005 | Nada publicado | Sí, como dato |
| Medir el retraso en caídas nocturnas reales con la punción de confirmación | Patente de Abbott de 2008, que usa pares con glucosa estable | Parcial. Con un solo par el resultado es ruidoso |
| Sensor no invasivo solo para la tendencia nocturna, anclado a 1 punción y a un filtro de Kalman | Cada pieza existe por separado | Parcial. Nadie lo evaluó como alarma nocturna. Solo simulable |
| Elegir el sitio de medición con τ = V/(P·A) | Sensores en la dermis, autorizados en 2025 | No. Sirve como argumento de que el modelo explica un avance real |
| Confirmar con EEG de oído | Alarma por EEG subcutáneo de 2012 | Sí, pero dispara tarde y el sueño profundo la confunde |
| Adaptar τ con la perfusión de la piel | Nada | La fisiología conocida apunta en contra |
