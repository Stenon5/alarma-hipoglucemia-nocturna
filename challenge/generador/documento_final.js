// Documento final del Challenge: cuerpo y referencias en una sola pagina. El texto se lee de ../02-documento-final.md, seccion "Versión final".
// Uso: DOCFINAL_SALIDA=<ruta del docx> node documento_final.js
// Estilo: el de los informes de laboratorio del autor, en version liviana. Cuerpo en Literata 9,5 pt, titulos de seccion en Montserrat,
// azul 004E9A y texto 16223D. Al final llama a incrustar_fuentes.py, que mete las fuentes dentro del docx para que se vea igual en un equipo que no las tenga.
// Ajustes por variable de entorno (todos opcionales): DOCFINAL_CUERPO (medios puntos, 19 = 9,5 pt), DOCFINAL_TABLA (18 = 9 pt),
// DOCFINAL_REF (18 = 9 pt), DOCFINAL_ESP (factor de espaciado, 0,5), DOCFINAL_LINEA (interlineado exacto en twips, 230 = 11,5 pt),
// DOCFINAL_MARGEN (twips, 850 = 1,5 cm), DOCFINAL_SALTO (titulo que abre la segunda pagina) y DOCFINAL_FUENTES (carpeta de los .ttf).
const path = require("path");
const fs = require("fs");
const { execFileSync } = require("child_process");
const {
  Document, Packer, Paragraph, TextRun, AlignmentType, LevelFormat, BorderStyle, LineRuleType,
  Table, TableRow, TableCell, WidthType, ShadingType,
} = require("docx");

const SALIDA_ARG = process.argv[2] || process.env.DOCFINAL_SALIDA;
if (!SALIDA_ARG) { console.error("Falta DOCFINAL_SALIDA con la ruta del docx."); process.exit(1); }
const SALIDA = path.resolve(SALIDA_ARG);
const num = (k, d) => Number(process.env[k] || d);
const C = num("DOCFINAL_CUERPO", 19);
const CT = num("DOCFINAL_TABLA", 18);
const REF = num("DOCFINAL_REF", 18);
const ESP = num("DOCFINAL_ESP", 0.5);
const LINEA = num("DOCFINAL_LINEA", 230);
const MARGEN = num("DOCFINAL_MARGEN", 850);
const MARGEN_V = num("DOCFINAL_MARGEN_V", MARGEN);
const F = "Literata", FT = "Montserrat"; // cuerpo y titulos de seccion
const AZUL = "004E9A", GRIS = "5F7196", TEXTO = "16223D"; // colores de los informes de laboratorio
const SALTO = process.env.DOCFINAL_SALTO || ""; // titulo que abre una segunda pagina. Vacio: todo en una pagina, como pidio la profesora
const RENGLON = { line: LINEA, lineRule: LineRuleType.EXACT }; // Literata trae mucho aire propio: el renglon se fija

const t = (text, o = {}) => new TextRun({ text, font: F, size: C, color: TEXTO, ...o });
// Mini marcado del .md: **negrita** y *cursiva*
function rich(str, base = {}) {
  const runs = []; let bold = false, ital = false, buf = "";
  const flush = () => { if (buf) { runs.push(t(buf, { ...base, ...(bold ? { bold: true } : {}), ...(ital ? { italics: true } : {}) })); buf = ""; } };
  for (let i = 0; i < str.length; i++) {
    if (str.startsWith("**", i)) { flush(); bold = !bold; i++; }
    else if (str[i] === "*") { flush(); ital = !ital; }
    else buf += str[i];
  }
  flush();
  return runs;
}

// ---- Lectura del .md
const md = fs.readFileSync(path.join(__dirname, "..", "02-documento-final.md"), "utf8").replace(/\r\n/g, "\n");
const ini = md.indexOf("## Versión final");
const lineas = md.slice(ini).split("\n").slice(1);
const bloques = []; // {tipo, texto}
let tabla = null;
for (const l of lineas) {
  if (l.startsWith("|")) {
    const celdas = l.split("|").slice(1, -1).map((x) => x.trim());
    if (celdas.every((c) => /^-+$/.test(c))) continue;
    (tabla = tabla || { tipo: "tabla", filas: [] }).filas.push(celdas);
    continue;
  }
  if (tabla) { bloques.push(tabla); tabla = null; }
  if (!l.trim()) continue;
  if (l.startsWith("### ")) bloques.push({ tipo: "titulo", texto: l.slice(4) });
  else if (l.startsWith("- ")) bloques.push({ tipo: "vineta", texto: l.slice(2) });
  else bloques.push({ tipo: "parrafo", texto: l });
}
if (tabla) bloques.push(tabla);

