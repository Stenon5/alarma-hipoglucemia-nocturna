# -*- coding: utf-8 -*-
"""Incrusta Literata y Montserrat en un .docx, para que se vea igual en un equipo que no tenga esas fuentes.
Uso: python incrustar_fuentes.py documento.docx   (lo reescribe en el mismo lugar)
Las .ttf se buscan en la carpeta DOCFINAL_FUENTES y, si no, en las fuentes del usuario y del sistema de Windows.
Las 2 familias tienen licencia SIL Open Font License, que permite incrustarlas.
Adaptado del paso de incrustar de postfont.py, del flujo de informes de laboratorio del autor."""
import os
import re
import shutil
import sys
import tempfile
import uuid
import zipfile
from xml.dom import minidom

sys.stdout.reconfigure(encoding="utf-8")
DOC = sys.argv[1]
FAMILIAS = [
    ("Literata", "roman", [("embedRegular", "Literata_400Regular.ttf"), ("embedBold", "Literata_700Bold.ttf"),
                           ("embedItalic", "Literata_400Regular_Italic.ttf"), ("embedBoldItalic", "Literata_700Bold_Italic.ttf")]),
    ("Montserrat", "swiss", [("embedRegular", "Montserrat_400Regular.ttf"), ("embedBold", "Montserrat_700Bold.ttf")]),
]
CARPETAS = [os.environ.get("DOCFINAL_FUENTES", ""),
            os.path.join(os.environ.get("LOCALAPPDATA", ""), "Microsoft", "Windows", "Fonts"),
            os.path.join(os.environ.get("WINDIR", "C:/Windows"), "Fonts")]
NS = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
      'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"')
# elementos de settings.xml que el esquema pone antes de embedTrueTypeFonts
ANTES = ("writeProtection|view|zoom|removePersonalInformation|removeDateAndTime|doNotDisplayPageBoundaries|"
         "displayBackgroundShape|printPostScriptOverText|printFractionalCharacterWidth|printFormsData")


def buscar(archivo):
    for carpeta in CARPETAS:
        ruta = os.path.join(carpeta, archivo)
        if carpeta and os.path.exists(ruta):
            return ruta
    return None


def ofuscar(datos, guid):
    """Word guarda la fuente con sus primeros 32 bytes mezclados con la clave del GUID."""
    h = guid.strip("{}").replace("-", "")
    clave = bytes(int(h[i:i + 2], 16) for i in range(30, -1, -2))
    b = bytearray(datos)
    for i in range(32):
        b[i] ^= clave[i % 16]
    return bytes(b)


def leer(ruta):
    with open(ruta, encoding="utf8") as f:
        return f.read()


def escribir(ruta, texto):
    minidom.parseString(texto.encode("utf8"))  # si el XML quedo mal formado, falla aqui y no en Word
    with open(ruta, "w", encoding="utf8") as f:
        f.write(texto)


B = tempfile.mkdtemp()
with zipfile.ZipFile(DOC) as z:
    z.extractall(B)
os.makedirs(os.path.join(B, "word", "fonts"), exist_ok=True)

tabla, rels, n, faltan = "", [], 0, []
for familia, clase, caras in FAMILIAS:
    emb = ""
    for etiqueta, archivo in caras:
        ruta = buscar(archivo)
        if not ruta:
            faltan.append(archivo)
            continue
        n += 1
        guid = "{%s}" % str(uuid.uuid4()).upper()
        with open(ruta, "rb") as f:
            datos = f.read()
        with open(os.path.join(B, "word", "fonts", f"font{n}.odttf"), "wb") as f:
            f.write(ofuscar(datos, guid))
        rels.append('<Relationship Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/font" '
                    f'Id="rIdF{n}" Target="fonts/font{n}.odttf"/>')
        emb += f'<w:{etiqueta} r:id="rIdF{n}" w:fontKey="{guid}" w:subsetted="false"/>'
    tabla += (f'<w:font w:name="{familia}"><w:charset w:val="00"/><w:family w:val="{clase}"/>'
              '<w:pitch w:val="variable"/>' + emb + "</w:font>")

escribir(os.path.join(B, "word", "fontTable.xml"),
         f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:fonts {NS}>{tabla}</w:fonts>')
escribir(os.path.join(B, "word", "_rels", "fontTable.xml.rels"),
         '<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
         + "".join(rels) + "</Relationships>")

ruta = os.path.join(B, "[Content_Types].xml")
ct = leer(ruta)
if 'Extension="odttf"' not in ct:
    ct = re.sub(r"(<Types\b[^>]*>)", r'\1<Default Extension="odttf" ContentType="application/vnd.openxmlformats-officedocument.obfuscatedFont"/>', ct, count=1)
if "fontTable.xml" not in ct:
    ct = ct.replace("</Types>", '<Override PartName="/word/fontTable.xml" ContentType='
                    '"application/vnd.openxmlformats-officedocument.wordprocessingml.fontTable+xml"/></Types>')
escribir(ruta, ct)

ruta = os.path.join(B, "word", "_rels", "document.xml.rels")
rd = leer(ruta)
if "fontTable.xml" not in rd:
    rd = rd.replace("</Relationships>", '<Relationship Id="rIdFontTable" Type="http://schemas.openxmlformats.org/officeDocument/'
                    '2006/relationships/fontTable" Target="fontTable.xml"/></Relationships>')
    escribir(ruta, rd)

# sin esta marca, Word bota las fuentes incrustadas la proxima vez que alguien guarde el archivo
ruta = os.path.join(B, "word", "settings.xml")
if os.path.exists(ruta):
    st = leer(ruta)
    if "embedTrueTypeFonts" not in st:
        m = re.search(r"<w:settings\b[^>]*>(?:\s*<w:(?:%s)\b[^>]*/>)*" % ANTES, st)
        st = st[:m.end()] + "<w:embedTrueTypeFonts/>" + st[m.end():]
        escribir(ruta, st)

tmp = DOC + ".tmp"
with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zf:
    zf.write(os.path.join(B, "[Content_Types].xml"), "[Content_Types].xml")  # va primero en el paquete
    for raiz, _, archivos in os.walk(B):
        for a in archivos:
            completa = os.path.join(raiz, a)
            rel = os.path.relpath(completa, B).replace(os.sep, "/")
            if rel != "[Content_Types].xml":
                zf.write(completa, rel)
os.replace(tmp, DOC)
shutil.rmtree(B)
print("fuentes incrustadas:", n, ("| faltan: " + ", ".join(faltan)) if faltan else "")
