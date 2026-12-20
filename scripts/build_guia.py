#!/usr/bin/env python3
"""Gera entrega/Mes-no-Controle-guia.pdf (reportlab) a partir do README.md e de conteudo/*.md."""
import re
import glob
from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak, Table,
                                TableStyle, KeepTogether, NextPageTemplate, HRFlowable)
from reportlab.platypus.tableofcontents import TableOfContents

PROD = Path("/home/user/digital-business/workspace/products/mes-no-controle")
OUT = PROD / "entrega" / "Mes-no-Controle-guia.pdf"
PETROL, CREAM, GREEN, AMBER = "#0F3D3E", "#F7F3E9", "#3DDC97", "#FFC857"
FOOTER = "Vitrin3 Inteligente · Não é recomendação de investimento"

FD = "/usr/share/fonts/truetype/crosextra/"
for n, fn in (("Carlito", "Regular"), ("Carlito-Bold", "Bold"), ("Carlito-Italic", "Italic"),
              ("Carlito-BoldItalic", "BoldItalic")):
    pdfmetrics.registerFont(TTFont(n, f"{FD}Carlito-{fn}.ttf"))
pdfmetrics.registerFont(TTFont("DejaVu", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFontFamily("Carlito", normal="Carlito", bold="Carlito-Bold", italic="Carlito-Italic",
                              boldItalic="Carlito-BoldItalic")

BASE = dict(fontName="Carlito", fontSize=11.5, leading=16.5, textColor=HexColor("#1E2A2B"))
S = {
    "body": ParagraphStyle("body", spaceAfter=6, **BASE),
    "h1": ParagraphStyle("h1", fontName="Carlito-Bold", fontSize=26, leading=30, textColor=HexColor(PETROL),
                         spaceAfter=4),
    "h2": ParagraphStyle("h2", fontName="Carlito-Bold", fontSize=16, leading=20, textColor=HexColor(PETROL),
                         spaceBefore=14, spaceAfter=6),
    "h3": ParagraphStyle("h3", fontName="Carlito-Bold", fontSize=13, leading=17, textColor=HexColor(PETROL),
                         spaceBefore=10, spaceAfter=4),
    "li": ParagraphStyle("li", leftIndent=16, bulletIndent=4, spaceAfter=3, **BASE),
    "quote": ParagraphStyle("quote", fontName="Carlito", fontSize=11, leading=15.5, textColor=HexColor("#33403F"),
                            spaceAfter=4),
    "cell": ParagraphStyle("cell", fontName="Carlito", fontSize=10, leading=13, textColor=HexColor("#1E2A2B")),
    "cellh": ParagraphStyle("cellh", fontName="Carlito-Bold", fontSize=10, leading=13, textColor=HexColor(CREAM)),
    "toc1": ParagraphStyle("toc1", fontName="Carlito-Bold", fontSize=12.5, leading=22, textColor=HexColor(PETROL)),
    "toc2": ParagraphStyle("toc2", fontName="Carlito", fontSize=10.5, leading=15, leftIndent=14,
                           textColor=HexColor("#33403F")),
}


def inline(t):
    t = escape(t)
    t = re.sub(r"`([^`]+)`", r'<font name="Carlito-Bold" color="#0F3D3E">\1</font>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", t)
    return t


class Guia(BaseDocTemplate):
    def afterFlowable(self, fl):
        lvl = getattr(fl, "_toc", None)
        if lvl is not None:
            key = f"h{lvl}-{self.seq.nextf('toc')}"
            self.canv.bookmarkPage(key)
            self.notify("TOCEntry", (lvl, fl.getPlainText(), self.page, key))


class H(Paragraph):
    pass


def heading(text, style, lvl=None):
    p = H(inline(text), S[style])
    if lvl is not None:
        p._toc = lvl - 1
    return p


def box(flows, bg, bar):
    t = Table([[flows]], colWidths=[A4[0] - 50 * mm])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), HexColor(bg)),
                           ("LINEBEFORE", (0, 0), (0, -1), 3, HexColor(bar)),
                           ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                           ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
    return [Spacer(1, 3), t, Spacer(1, 6)]


def make_table(rows):
    w = A4[0] - 50 * mm
    n = len(rows[0])
    if n == 3:
        cw = [0.2 * w, 0.45 * w, 0.35 * w] if "Pergunta" not in rows[0][1] else [0.18 * w, 0.52 * w, 0.30 * w]
        if rows[0][0] == "Módulo":
            cw = [0.12 * w, 0.58 * w, 0.30 * w]
    else:
        cw = [w / n] * n
    data = [[Paragraph(inline(c), S["cellh" if i == 0 else "cell"]) for c in r] for i, r in enumerate(rows)]
    t = Table(data, colWidths=cw, repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), HexColor(PETROL)),
                           ("ROWBACKGROUNDS", (0, 1), (-1, -1), [HexColor("#FFFFFF"), HexColor("#F2F5F4")]),
                           ("GRID", (0, 0), (-1, -1), 0.4, HexColor("#C9D3D2")), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
    return [t, Spacer(1, 8)]


