#!/usr/bin/env python3
"""Comprobador de la entrega del ejercicio 5 (opcional). Solo usa la biblioteca estándar de Python 3: no instala nada.

Uso:  python3 herramientas/comprobar-entrega.py .

Comprueba lo MECÁNICO: bloques, enlaces, anclas, imágenes, diagramas Mermaid, ficheros grandes, secretos y restos de la plantilla.
NO comprueba que el contenido sea correcto ni que los diagramas se vean bien en GitHub: eso lo miras tú."""
import re, sys
from pathlib import Path

R = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
fallos, avisos = [], []
leer = lambda p: Path(p).read_text(encoding="utf-8", errors="replace")

def slug(t):
    t = re.sub(r"[`*_]", "", t.strip().lower()); t = re.sub(r"[^\w\s-]", "", t, flags=re.U); return re.sub(r"\s", "-", t)

# 1. Bloques y ficheros imprescindibles
for carpeta in ("1-sota", "2-analisis", "3-informe", "4-verificacion"):
    if not (R / carpeta).is_dir(): fallos.append(f"Falta la carpeta del bloque: {carpeta}/")
for f in ("README.md", "3-informe/informe.md", "1-sota/README.md", "2-analisis/README.md", "4-verificacion/README.md",
          "4-verificacion/comprobaciones.md", "4-verificacion/contraste-ine.md", "4-verificacion/fuentes.md", "ia/declaracion-ia.md"):
    if not (R / f).exists(): fallos.append(f"Falta el fichero: {f}")
if not list((R / "1-sota" / "casos").glob("*.md")) or all(p.name.startswith("_") for p in (R / "1-sota" / "casos").glob("*.md")):
    fallos.append("No hay fichas de casos en 1-sota/casos/ (copia _plantilla-caso.md y rellénala)")
if not list((R / "excel").glob("*.xls*")): avisos.append("No hay ningún libro de Excel en excel/")
if len(list((R / "datos" / "originales").glob("*"))) < 5: avisos.append("Hay menos de 5 ficheros en datos/originales/ (¿falta alguna tabla del INE?)")

# 2. Enlaces, imágenes y anclas
mds = [p for p in R.rglob("*.md") if ".git" not in p.parts]
for p in mds:
    txt = leer(p); rel = p.relative_to(R)
    for l in set(re.findall(r"!?\[[^\]]*\]\(([^)\s]+)\)", txt)):
        if l.startswith(("http", "mailto", "#")) and not l.startswith("#"): continue
        f, _, a = l.partition("#"); dest = (p.parent / f) if f else p
        if not dest.exists(): fallos.append(f"Enlace o imagen rota en {rel}: {l}"); continue
        if a and dest.suffix == ".md":
            anclas = {slug(h) for h in re.findall(r"^#{1,6}\s+(.+)$", leer(dest), re.M)}
            if a not in anclas: fallos.append(f"Ancla que no existe en {rel}: {l}")

# 3. Informe: índice y diagramas Mermaid
inf = R / "3-informe" / "informe.md"
if inf.exists():
    t = leer(inf)
    if "## Índice" not in t: fallos.append("El informe no tiene el apartado «## Índice»")
    elif len(re.findall(r"^\d+\.\s+\[", t.split("## Índice", 1)[1].split("\n## ", 1)[0], re.M)) < 6: fallos.append("El índice del informe tiene pocos enlaces (revísalo)")
    n = len(re.findall(r"^```mermaid", t, re.M))
    if n < 3: fallos.append(f"El informe tiene {n} diagramas Mermaid (hacen falta al menos 3)")
    if not list((R / "3-informe" / "img").glob("*.png")): avisos.append("No hay gráficos PNG en 3-informe/img/")
for carpeta in ("1-sota", "2-analisis", "4-verificacion"):
    r = R / carpeta / "README.md"
    if r.exists() and not re.search(r"^```mermaid", leer(r), re.M): fallos.append(f"{carpeta}/README.md no tiene ningún diagrama Mermaid")
for p in mds:
    for bloque in re.findall(r"^```mermaid\n(.*?)^```", leer(p), re.M | re.S):
        if not bloque.strip().split("\n")[0].split()[0] in ("flowchart", "graph", "mindmap", "pie", "timeline", "gantt", "sequenceDiagram", "erDiagram", "gitGraph", "classDiagram", "stateDiagram-v2", "journey"):
            avisos.append(f"{p.relative_to(R)}: tipo de diagrama Mermaid poco habitual (¿se verá en GitHub?): {bloque.strip().split(chr(10))[0]}")

# 4. Ficheros grandes y secretos
for p in R.rglob("*"):
    if p.is_file() and ".git" not in p.parts:
        if p.stat().st_size > 10 * 1024 * 1024: fallos.append(f"Fichero de más de 10 MB: {p.relative_to(R)}")
        if p.name == ".env" or p.suffix in (".pem", ".key") or p.name.startswith("~$"): fallos.append(f"Fichero que no debe subirse: {p.relative_to(R)}")

# 5. Restos de la plantilla (solo aviso: puede que hayas dejado una frase en cursiva a propósito)
marcas = ["_tu nombre_", "**Obligatorio:**", "_Explica los pasos y las decisiones._", "_Una frase._", "_Cuatro o cinco líneas._", "_Título-conclusión",
          "_De tres a cinco líneas", "_Copia este fichero", "_Una o dos páginas", "_Concepto, producto, público, ubicación"]
for p in mds:
    t = leer(p)
    for m in marcas:
        if m in t: avisos.append(f"Resto de la plantilla en {p.relative_to(R)}: «{m}»"); break
    if re.search(r"^\|(\s*\|){3,}\s*$", t, re.M): avisos.append(f"Tabla con filas vacías en {p.relative_to(R)}")

print(f"{len(mds)} ficheros .md revisados · {len(fallos)} fallo(s) · {len(avisos)} aviso(s)")
for f in fallos: print("  FALLO:", f)
for a in avisos[:25]: print("  AVISO:", a)
print("\n" + ("TODO OK (revisa los avisos, si los hay)" if not fallos else "Corrige los fallos antes de entregar."))
sys.exit(1 if fallos else 0)
