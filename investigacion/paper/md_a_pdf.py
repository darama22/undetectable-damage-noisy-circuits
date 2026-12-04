"""Convierte paper_final.md en paper_final.html (conversor mínimo para el subconjunto de Markdown del paper) y, con
Microsoft Edge en modo headless, en paper_final.pdf. Sin dependencias externas. Uso: python md_a_pdf.py"""
import html, os, re, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*([^*\n]+?)\*(?![\w*])", r"<em>\1</em>", t)
    t = re.sub(r"\[(\d+(?:,\s*\d+)*)\]", r'<span class="cite">[\1]</span>', t)
    return "".join(trozo if trozo.startswith("<code>") else indices(trozo)
                   for trozo in re.split(r"(<code>.*?</code>)", t))

BASE = r"[A-Za-zα-ωΑ-Ω⟩↓↑)]"

def indices(t):
    """Subíndices y superíndices de la notación del texto (x_k, ρ_{k+1}, (1−p)^L, η^{L−k+1})."""
    t = re.sub(r"\^\{([^}]*)\}", r"<sup>\1</sup>", t)
    t = re.sub(r"\^([A-Za-zα-ω0-9]+)", r"<sup>\1</sup>", t)
    t = re.sub(r"⟩_([a-zσ]+)", r"⟩<sub>\1</sub>", t)
    for _ in range(3):  # varias pasadas para s_Xs_Ys_Z u O_kρ_k
        t = re.sub(r"(?<![A-Za-z0-9])(" + BASE + r")_\{([^}]*)\}", r"\1<sub>\2</sub>", t)
        t = re.sub(r"(?<![A-Za-z0-9])(" + BASE + r")_([a-z0-9]+|[A-Z](?![a-z]))", r"\1<sub>\2</sub>", t)
    return t

def convertir(md):
    L = md.splitlines(); out = []; i = 0
    def parrafo(buf):
        if buf:
            txt = "".join(x.strip() + ("\x00" if x.endswith("  ") else " ") for x in buf)
            out.append("<p>" + inline(txt.strip(" \x00")).replace("\x00", "<br>") + "</p>")
    buf = []; en_refs = False
    while i < len(L):
        l = L[i]
        if not l.strip():
            parrafo(buf); buf = []; i += 1; continue
        m = re.match(r"^(#{1,3}) (.*)", l)
        if m:
            parrafo(buf); buf = []
            n = len(m.group(1)); en_refs = m.group(2).strip() == "References"; out.append(f"<h{n}>{inline(m.group(2))}</h{n}>"); i += 1; continue
        if l.strip() == "---":
            parrafo(buf); buf = []; out.append("<hr>"); i += 1; continue
        m = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)", l.strip())
        if m:
            parrafo(buf); buf = []
            cap = ""
            j = i + 1
            while j < len(L) and not L[j].strip(): j += 1
            if j < len(L) and L[j].startswith("*Figure"):
                k = j; cl = []
                while k < len(L) and L[k].strip(): cl.append(L[k].strip()); k += 1
                cap = " ".join(cl).strip("*"); i = k
            else:
                i += 1
            cap = re.sub(r"^(Figure \d+)\.", r"<strong>\1.</strong>", inline(cap))
            clase = ' class="ancha"' if any(f in m.group(2) for f in ("fig1.", "fig2.", "fig5.")) else ""
            out.append(f'<figure{clase}><img src="{m.group(2)}" alt="{html.escape(m.group(1))}"><figcaption>{cap}</figcaption></figure>')
            continue
        if l.startswith(">"):
            parrafo(buf); buf = []; q = []
            while i < len(L) and L[i].startswith(">"):
                q.append(L[i][1:].strip()); i += 1
            out.append(f'<div class="lemma">{inline(" ".join(q))}</div>'); continue
        if l.startswith("|"):
            parrafo(buf); buf = []; rows = []
            while i < len(L) and L[i].startswith("|"):
                rows.append([c.strip() for c in L[i].strip().strip("|").split("|")]); i += 1
            h = "".join(f"<th>{inline(c)}</th>" for c in rows[0])
            b = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows[2:])
            out.append(f"<table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>"); continue
        m = re.match(r"^(\s*)(- |\d+\. )(.*)", l)
        if m and not buf:
            ordered = m.group(2)[0].isdigit(); items = []
            while i < len(L):
                mm = re.match(r"^(- |\d+\. )(.*)", L[i])
                if mm:
                    items.append([mm.group(2)]); i += 1
                elif L[i].startswith("  ") and L[i].strip() and items:
                    items[-1].append(L[i].strip()); i += 1
                else:
                    break
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(' '.join(it))}</li>" for it in items) + f"</{tag}>"); continue
        if en_refs and re.match(r"^\[\d+\] ", l):
            parrafo(buf); buf = []
            out.append(f'<p class="ref">{inline(l.strip())}</p>'); i += 1; continue
        buf.append(l); i += 1
    parrafo(buf)
    return "\n".join(out)