def md_to_flow(md, base_level=1, skip_h1=False):
    """Converte o subconjunto de Markdown usado nos arquivos. Retorna lista de flowables."""
    out, lines, i = [], md.splitlines(), 0
    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if not s:
            i += 1
        elif s == "---":
            out.append(HRFlowable(width="100%", color=HexColor("#C9D3D2"), spaceBefore=4, spaceAfter=6))
            i += 1
        elif s.startswith("#"):
            m = re.match(r"(#+)\s+(.*)", s)
            lvl, txt = len(m.group(1)), m.group(2)
            if lvl == 1:
                if not skip_h1:
                    out.append(heading(txt, "h1", 1))
            elif lvl == 2:
                out.append(heading(txt, "h2", 2 if base_level == 1 else None))
            else:
                out.append(heading(txt, "h3"))
            i += 1
        elif s.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            out += make_table(rows)
        elif s.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip().lstrip(">").strip())
                i += 1
            paras = [p for p in "\n".join(buf).split("\n\n") if p.strip()]
            fl = [Paragraph(inline(" ".join(p.split("\n"))), S["quote"]) for p in paras]
            aviso = buf[0].lower().lstrip("*").startswith(("aviso", "este material", "importante"))
            out += box(fl, "#FFF3D6" if aviso else "#E9F9F1", AMBER if aviso else GREEN)
        elif re.match(r"(- |\* |\d+\. )", s):
            items = []
            while i < len(lines) and re.match(r"\s*(- |\* |\d+\. )", lines[i]):
                items.append(lines[i].strip())
                i += 1
            for it in items:
                m = re.match(r"- \[( |x)\] (.*)", it)
                if m:
                    mark, txt = "\u2610", m.group(2)
                elif it[0] in "-*":
                    mark, txt = "&bull;", it[2:]
                else:
                    mark, txt = re.match(r"(\d+)\.", it).group(1) + ".", re.sub(r"^\d+\.\s*", "", it)
                st = S["li"]
                out.append(Paragraph(f'<font color="{PETROL}" name="{"DejaVu" if mark == chr(0x2610) else "Carlito-Bold"}">{mark}</font>&nbsp;{inline(txt)}',
                                     ParagraphStyle("l", parent=st, leftIndent=22, firstLineIndent=-16)))
            out.append(Spacer(1, 4))
        else:
            buf = []
            while i < len(lines) and lines[i].strip() and not re.match(r"\s*(#|\||>|- |\* |\d+\. |---)", lines[i]):
                buf.append(lines[i].strip())
                i += 1
            out.append(Paragraph(inline(" ".join(buf)), S["body"]))
    return out


def section(md, name):
    m = re.search(rf"^## {re.escape(name)}\n(.*?)(?=^## |\Z)", md, re.S | re.M)
    return m.group(1).strip()


def on_page(c, d):
    c.saveState()
    c.setStrokeColor(HexColor(GREEN))
    c.setLineWidth(1.2)
    c.line(25 * mm, 17 * mm, A4[0] - 25 * mm, 17 * mm)
    c.setFont("Carlito", 9)
    c.setFillColor(HexColor("#4A5A5A"))
    c.drawString(25 * mm, 11.5 * mm, FOOTER)
    c.drawRightString(A4[0] - 25 * mm, 11.5 * mm, f"{d.page}")
    c.restoreState()