const par = (children, o = {}) => new Paragraph({ children, spacing: { after: Math.round(70 * ESP), ...RENGLON }, alignment: AlignmentType.JUSTIFIED, ...o });
// Titulo de seccion: Montserrat negrita en mayusculas, con las letras algo separadas, como los rotulos de los informes
const titulo = (text, salto = false) => new Paragraph({ keepNext: true, pageBreakBefore: salto, spacing: { before: Math.round(110 * ESP), after: Math.round(50 * ESP) },
  children: [t(text, { font: FT, bold: true, allCaps: true, characterSpacing: 14, color: AZUL, size: C - 3 })] });
const vineta = (children) => new Paragraph({ numbering: { reference: "vinetas", level: 0 }, spacing: { after: Math.round(50 * ESP), ...RENGLON }, alignment: AlignmentType.JUSTIFIED, children });
const ref = (children) => new Paragraph({ spacing: { after: 40, line: num("DOCFINAL_REF_LINEA", 205), lineRule: LineRuleType.EXACT }, indent: { left: 300, hanging: 300 }, alignment: AlignmentType.LEFT, children });

const ANCHO = 12240 - 2 * MARGEN;
const COLS = [600, 1700, ANCHO - 2300];
const celda = (texto, ancho, o = {}, fondo) => new TableCell({
  width: { size: ancho, type: WidthType.DXA },
  shading: fondo ? { type: ShadingType.CLEAR, color: "auto", fill: fondo } : undefined,
  margins: { top: Math.round(30 * ESP), bottom: Math.round(30 * ESP), left: 80, right: 80 },
  children: [new Paragraph({ spacing: { after: 0, ...RENGLON }, children: [t(texto, { size: CT, ...o })] })],
});
const construirTabla = (filas) => new Table({ width: { size: ANCHO, type: WidthType.DXA }, columnWidths: COLS,
  rows: filas.map((f, i) => new TableRow({ tableHeader: i === 0, children: f.map((x, j) =>
    i === 0 ? celda(x, COLS[j], { bold: true, color: AZUL }, "F5F8FC")
      : celda(x, COLS[j], j === 1 ? { bold: true, color: AZUL } : {}, j === 1 ? "F5F8FC" : undefined)) })) });

// ---- Construccion
const hijos = [];
let enRefs = false;
for (const b of bloques) {
  if (b.tipo === "parrafo" && b.texto.startsWith("**Encabezado.**") && hijos.length === 0) {
    const cuerpo = b.texto.replace("**Encabezado.** ", "");
    const iFis = cuerpo.indexOf(". Fisiología");
    const iInt = cuerpo.indexOf(" Integrantes: ");
    const tit = cuerpo.slice(0, iFis);
    const l2 = cuerpo.slice(iFis + 2, iInt).replace(/\.$/, "");
    const l3 = cuerpo.slice(iInt + 1).replace(/\.$/, "");
    hijos.push(
      new Paragraph({ spacing: { after: 30 }, children: [t(tit, { bold: true, size: C + 8, color: AZUL })] }),
      new Paragraph({ spacing: { after: 0 }, children: [t(l2, { size: C - 3, color: GRIS })] }),
      new Paragraph({ spacing: { after: Math.round(110 * ESP) }, border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: AZUL, space: 4 } },
        children: [t(l3, { size: C - 3, color: GRIS })] }),
    );
  } else if (b.tipo === "parrafo" && hijos.length === 0) continue; // texto previo al encabezado (nota de fuente)
  else if (b.tipo === "titulo") { enRefs = b.texto === "Referencias"; hijos.push(titulo(b.texto, SALTO !== "" && b.texto.startsWith(SALTO))); } // la segunda pagina parte en este titulo
  else if (b.tipo === "vineta") hijos.push(vineta(rich(b.texto)));
  else if (b.tipo === "tabla") hijos.push(construirTabla(b.filas), new Paragraph({ spacing: { after: 0, line: 60 }, children: [] }));
  else if (b.tipo === "parrafo") hijos.push(enRefs ? ref(rich(b.texto, { size: REF })) : par(rich(b.texto)));
}

const doc = new Document({
  creator: "Eddie Andrés Ríos Elgueta",
  title: "Challenge de Ingeniería Biomédica · Documento final",
  styles: { default: { document: { run: { font: F, size: C, color: TEXTO } } } },
  numbering: { config: [{ reference: "vinetas", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT,
    style: { paragraph: { indent: { left: 280, hanging: 200 } } } }] }] },
  sections: [{ properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: MARGEN_V, bottom: MARGEN_V, left: MARGEN, right: MARGEN } } }, children: hijos }],
});
Packer.toBuffer(doc).then((buf) => {
  fs.writeFileSync(SALIDA, buf);
  try { // las fuentes van dentro del archivo, para quien no tenga Literata ni Montserrat
    process.stdout.write(execFileSync("python", [path.join(__dirname, "incrustar_fuentes.py"), SALIDA], { encoding: "utf8" }));
  } catch (e) {
    console.error("No se pudieron incrustar las fuentes:", e.message);
  }
  console.log("escrito", SALIDA);
});