CSS = """
@page { size: A4; margin: 2.0cm 1.7cm 2.0cm 1.7cm;
        @bottom-center { content: counter(page); font-family: 'Times New Roman', Times, serif; font-size: 9pt; } }
html { -webkit-print-color-adjust: exact; }
body { font-family: 'Times New Roman', Times, serif; font-size: 10pt; line-height: 1.28; color: #000;
       text-align: justify; hyphens: auto; margin: 0; }
a { color: #000; text-decoration: none; }
/* cabecera */
.cabecera { text-align: center; margin-bottom: 1.1em; }
.cabecera h1 { font-size: 19pt; font-weight: bold; line-height: 1.2; margin: 0.2em 0 0.6em 0; }
.cabecera p { margin: 0.15em 0; text-align: center; font-size: 10.5pt; }
.cabecera p em { font-size: 9pt; }
.resumen { margin: 0 0 1.2em 0; padding: 0.7em 0 0.8em 0; border-top: 0.6pt solid #000; border-bottom: 0.6pt solid #000; }
.resumen h2 { font-size: 10pt; text-transform: uppercase; letter-spacing: .06em; border: 0; margin: 0 0 .35em 0; padding: 0; }
.resumen p { font-size: 10pt; margin: 0 0 .4em 0; text-indent: 0; }
/* cuerpo en dos columnas */
.cols { column-count: 2; column-gap: 0.65cm; column-fill: auto; }
h2 { font-size: 11pt; font-weight: bold; margin: 1.1em 0 .4em 0; break-after: avoid; }
.cols > h2:first-child { margin-top: 0; }
h2.ancho { column-span: all; }
h3 { font-size: 10pt; font-weight: bold; font-style: italic; margin: .9em 0 .3em 0; break-after: avoid; }
p { margin: 0; orphans: 2; widows: 2; }
p + p, .lemma + p, ul + p, ol + p, table + p, figure + p { text-indent: 1.2em; }
h2 + p, h3 + p { text-indent: 0; }
hr { display: none; }
code { font-family: 'Courier New', monospace; font-size: 9pt; }
strong { font-weight: bold; }
.lemma { margin: .55em 0; padding: 0 .4em; font-style: italic; }
.lemma strong { font-style: normal; }
figure { margin: .9em 0; text-align: center; break-inside: avoid; }
figure.ancha { column-span: all; margin: 1em 0 1.1em 0; }
figure img { max-width: 100%; }
figure.ancha img { max-width: 88%; max-height: 8.5cm; }
figcaption { font-size: 8.5pt; text-align: justify; margin-top: .35em; line-height: 1.22; }
table { column-span: all; border-collapse: collapse; width: 100%; font-size: 8.2pt; margin: .9em 0;
        border-top: 1pt solid #000; border-bottom: 1pt solid #000; }
th, td { padding: 2px 5px; vertical-align: top; text-align: left; border: 0; }
thead th { border-bottom: 0.6pt solid #000; font-weight: bold; }
ul, ol { margin: .35em 0 .35em 1.1em; padding-left: .5em; }
li { margin: .15em 0; }
.ref { font-size: 8.5pt; margin: .1em 0; padding-left: 1.8em; text-indent: -1.8em; text-align: left; line-height: 1.2; }
.cite { white-space: nowrap; }
"""

def main():
    md = open(os.path.join(AQUI, "paper_final.md"), encoding="utf-8").read()
    titulo = md.splitlines()[0].lstrip("# ").strip()
    cuerpo = convertir(md)
    i_res = cuerpo.index("<h2>Abstract</h2>"); i_int = cuerpo.index("<h2>1. Introduction</h2>")
    cuerpo = ('<div class="cabecera">' + cuerpo[:i_res] + '</div><div class="resumen">' + cuerpo[i_res:i_int]
              + '</div><div class="cols">' + cuerpo[i_int:] + '</div>')
    cuerpo = cuerpo.replace("<h2>Appendix B.", '<h2 class="ancho">Appendix B.')
    doc = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(titulo)}</title><style>{CSS}</style></head><body>{cuerpo}</body></html>'
    ruta_html = os.path.join(AQUI, "paper_final.html")
    open(ruta_html, "w", encoding="utf-8").write(doc)
    edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    pdf = os.path.join(AQUI, "paper_final.pdf")
    url = "file:///" + ruta_html.replace("\\", "/")
    subprocess.run([edge, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", url],
                   check=True, timeout=120, capture_output=True)
    print("ok", os.path.getsize(pdf), "bytes")

if __name__ == "__main__":
    main()
