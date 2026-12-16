"""Monta os arquivos de entrega do Kit Negocie Sem Golpe.

Uso: python scripts/build_kit.py [--autor "Nome"] [--email suporte@...] [--ano 2026]

Gera em workspace/products/kit-negociacao-dividas/entrega/:
  - Kit-Negocie-Sem-Golpe-Guia.pdf       (a partir de guia.md)
  - Simulador-de-Proposta.xlsx           (5 abas, fórmulas, validações, exemplo)
  - Bonus-Contas-em-Dia.xlsx             (aba Mês, fórmulas, exemplo)
Os .xlsx abrem no Google Sheets (Arquivo > Importar) com as fórmulas traduzidas.
Sem --autor/--email, os campos {{...}} ficam visíveis (rascunho).
"""
import argparse
import re
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (KeepTogether, ListFlowable, ListItem, PageBreak, Paragraph,
                                Preformatted, SimpleDocTemplate, Spacer, Table, TableStyle)

ROOT = Path(__file__).resolve().parents[1]
KIT = ROOT / "workspace" / "products" / "kit-negociacao-dividas"
OUT = KIT / "entrega"
VERDE, MENTA, CREME, DOURADO = "#0F3D3E", "#3DDC97", "#F7F3E9", "#FFC857"

# ---------------------------------------------------------------- PDF
F = "C:/Windows/Fonts/"
pdfmetrics.registerFont(TTFont("UI", F + "segoeui.ttf"))
pdfmetrics.registerFont(TTFont("UI-B", F + "segoeuib.ttf"))
pdfmetrics.registerFont(TTFont("UI-I", F + "segoeuii.ttf"))
pdfmetrics.registerFont(TTFont("UI-BL", F + "seguibl.ttf"))
pdfmetrics.registerFont(TTFont("Mono", F + "consola.ttf"))
pdfmetrics.registerFont(TTFont("Sym", F + "seguisym.ttf"))
from reportlab.pdfbase.pdfmetrics import registerFontFamily  # noqa: E402
registerFontFamily("UI", normal="UI", bold="UI-B", italic="UI-I", boldItalic="UI-B")

ST = {
    "body": ParagraphStyle("body", fontName="UI", fontSize=10.5, leading=15, spaceAfter=6),
    "h1": ParagraphStyle("h1", fontName="UI-BL", fontSize=26, leading=32, textColor=VERDE, spaceAfter=10),
    "h2": ParagraphStyle("h2", fontName="UI-BL", fontSize=16, leading=21, textColor=VERDE, spaceBefore=10, spaceAfter=8),
    "h3": ParagraphStyle("h3", fontName="UI-B", fontSize=12.5, leading=17, textColor=VERDE, spaceBefore=8, spaceAfter=4),
    "quote": ParagraphStyle("quote", fontName="UI", fontSize=10, leading=14.5, leftIndent=8, rightIndent=8,
                            backColor=CREME, borderPadding=8, spaceBefore=4, spaceAfter=10),
    "cell": ParagraphStyle("cell", fontName="UI", fontSize=8.5, leading=11),
    "cellh": ParagraphStyle("cellh", fontName="UI-B", fontSize=8.5, leading=11, textColor="white"),
    "cover": ParagraphStyle("cover", fontName="UI-BL", fontSize=40, leading=46, textColor=CREME, alignment=TA_CENTER),
    "coversub": ParagraphStyle("coversub", fontName="UI-B", fontSize=15, leading=21, textColor=MENTA, alignment=TA_CENTER),
}


def inline(t):
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<i>\1</i>", t)
    t = re.sub(r"`(.+?)`", r'<font name="Mono">\1</font>', t)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<link href="\2" color="#0F6B5C">\1</link>', t)
    t = re.sub(r"(?<![\"=>])(https?://[^\s<)]+)", r'<link href="\1" color="#0F6B5C">\1</link>', t)
    return t