def on_cover(c, d):
    W, Hh = A4
    c.saveState()
    c.setFillColor(HexColor(PETROL))
    c.rect(0, 0, W, Hh, stroke=0, fill=1)
    c.setFillColor(HexColor(GREEN))
    c.rect(0, Hh * 0.42, W, 5, stroke=0, fill=1)
    c.setFillColor(HexColor(CREAM))
    c.setFont("Carlito-Bold", 54)
    c.drawString(25 * mm, Hh * 0.62, "Mês no Controle")
    c.setFont("Carlito", 19)
    c.setFillColor(HexColor(CREAM))
    c.drawString(25 * mm, Hh * 0.62 - 30, "Planilha + guia para organizar o mês, passo a passo")
    c.setFillColor(HexColor(GREEN))
    c.setFont("Carlito-Bold", 13)
    c.drawString(25 * mm, Hh * 0.42 - 28, "Vitrin3 Inteligente")
    c.setFillColor(HexColor(CREAM))
    c.setFont("Carlito", 9.5)
    c.drawString(25 * mm, 14 * mm, FOOTER)
    c.restoreState()


def build():
    readme = (PROD / "README.md").read_text(encoding="utf-8")
    pub = section(readme, "Público").split("\n\n")[0]
    dor = section(readme, "Dor que o kit resolve")
    transf = section(readme, "Transformação realista")
    sumario = section(readme, "Sumário").split("\n\nAlinhamento")[0]
    aviso = section(readme, "Aviso legal (para PDF, página de vendas e planilha)")

    doc = Guia(str(OUT), pagesize=A4, title="Mês no Controle", author="Vitrin3 Inteligente",
               subject="Planilha + guia para organizar o mês, passo a passo",
               leftMargin=25 * mm, rightMargin=25 * mm, topMargin=22 * mm, bottomMargin=24 * mm)
    fr = Frame(25 * mm, 24 * mm, A4[0] - 50 * mm, A4[1] - 46 * mm, id="f", leftPadding=0, rightPadding=0,
               topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate("cover", [Frame(0, 0, 1, 1)], onPage=on_cover),
                          PageTemplate("main", [fr], onPage=on_page)])
    toc = TableOfContents()
    toc.levelStyles = [S["toc1"], S["toc2"]]
    toc.dotsMinLevel = 0

    st = [NextPageTemplate("main"), PageBreak()]
    st += [heading("Sumário", "h1"), Spacer(1, 8), toc, PageBreak()]
    st += [heading("Apresentação", "h1", 1), heading("Para quem é este kit", "h2", 2)]
    st += md_to_flow(pub)
    st += [heading("O que o kit resolve", "h2", 2)] + md_to_flow(dor)
    st += [heading("O que você terá ao final do primeiro mês", "h2", 2)] + md_to_flow(transf)
    st += [PageBreak(), heading("Como usar este kit", "h1", 1)]
    st += md_to_flow("O guia tem 7 módulos, e cada um corresponde a uma aba da planilha **Mes-no-Controle-planilha.xlsx**. "
                     "Siga os módulos em ordem: leia o módulo, abra a aba indicada e preencha. Os campos em amarelo "
                     "são seus; os cinzas a planilha calcula. A aba \"Exemplo Preenchido\" mostra dados fictícios "
                     "para você ver como fica.")
    st += md_to_flow(sumario)
    for f in sorted(glob.glob(str(PROD / "conteudo" / "*.md"))):
        md = Path(f).read_text(encoding="utf-8")
        st.append(PageBreak())
        st += md_to_flow(md)
    st += [PageBreak(), heading("Aviso legal", "h1", 1)]
    st += box([Paragraph(inline(aviso.lstrip("> ").replace("\n> ", " ")), S["quote"])], "#FFF3D6", AMBER)
    doc.multiBuild(st)


if __name__ == "__main__":
    build()
    print(OUT)
