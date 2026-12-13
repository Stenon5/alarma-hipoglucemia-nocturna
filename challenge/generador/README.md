# Generador del documento final y la diapositiva

Genera `../02-documento-final.docx` a partir de `../02-documento-final.md`, sección «Versión final», y la diapositiva `../03-pitch-diapositiva.png` y `.pdf` a partir de `diapositiva.html`. El texto se cambia solo en el markdown y el Word se vuelve a generar.

Estilo de los informes de laboratorio: Literata en el cuerpo, Montserrat en los títulos y el azul 004E9A.

## Regenerar

Desde esta carpeta (`challenge/generador/`):

```bash
npm install                                                # instala docx (una sola vez)
DOCFINAL_SALIDA=../02-documento-final.docx node documento_final.js   # escribe el Word e incrusta las fuentes
pwsh -File exportar_pdf.ps1 ../02-documento-final.docx      # exporta el PDF con Word
pwsh -File exportar_diapositiva.ps1                         # exporta la diapositiva a PNG y PDF con Edge
```

## Notas

- `documento_final.js` llama al final a `incrustar_fuentes.py`, que mete Literata y Montserrat dentro del docx. Necesita las fuentes instaladas o la variable `DOCFINAL_FUENTES` con su carpeta.
- `exportar_pdf.ps1` abre una instancia propia de Word y cierra solo su documento. Necesita Word en Windows.
- Si el docx está abierto en Word, `node` no puede reemplazarlo: escribe en otra carpeta.
- `node_modules/` no se sube al repositorio.