def md_to_flow(md):
    lines, flow, i = md.split("\n"), [], 0
    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if not s or s == "---":
            i += 1
            continue
        if s.startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith("```"):
                j += 1
            flow.append(Preformatted("\n".join(lines[i + 1:j]), ParagraphStyle("pre", fontName="Mono", fontSize=8.5,
                                     leading=11, backColor=CREME, borderPadding=6, spaceAfter=8)))
            i = j + 1
            continue
        m = re.match(r"(#{1,3}) (.+)", s)
        if m:
            lvl = len(m.group(1))
            if lvl == 2 and flow:
                flow.append(PageBreak())
            flow.append(Paragraph(inline(m.group(2)), ST[f"h{lvl}"]))
            i += 1
            continue
        if s.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                r = lines[i].strip()
                if not re.match(r"^\|[\s\-:|]+\|$", r):
                    rows.append([c.strip() for c in r.strip("|").split("|")])
                i += 1
            data = [[Paragraph(inline(c), ST["cellh" if k == 0 else "cell"]) for c in row] for k, row in enumerate(rows)]
            t = Table(data, repeatRows=1, hAlign="LEFT", colWidths=[17 * cm / len(rows[0])] * len(rows[0]))
            t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), VERDE),
                                   ("ROWBACKGROUNDS", (0, 1), (-1, -1), ["white", CREME]),
                                   ("GRID", (0, 0), (-1, -1), 0.4, "#C9C3B5"),
                                   ("VALIGN", (0, 0), (-1, -1), "TOP"),
                                   ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
            flow += [t, Spacer(1, 8)]
            continue
        if s.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip()[1:].strip())
                i += 1
            html = "<br/>".join(inline(b) for b in buf)
            flow.append(KeepTogether(Paragraph(html, ST["quote"])))
            continue
        if re.match(r"(- |\d+\. )", s):
            items, numbered = [], bool(re.match(r"\d+\. ", s))
            while i < len(lines) and re.match(r"\s*(- |\d+\. )", lines[i]):
                txt = re.sub(r"^\s*(- |\d+\. )", "", lines[i])
                box = txt.startswith("[ ] ")
                html = inline(txt[4:] if box else txt)
                if box:
                    html = '<font name="Sym" color="#0F3D3E">☐</font>  ' + html
                items.append(ListItem(Paragraph(html, ST["body"]), leftIndent=22,
                                      value="" if box else None, bulletColor=VERDE))
                i += 1
            flow.append(ListFlowable(items, bulletType="1" if numbered else "bullet", bulletFontName="UI-B",
                                     bulletColor=VERDE, start=None if numbered else "•", leftIndent=22))
            continue
        buf = []
        while i < len(lines) and lines[i].strip() and not re.match(r"\s*(#|\||>|- |\d+\. |```)", lines[i]):
            buf.append(lines[i].strip())
            i += 1
        flow.append(Paragraph(inline(" ".join(buf)), ST["body"]))
    return flow


def build_pdf(md, dst):
    def capa(c, doc):
        c.saveState()
        c.setFillColor(colors.HexColor(VERDE))
        c.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
        c.setFillColor(colors.HexColor(MENTA))
        c.rect(0, 0, A4[0], 1.2 * cm, fill=1, stroke=0)
        c.restoreState()

    def pagina(c, doc):
        c.saveState()
        c.setFont("UI", 8)
        c.setFillColor(colors.HexColor("#6B6B6B"))
        c.drawString(2 * cm, 1.2 * cm, "Kit Negocie Sem Golpe · material educativo, não é consultoria jurídica ou financeira")
        c.drawRightString(A4[0] - 2 * cm, 1.2 * cm, str(doc.page))
        c.setFillColor(colors.HexColor(MENTA))
        c.rect(0, A4[1] - 0.35 * cm, A4[0], 0.35 * cm, fill=1, stroke=0)
        c.restoreState()

    body = md.split("\n", 1)[1] if md.startswith("# ") else md
    cover = [Spacer(1, 7 * cm), Paragraph("Kit Negocie<br/>Sem Golpe", ST["cover"]), Spacer(1, 1 * cm),
             Paragraph("Organize suas dívidas, descubra a parcela que cabe<br/>e negocie pelos canais certos",
                       ST["coversub"]), PageBreak()]
    doc = SimpleDocTemplate(str(dst), pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm,
                            topMargin=2 * cm, bottomMargin=2 * cm, title="Kit Negocie Sem Golpe",
                            author="Vitrin3 Inteligente")
    doc.build(cover + md_to_flow(body), onFirstPage=capa, onLaterPages=pagina)


# ---------------------------------------------------------------- XLSX
HEAD = PatternFill("solid", fgColor="0F3D3E")
USER = PatternFill("solid", fgColor="FFF6CC")
EX = PatternFill("solid", fgColor="E7E7E7")
MOEDA = 'R$ #,##0.00'


def header(ws, labels, row=1):
    for c, v in enumerate(labels, 1):
        cell = ws.cell(row=row, column=c, value=v)
        cell.fill, cell.font = HEAD, Font(bold=True, color="FFFFFF")
        cell.alignment = Alignment(wrap_text=True, vertical="center")
    ws.freeze_panes = ws.cell(row=row + 1, column=1)


def lista(ws, rng, itens):
    dv = DataValidation(type="list", formula1='"' + ",".join(itens) + '"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(rng)


def numero(ws, rng, op="greaterThanOrEqual", v="0", inteiro=False):
    dv = DataValidation(type="whole" if inteiro else "decimal", operator=op, formula1=v, allow_blank=True,
                        error="Digite um número válido, sem texto.", showErrorMessage=True)
    ws.add_data_validation(dv)
    dv.add(rng)


def simulador(dst):
    wb = Workbook()
    ins = wb.active
    ins.title = "Instruções"
    txt = {1: "Simulador de proposta – como usar",
           3: "1. Preencha a aba Orçamento (células amarelas).",
           4: "2. Liste cada dívida na aba Simulador (uma por linha, até 20).",
           5: "3. Quando receber uma proposta, preencha parcelas e valor da parcela.",
           6: "4. Veja a aba Resumo: a soma das parcelas cabe no valor disponível?",
           7: "5. Registre protocolos e combinados na aba Registro.",
           9: "EXEMPLO FICTÍCIO – os números em cinza são inventados. Apague-os (selecione e pressione Delete) antes de usar.",
           10: "Esta planilha é um instrumento de organização. Não é consultoria jurídica ou financeira e não garante desconto, aprovação ou prazo.",
           11: "Faça uma cópia antes de editar: Arquivo > Fazer uma cópia."}
    for r, v in txt.items():
        ins.cell(row=r, column=1, value=v)
    ins["A1"].font = Font(bold=True, size=16, color="0F3D3E")
    ins["A9"].font = Font(bold=True, color="B45309")
    ins.column_dimensions["A"].width = 120

    orc = wb.create_sheet("Orçamento")
    orc["A1"] = "Orçamento mensal"
    orc["A1"].font = Font(bold=True, size=14, color="0F3D3E")
    rot = ["Entradas do mês", "Essenciais (moradia, comida, água, luz, gás, transporte, saúde)",
           "Margem para imprevistos", "Outras despesas fixas que você não pode cortar este mês"]
    for k, (r, v) in enumerate(zip(rot, [2000, 1450, 100, 0]), 2):
        orc.cell(row=k, column=1, value=r)
        c = orc.cell(row=k, column=2, value=v)
        c.fill, c.number_format = EX, MOEDA
    orc["A6"], orc["B6"] = "Disponível para dívidas por mês", "=MAX(0,B2-B3-B4-B5)"
    orc["A6"].font = orc["B6"].font = Font(bold=True)
    orc["B6"].number_format = MOEDA
    orc["A7"] = "Aviso"
    orc["B7"] = ('=IF(B2-B3-B4-B5<0,"Atenção: seu orçamento está negativo antes das dívidas. '
                 'Veja o guia (Passo 2) e procure orientação.","")')
    orc.column_dimensions["A"].width, orc.column_dimensions["B"].width = 62, 22
    numero(orc, "B2:B5")

    sim = wb.create_sheet("Simulador")
    header(sim, ["Nº", "Credor (descrição genérica)", "Prioridade", "Valor da dívida (R$) – cobrado hoje",
                 "Dias de atraso", "Contato oficial confirmado", "Canal confirmado como oficial?",
                 "Nº de parcelas propostas", "Valor da parcela proposta (R$)", "Total a pagar (R$)",
                 "Diferença vs. valor da dívida (R$)", "% da folga mensal usada", "Status", "Alerta antigolpe",
                 "Observações"])
    ex = [("EXEMPLO – A companhia de energia", "1 - Essencial", 295, 45, "Canal do verso da conta", "Sim", 4, 70, "Acordo fechado"),
          ("EXEMPLO – Seu banco (cartão)", "2 - Importante", 1700, 200, "App do banco", "Sim", 12, 120, "Proposta recebida"),
          ("EXEMPLO – A loja de roupas", "3 - Demais", 780, 120, "App da loja", "Sim", 6, 80, "Contraproposta enviada"),
          ("EXEMPLO – A operadora de internet", "3 - Demais", 150, 60, "Central do verso da fatura", "Sim", 3, 50, "Proposta recebida"),
          ("EXEMPLO – Mensalidade da academia", "3 - Demais", 240, 90, "Recepção ou site oficial", "Sim", 4, 60, "Proposta pedida")]
    for r in range(2, 22):
        sim[f"A{r}"] = f'=IF(B{r}="","",ROW()-1)'
        sim[f"J{r}"] = f'=IF(AND(H{r}<>"",I{r}<>""),H{r}*I{r},"")'
        sim[f"K{r}"] = f'=IF(OR(J{r}="",D{r}=""),"",J{r}-D{r})'
        sim[f"L{r}"] = f'=IF(OR(I{r}="",Orçamento!$B$6=0),"",I{r}/Orçamento!$B$6)'
        sim[f"N{r}"] = (f'=IF(B{r}="","",IF(G{r}="Não","Confirme o canal antes de pagar",'
                        f'IF(G{r}="","Marque se o canal é oficial","")))')
        for col in "BCDEFGHIMO":
            sim[f"{col}{r}"].fill = USER
        for col in "DIJK":
            sim[f"{col}{r}"].number_format = MOEDA
        sim[f"L{r}"].number_format = "0.0%"
        if r - 2 < len(ex):
            b, c, d, e, f, g, h, i, m = ex[r - 2]
            for col, v in zip("BCDEFGHIM", (b, c, d, e, f, g, h, i, m)):
                sim[f"{col}{r}"] = v
                sim[f"{col}{r}"].fill = EX
            sim[f"O{r}"], sim[f"O{r}"].fill = "Exemplo fictício", EX
    sim["A23"] = "TOTAIS"
    for col in "DIJK":
        sim[f"{col}23"] = f"=SUM({col}2:{col}21)"
        sim[f"{col}23"].number_format = MOEDA
    sim["L23"] = '=IF(Orçamento!$B$6=0,"",I23/Orçamento!$B$6)'
    sim["L23"].number_format = "0.0%"
    for col in "ADIJKL":
        sim[f"{col}23"].font = Font(bold=True)
    for col, w in zip("ABCDEFGHIJKLMNO", [5, 34, 15, 16, 10, 26, 14, 12, 15, 14, 16, 12, 24, 30, 24]):
        sim.column_dimensions[col].width = w
    sim.row_dimensions[1].height = 45
    lista(sim, "C2:C21", ["1 - Essencial", "2 - Importante", "3 - Demais"])
    lista(sim, "G2:G21", ["Sim", "Não"])
    lista(sim, "M2:M21", ["Sem contato", "Proposta pedida", "Proposta recebida", "Contraproposta enviada",
                          "Acordo por escrito recebido", "Acordo fechado", "Pago", "Baixa confirmada"])
    numero(sim, "D2:D21")
    numero(sim, "E2:E21", inteiro=True)
    numero(sim, "H2:H21", v="1", inteiro=True)
    numero(sim, "I2:I21", op="greaterThan")
    red = PatternFill("solid", fgColor="FDE2E1")
    sim.conditional_formatting.add("N2:N21", FormulaRule(formula=['$N2<>""'], fill=red))
    sim.conditional_formatting.add("K2:K21", CellIsRule(operator="greaterThan", formula=["0"], font=Font(color="C2410C")))
    sim.conditional_formatting.add("K2:K21", CellIsRule(operator="lessThan", formula=["0"], font=Font(color="15803D")))
    sim.conditional_formatting.add("A2:O21", FormulaRule(formula=['OR($M2="Pago",$M2="Baixa confirmada")'],
                                                         fill=PatternFill("solid", fgColor="DCFCE7")))

    res = wb.create_sheet("Resumo")
    res["A1"] = "Resumo"
    res["A1"].font = Font(bold=True, size=14, color="0F3D3E")
    linhas = [("Disponível para dívidas por mês", "=Orçamento!B6", MOEDA),
              ("Soma das parcelas propostas", "=Simulador!I23", MOEDA),
              ("Folga mensal (disponível menos parcelas)", "=B2-B3", MOEDA),
              ("Situação", '=IF(B3=0,"Nenhuma proposta registrada",IF(B3<=B2,"Cabe no orçamento",'
                           '"Não cabe: contraproponha ou ajuste prazos"))', None),
              ("Total das dívidas registradas", "=Simulador!D23", MOEDA),
              ("Total a pagar nas propostas", "=Simulador!J23", MOEDA),
              ("Diferença total vs. dívidas", "=Simulador!K23", MOEDA),
              ("Dívidas essenciais (prioridade 1)", '=COUNTIF(Simulador!C2:C21,"1 - Essencial")', None),
              ("Dívidas com canal não confirmado", '=COUNTIF(Simulador!G2:G21,"Não")', None),
              ("Dívidas pagas", '=COUNTIF(Simulador!M2:M21,"Pago")+COUNTIF(Simulador!M2:M21,"Baixa confirmada")', None),
              ("Parcelas essenciais (soma)", '=SUMIF(Simulador!C2:C21,"1 - Essencial",Simulador!I2:I21)', MOEDA),
              ("Aviso", '=IF(B10>0,"Há dívida com canal não confirmado. Confirme pelo site/app oficial antes de pagar.","")', None)]
    for k, (a, b, fmt) in enumerate(linhas, 2):
        res.cell(row=k, column=1, value=a)
        c = res.cell(row=k, column=2, value=b)
        if fmt:
            c.number_format = fmt
    res.conditional_formatting.add("B5", FormulaRule(formula=['B5="Cabe no orçamento"'],
                                                     fill=PatternFill("solid", fgColor="DCFCE7")))
    res.conditional_formatting.add("B5", FormulaRule(formula=['LEFT(B5,8)="Não cabe"'], fill=red))
    res.column_dimensions["A"].width, res.column_dimensions["B"].width = 44, 48

    reg = wb.create_sheet("Registro")
    header(reg, ["Data", "Credor", "Canal usado", "Protocolo", "Atendente", "O que foi combinado",
                 "Proposta recebida por escrito?", "Próxima ação", "Prazo da próxima ação", "Parcela nº",
                 "Vencimento da parcela", "Paga?", "Aviso"])
    import datetime as dt
    exr = [(dt.date(2027, 1, 1), "EXEMPLO – A companhia de energia", "App/site oficial", "EXEMPLO-0001", "Não informado",
            "4 parcelas de R$ 70,00, vencimento dia 10", "Sim", "Pagar parcela 1", dt.date(2027, 1, 10)),
           (dt.date(2027, 1, 3), "EXEMPLO – A loja de roupas", "Chat oficial", "EXEMPLO-0002", "Não informado",
            "Contraproposta de 6 parcelas de R$ 80,00", "Não", "Aguardar resposta por escrito", dt.date(2027, 1, 8))]
    for r in range(2, 201):
        reg[f"M{r}"] = f'=IF(AND(F{r}<>"",G{r}="Não"),"Peça por escrito antes de pagar","")'
        for col in "AIK":
            reg[f"{col}{r}"].number_format = "DD/MM/YYYY"
    for r, row in enumerate(exr, 2):
        for col, v in zip("ABCDEFGHI", row):
            reg[f"{col}{r}"] = v
            reg[f"{col}{r}"].fill = EX
    lista(reg, "C2:C200", ["App/site oficial", "Chat oficial", "Telefone oficial", "E-mail oficial", "Presencial", "Outro"])
    lista(reg, "G2:G200", ["Sim", "Não"])
    lista(reg, "L2:L200", ["Sim", "Não"])
    dvc = DataValidation(type="list", formula1="=Simulador!$B$2:$B$21", allow_blank=True)
    reg.add_data_validation(dvc)
    dvc.add("B2:B200")
    for col, w in zip("ABCDEFGHIJKLM", [12, 32, 18, 16, 16, 40, 14, 30, 14, 10, 14, 8, 30]):
        reg.column_dimensions[col].width = w
    reg.row_dimensions[1].height = 45
    wb.active = 0
    wb.save(dst)


def bonus(dst):
    wb = Workbook()
    ws = wb.active
    ws.title = "Mês"
    ws["A1"], ws["B1"] = "Contas em dia – mês de referência:", "janeiro/2027"
    ws["A1"].font = Font(bold=True, size=14, color="0F3D3E")
    ws["B1"].fill = USER
    ws["D1"] = "EXEMPLO FICTÍCIO – apague os valores em cinza antes de usar. Duplique esta aba a cada mês."
    ws["D1"].font = Font(bold=True, color="B45309")
    ws["A2"] = ('O alerta "Vence em até 2 dias" só funciona na aba do mês atual e não cobre vencimentos na virada do mês. '
                "Não é consultoria financeira.")
    ws["A2"].font = Font(italic=True, color="6B6B6B")
    header(ws, ["Seção", "Item", "Dia do vencimento", "Previsto (R$)", "Realizado (R$)", "Situação", "Alerta", "Observações"], row=3)
    ex = [("Entrada", "Salário", None, 1800, 1800, "Recebido"), ("Entrada", "Trabalho extra", None, 200, 0, "A vencer"),
          ("Conta fixa", "Aluguel", 5, 700, 700, "Pago"), ("Conta fixa", "Energia", 10, 120, 120, "Pago"),
          ("Conta fixa", "Água", 12, 50, 0, "A vencer"), ("Conta fixa", "Internet", 15, 100, 0, "A vencer"),
          ("Conta fixa", "Transporte", 1, 200, 200, "Pago"), ("Variável", "Mercado", None, 450, 210, "A vencer"),
          ("Variável", "Farmácia", None, 60, 0, "A vencer"), ("Variável", "Outros", None, 70, 25, "A vencer"),
          ("Parcela de acordo", "Parcela do acordo da energia", 20, 70, 0, "A vencer"),
          ("Parcela de acordo", "Parcela do acordo da loja", 20, 80, 0, "A vencer")]
    for r in range(4, 34):
        ws[f"G{r}"] = f'=IF(AND(F{r}="A vencer",C{r}<>"",C{r}<=DAY(TODAY())+2,C{r}>=DAY(TODAY())),"Vence em até 2 dias","")'
        for col in "ABCDEFH":
            ws[f"{col}{r}"].fill = USER
        ws[f"D{r}"].number_format = ws[f"E{r}"].number_format = MOEDA
        if r - 4 < len(ex):
            a, b, c, d, e, f = ex[r - 4]
            for col, v in zip("ABCDEF", (a, "EXEMPLO – " + b, c, d, e, f)):
                ws[f"{col}{r}"] = v
                ws[f"{col}{r}"].fill = EX
    tot = [(35, "Entradas previstas", "Entrada"), (36, "Contas fixas", "Conta fixa"),
           (37, "Variáveis", "Variável"), (38, "Parcelas de acordo", "Parcela de acordo")]
    for r, rot, sec in tot:
        ws[f"A{r}"] = rot
        for col in "DE":
            ws[f"{col}{r}"] = f'=SUMIF($A$4:$A$33,"{sec}",{col}$4:{col}$33)'
    ws["A39"], ws["D39"], ws["E39"] = "Total de saídas", "=SUM(D36:D38)", "=SUM(E36:E38)"
    ws["A40"], ws["D40"], ws["E40"] = "Saldo do mês", "=D35-D39", "=E35-E39"
    ws["A41"], ws["B41"] = "Situação", '=IF(D40>=0,"Previsto: o mês fecha","Previsto: faltam "&TEXT(-D40,"R$ #,##0.00"))'
    ws["A42"], ws["D42"] = "Valor para acordos (sobra antes das parcelas)", "=MAX(0,D35-D36-D37)"
    ws["A43"], ws["D43"] = "Itens atrasados", '=COUNTIF(F4:F33,"Atrasado")'
    for r in range(35, 44):
        ws[f"A{r}"].font = Font(bold=True)
        for col in "DE":
            ws[f"{col}{r}"].number_format = MOEDA
    ws["D43"].number_format = "0"
    ws["A40"].font = ws["D40"].font = ws["E40"].font = Font(bold=True, color="0F3D3E", size=12)
    for col, w in zip("ABCDEFGH", [20, 36, 12, 14, 14, 14, 20, 26]):
        ws.column_dimensions[col].width = w
    ws.row_dimensions[3].height = 32
    lista(ws, "A4:A33", ["Entrada", "Conta fixa", "Variável", "Parcela de acordo"])
    lista(ws, "F4:F33", ["A vencer", "Pago", "Atrasado", "Recebido", "Negociando"])
    numero(ws, "C4:C33", op="between", v="1", inteiro=True)
    ws.data_validations.dataValidation[-1].formula2 = "31"
    numero(ws, "D4:E33")
    wb.save(dst)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--autor")
    ap.add_argument("--email")
    ap.add_argument("--ano")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    md = (KIT / "guia.md").read_text(encoding="utf-8")
    for k, v in (("NOME_AUTOR_OU_EMPRESA", a.autor), ("EMAIL_SUPORTE", a.email), ("ANO", a.ano)):
        if v:
            md = md.replace("{{" + k + "}}", v)
    build_pdf(md, OUT / "Kit-Negocie-Sem-Golpe-Guia.pdf")
    simulador(OUT / "Simulador-de-Proposta.xlsx")
    bonus(OUT / "Bonus-Contas-em-Dia.xlsx")
    pend = re.findall(r"\{\{[A-Z_]+\}\}", md)
    print("ok:", *sorted(p.name for p in OUT.iterdir()))
    if pend:
        print("placeholders pendentes no PDF:", sorted(set(pend)))


if __name__ == "__main__":
    main()
