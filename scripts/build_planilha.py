#!/usr/bin/env python3
"""Gera a planilha "Mês no Controle" conforme templates/planilha-spec.md.

Uso:  python3 build_planilha.py [saida.xlsx] [--com-exemplo]
  --com-exemplo  preenche as abas de uso com os dados do exemplo (só para teste;
                 ver verify_planilha.py). A entrega NUNCA usa essa opção.
"""
import sys
import datetime as dt
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule, CellIsRule, DataBarRule
from openpyxl.chart import PieChart, Reference
from openpyxl.utils import get_column_letter as L

PROD = Path("/home/user/digital-business/workspace/products/mes-no-controle")
DEFAULT_OUT = PROD / "entrega" / "Mes-no-Controle-planilha.xlsx"

PETROL, CREAM, GREEN, AMBER = "0F3D3E", "F7F3E9", "3DDC97", "FFC857"
INPUT, CALC = "FFF9DB", "F1F3F5"
FONT = "Calibri"
BRL = '"R$" #,##0.00'
PCT = "0.0%"
DATE = "dd/mm/yyyy"


def fill(c):
    return PatternFill(start_color=c, end_color=c, fill_type="solid")


def f(bold=False, size=11, color="000000", italic=False):
    return Font(name=FONT, bold=bold, size=size, color=color, italic=italic)


thin = Side(style="thin", color="C9CFD2")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
WRAP = Alignment(wrap_text=True, vertical="top")


def put(ws, ref, value=None, kind=None, fmt=None, bold=False, wrap=False, italic=False):
    """kind: 'in' (entrada), 'calc' (fórmula), 'hdr' (cabeçalho), None."""
    c = ws[ref]
    if value is not None:
        c.value = value
    c.font = f(bold=bold, italic=italic)
    if kind == "in":
        c.fill = fill(INPUT)
        c.border = BORDER
    elif kind == "calc":
        c.fill = fill(CALC)
        c.border = BORDER
    elif kind == "hdr":
        c.fill = fill(PETROL)
        c.font = f(bold=True, color=CREAM)
        c.border = BORDER
        c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
    if fmt:
        c.number_format = fmt
    if wrap:
        c.alignment = WRAP
    return c


def title(ws, ref, text, size=16):
    c = ws[ref]
    c.value = text
    c.font = f(bold=True, size=size, color=PETROL)


def section(ws, ref, text):
    c = ws[ref]
    c.value = text
    c.font = f(bold=True, size=12, color=PETROL)
    c.border = Border(bottom=Side(style="medium", color=GREEN))


def hdr(ws, row, col0, labels):
    for i, t in enumerate(labels):
        put(ws, f"{L(col0 + i)}{row}", t, "hdr")
    ws.row_dimensions[row].height = 32


def widths(ws, d):
    for k, v in d.items():
        ws.column_dimensions[k].width = v


def dv_list(ws, rng, src):
    dv = DataValidation(type="list", formula1=src, allow_blank=True, showErrorMessage=True,
                        errorTitle="Valor inválido", error="Escolha um item da lista.")
    ws.add_data_validation(dv)
    dv.add(rng)


def dv_dec(ws, rng):
    dv = DataValidation(type="decimal", operator="greaterThanOrEqual", formula1="0", allow_blank=True,
                        showErrorMessage=True, errorTitle="Valor inválido",
                        error="Digite um número maior ou igual a zero.")
    ws.add_data_validation(dv)
    dv.add(rng)


def dv_date(ws, rng):
    dv = DataValidation(type="date", operator="greaterThan", formula1="1", allow_blank=True,
                        showErrorMessage=True, errorTitle="Data inválida", error="Digite uma data válida.")
    ws.add_data_validation(dv)
    dv.add(rng)


def cf_fill(ws, rng, formula, color, font_color=None, bold=None):
    ws.conditional_formatting.add(rng, FormulaRule(
        formula=[formula], fill=fill(color),
        font=Font(color=font_color, bold=bold) if font_color or bold else None))


def cf_font(ws, rng, formula, color, bold=None):
    ws.conditional_formatting.add(rng, FormulaRule(formula=[formula], font=Font(color=color, bold=bold)))


def cf_eq(ws, rng, text, bg=None, fg=None, bold=None):
    ws.conditional_formatting.add(rng, CellIsRule(
        operator="equal", formula=[f'"{text}"'], fill=fill(bg) if bg else None,
        font=Font(color=fg, bold=bold) if (fg or bold) else None))


def landscape(ws):
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True


# ---------------------------------------------------------------- Listas
def sheet_listas(wb):
    ws = wb.create_sheet("Listas")
    cols = {
        "A": ("Classificação", ["Essencial", "Ajustável", "Escolha"]),
        "B": ("Forma de pagamento", ["Dinheiro", "Débito", "Pix", "Crédito", "Outro"]),
        "C": ("Bloco", ["Fixo", "Variável"]),
        "D": ("Status da negociação", ["Ainda não contatei", "Pedi informações", "Proposta recebida",
                                       "Aguardando 48h", "Acordo fechado", "Acordo quitado",
                                       "Contestada/em análise"]),
        "E": ("Tipo de dívida", ["Moradia", "Energia/Água/Gás", "Alimentação", "Saúde",
                                 "Transporte para o trabalho", "Cartão de crédito", "Empréstimo",
                                 "Loja/Crediário", "Telefone/Internet", "Outro"]),
        "F": ("Prioridade sugerida", [1, 1, 1, 1, 1, 2, 2, 2, 2, 3]),
        "G": ("Resposta", ["Sim", "Não", "Aguardando"]),
        "H": ("Prioridade", [1, 2, 3]),
    }
    for col, (h, items) in cols.items():
        put(ws, f"{col}1", h, "hdr")
        for i, v in enumerate(items):
            put(ws, f"{col}{i + 2}", v)
        ws.column_dimensions[col].width = 28
    put(ws, "J1", "Aba auxiliar das listas suspensas. Não altere.", bold=True)
    ws.freeze_panes = "A2"
    return ws


# ---------------------------------------------------------------- Comece Aqui
def sheet_comece(wb):
    ws = wb.create_sheet("Comece Aqui")
    ws.sheet_view.showGridLines = False
    widths(ws, {"A": 110, "B": 30})
    title(ws, "A1", "Mês no Controle", 18)
    put(ws, "A2", "Nome (opcional):", bold=True)
    put(ws, "B2", None, "in")
    section(ws, "A4", "Como usar em 7 passos")
    passos = [
        "1. Gastos 7 Dias: anote tudo o que sair do seu bolso por 7 dias (Módulo 1).",
        "2. Classifique cada gasto em Essencial, Ajustável ou Escolha (Módulo 2).",
        "3. Orçamento do Mês: preencha entradas e gastos, previsto e realizado (Módulo 3).",
        "4. Contas Atrasadas: liste cada dívida e veja a ordem sugerida (Módulo 4).",
        "5. Perguntas ao Credor: use o checklist antes de aceitar qualquer proposta; espere 48h (Módulo 5).",
        "6. Metas e Reserva: comece a reserva pelo Degrau 1 (Módulo 6).",
        "7. Resumo: leia o painel e faça a virada de mês (Módulo 7).",
    ]
    for i, t in enumerate(passos):
        put(ws, f"A{5 + i}", t, wrap=True)
    section(ws, "A13", "Legenda de cores")
    put(ws, "A14", "Amarelo = você preenche", "in")
    put(ws, "A15", "Cinza = calculado pela planilha, não digite aqui", "calc")
    section(ws, "A17", "Avisos")
    put(ws, "A18", "Este material é educativo e de organização pessoal. Não é consultoria financeira, jurídica "
        "ou contábil, nem recomendação de investimento, crédito ou produto financeiro. Não promete resultado nem prazo.",
        wrap=True)
    ws["A18"].fill = fill(AMBER)
    ws.row_dimensions[18].height = 34
    put(ws, "A19", 'A aba "Exemplo Preenchido" mostra dados fictícios para você ver como fica. Não apague: '
        "use-a como referência.", wrap=True)
    section(ws, "A21", "Como começar um novo mês")
    put(ws, "A22", "Opção simples: salve uma cópia do arquivo com o nome do mês e limpe as colunas amarelas de "
        "Orçamento do Mês e Gastos 7 Dias. As abas Contas Atrasadas, Perguntas ao Credor e Metas e Reserva "
        "continuam de um mês para o outro.", wrap=True)
    ws.row_dimensions[22].height = 48
    section(ws, "A24", "Minha frase de descoberta (Módulo 1)")
    put(ws, "A25", None, "in", wrap=True)
    ws.row_dimensions[25].height = 60
    ws.sheet_properties.tabColor = GREEN
    return ws


# ---------------------------------------------------------------- Gastos 7 Dias
def sheet_gastos(wb, ex):
    ws = wb.create_sheet("Gastos 7 Dias")
    title(ws, "A1", "Gastos de 7 dias")
    put(ws, "A2", "Primeiro dia do registro:", bold=True)
    put(ws, "B2", None, "in", DATE)
    hdr(ws, 4, 1, ["Data", "Descrição", "Valor (R$)", "Classificação", "Forma de pagamento", "Observação"])
    for r in range(5, 105):
        put(ws, f"A{r}", None, "in", "dd/mm")
        put(ws, f"B{r}", None, "in")
        put(ws, f"C{r}", None, "in", BRL)
        put(ws, f"D{r}", None, "in")
        put(ws, f"E{r}", None, "in")
        put(ws, f"F{r}", None, "in")
    dv_date(ws, "A5:A104")
    dv_dec(ws, "C5:C104")
    dv_list(ws, "D5:D104", "=Listas!$A$2:$A$4")
    dv_list(ws, "E5:E104", "=Listas!$B$2:$B$6")
    # painel
    hdr(ws, 4, 8, ["Classificação", "Total (R$)", "% do total"])
    for i, n in enumerate(["Essencial", "Ajustável", "Escolha"]):
        r = 5 + i
        put(ws, f"H{r}", n, bold=True)
        put(ws, f"I{r}", f"=SUMIF($D$5:$D$104,H{r},$C$5:$C$104)", "calc", BRL)
        put(ws, f"J{r}", f"=IF($I$8=0,0,I{r}/$I$8)", "calc", PCT)
    put(ws, "H8", "Total", bold=True)
    put(ws, "I8", "=SUM($C$5:$C$104)", "calc", BRL)
    put(ws, "J8", "=SUM(J5:J7)", "calc", PCT)
    put(ws, "H9", "Sem classificação", bold=True)
    put(ws, "I9", "=I8-SUM(I5:I7)", "calc", BRL)
    put(ws, "H10", "Média por dia", bold=True)
    put(ws, "I10", "=I8/7", "calc", BRL)
    put(ws, "H11", "Maior gasto (R$)", bold=True)
    put(ws, "I11", "=MAX($C$5:$C$104)", "calc", BRL)
    put(ws, "H12", "Nº de lançamentos", bold=True)
    put(ws, "I12", "=COUNT($C$5:$C$104)", "calc", "0")
    # por dia
    hdr(ws, 4, 12, ["Dia", "Total do dia"])
    for i in range(7):
        r = 5 + i
        put(ws, f"L{r}", '=IF($B$2="","",$B$2)' if i == 0 else f'=IF($B$2="","",$B$2+{i})', "calc", "dd/mm")
        put(ws, f"M{r}", f'=IF(L{r}="","",SUMIF($A$5:$A$104,L{r},$C$5:$C$104))', "calc", BRL)
    # CF
    cf_fill(ws, "A5:F104", '=AND($C5<>"",$D5="")', AMBER)
    cf_eq(ws, "D5:D104", "Essencial", "D3F9D8")
    cf_eq(ws, "D5:D104", "Ajustável", "FFE8CC")
    cf_eq(ws, "D5:D104", "Escolha", "D0EBFF")
    cf_font(ws, "M5:M11", '=AND(ISNUMBER($M5),$I$10>0,$M5>1.5*$I$10)', "C92A2A", True)
    ws.conditional_formatting.add("I9", CellIsRule(operator="greaterThan", formula=["0"], fill=fill(AMBER)))
    widths(ws, {"A": 12, "B": 32, "C": 14, "D": 16, "E": 20, "F": 24, "G": 3, "H": 20, "I": 16, "J": 14,
                "K": 3, "L": 12, "M": 16})
    ws.freeze_panes = "A5"
    if ex:
        ws["B2"] = dt.date(2027, 3, 1)
        for i, (d, desc, v, cl, fp) in enumerate(EX_GASTOS):
            r = 5 + i
            ws[f"A{r}"], ws[f"B{r}"], ws[f"C{r}"], ws[f"D{r}"], ws[f"E{r}"] = d, desc, v, cl, fp
    return ws


EX_GASTOS = [
    (dt.date(2027, 3, 1), "Pão e leite", 18.50, "Essencial", "Dinheiro"),
    (dt.date(2027, 3, 1), "Ônibus ida e volta", 9.00, "Essencial", "Débito"),
    (dt.date(2027, 3, 2), "Almoço na rua", 28.00, "Ajustável", "Débito"),
    (dt.date(2027, 3, 2), "Ônibus ida e volta", 9.00, "Essencial", "Débito"),
    (dt.date(2027, 3, 3), "Mercado da semana", 142.30, "Essencial", "Débito"),
    (dt.date(2027, 3, 3), "Aplicativo de delivery", 46.90, "Escolha", "Crédito"),
    (dt.date(2027, 3, 4), "Ônibus ida e volta", 9.00, "Essencial", "Débito"),
    (dt.date(2027, 3, 4), "Cafezinho no trabalho", 7.50, "Escolha", "Dinheiro"),
    (dt.date(2027, 3, 5), "Remédio", 31.40, "Essencial", "Pix"),
    (dt.date(2027, 3, 5), "Recarga de celular", 20.00, "Essencial", "Pix"),
    (dt.date(2027, 3, 6), "Lanche com amigos", 38.00, "Escolha", "Pix"),
    (dt.date(2027, 3, 6), "Assinatura de streaming", 29.90, "Escolha", "Crédito"),
    (dt.date(2027, 3, 7), "Botijão de gás", 105.00, "Essencial", "Pix"),
    (dt.date(2027, 3, 7), "Padaria", 15.20, "Ajustável", "Dinheiro"),
]


# ---------------------------------------------------------------- Orçamento
PRE = [
    ("Aluguel / moradia", "Fixo", "Essencial"), ("Energia", "Variável", "Essencial"),
    ("Água", "Variável", "Essencial"), ("Gás", "Variável", "Essencial"),
    ("Internet e celular", "Fixo", "Essencial"), ("Mercado", "Variável", "Essencial"),
    ("Transporte", "Variável", "Essencial"), ("Remédios e saúde", "Variável", "Essencial"),
    ("Lanches e almoço fora", "Variável", "Ajustável"), ("Roupas e calçados", "Variável", "Ajustável"),
    ("Delivery", "Variável", "Escolha"), ("Assinaturas (streaming etc.)", "Fixo", "Escolha"),
    ("Lazer e saídas", "Variável", "Escolha"), ("Imprevistos", "Variável", "Essencial"),
]
EX_ORC = [  # item, bloco, cat, prev, real
    ("Aluguel", "Fixo", "Essencial", 650, 650), ("Energia", "Variável", "Essencial", 98, 105),
    ("Água", "Variável", "Essencial", 45, 45), ("Internet e celular", "Fixo", "Essencial", 99.9, 99.9),
    ("Mercado", "Variável", "Essencial", 520, 548), ("Transporte", "Variável", "Essencial", 180, 172),
    ("Remédios e saúde", "Variável", "Essencial", 40, 31.4),
    ("Lanches e almoço fora", "Variável", "Ajustável", 90, 118),
    ("Roupas e calçados", "Variável", "Ajustável", 60, 0),
    ("Delivery", "Variável", "Escolha", 80, 126.8), ("Assinaturas", "Fixo", "Escolha", 29.9, 29.9),
    ("Lazer e saídas", "Variável", "Escolha", 50, 70),
]


def sheet_orc(wb, ex):
    ws = wb.create_sheet("Orçamento do Mês")
    title(ws, "A1", "Orçamento do mês")
    put(ws, "A2", "Mês de referência:", bold=True)
    put(ws, "B2", None, "in")
    section(ws, "A4", "ENTRADAS")
    hdr(ws, 5, 1, ["Fonte", "Previsto (R$)", "Realizado (R$)"])
    for r in range(6, 11):
        put(ws, f"A{r}", None, "in")
        put(ws, f"B{r}", None, "in", BRL)
        put(ws, f"C{r}", None, "in", BRL)
    for r, t in zip((6, 7, 8), ("Salário líquido", "Renda extra / bicos", "Benefícios")):
        ws[f"A{r}"] = t
    dv_dec(ws, "B6:C10")
    put(ws, "A11", "Total de entradas", bold=True)
    put(ws, "B11", "=SUM(B6:B10)", "calc", BRL)
    put(ws, "C11", "=SUM(C6:C10)", "calc", BRL)
    section(ws, "A14", "GASTOS")
    hdr(ws, 15, 1, ["Item", "Bloco", "Categoria", "Previsto (R$)", "Realizado (R$)", "Diferença (R$)", "Status"])
    for r in range(16, 56):
        for col in "ABCDE":
            put(ws, f"{col}{r}", None, "in", BRL if col in "DE" else None)
        put(ws, f"F{r}", f'=IF(OR(D{r}="",E{r}=""),"",D{r}-E{r})', "calc", BRL)
        put(ws, f"G{r}", f'=IF(D{r}="","",IF(E{r}="","Pendente",IF(E{r}>D{r},"Acima do previsto","Dentro do previsto")))', "calc")
    ws["A16"] = "Parcelas de acordos (vem de Contas Atrasadas)"
    ws["B16"], ws["C16"] = "Fixo", "Essencial"
    for c in ("A16", "B16", "C16"):
        ws[c].fill = fill(CALC)
    put(ws, "D16", "=SUMIF('Contas Atrasadas'!$L$5:$L$34,\"Acordo fechado\",'Contas Atrasadas'!$P$5:$P$34)", "calc", BRL)
    for i, (it, b, c) in enumerate(PRE):
        r = 17 + i
        ws[f"A{r}"], ws[f"B{r}"], ws[f"C{r}"] = it, b, c
    dv_dec(ws, "D16:E55")
    dv_list(ws, "B17:B55", "=Listas!$C$2:$C$3")
    dv_list(ws, "C17:C55", "=Listas!$A$2:$A$4")
    put(ws, "A56", "Total de gastos", bold=True)
    put(ws, "D56", "=SUM(D16:D55)", "calc", BRL)
    put(ws, "E56", "=SUM(E16:E55)", "calc", BRL)
    put(ws, "F56", "=D56-E56", "calc", BRL)
    # painel categoria
    section(ws, "I14", "POR CATEGORIA")
    hdr(ws, 15, 9, ["Categoria", "Previsto", "Realizado", "% da renda (realizado)"])
    for i, n in enumerate(["Essencial", "Ajustável", "Escolha"]):
        r = 16 + i
        put(ws, f"I{r}", n, bold=True)
        put(ws, f"J{r}", f"=SUMIF($C$16:$C$55,$I{r},$D$16:$D$55)", "calc", BRL)
        put(ws, f"K{r}", f"=SUMIF($C$16:$C$55,$I{r},$E$16:$E$55)", "calc", BRL)
        put(ws, f"L{r}", f"=IF($C$11=0,0,K{r}/$C$11)", "calc", PCT)
    put(ws, "I19", "Total", bold=True)
    put(ws, "J19", "=SUM(J16:J18)", "calc", BRL)
    put(ws, "K19", "=SUM(K16:K18)", "calc", BRL)
    put(ws, "L19", "=IF($C$11=0,0,K19/$C$11)", "calc", PCT)
    put(ws, "I20", "Sem categoria", bold=True)
    put(ws, "J20", "=D56-J19", "calc", BRL)
    put(ws, "K20", "=E56-K19", "calc", BRL)
    hdr(ws, 22, 9, ["Bloco", "Previsto", "Realizado"])
    for r, n in ((23, "Fixo"), (24, "Variável")):
        put(ws, f"I{r}", n, bold=True)
        put(ws, f"J{r}", f"=SUMIF($B$16:$B$55,$I{r},$D$16:$D$55)", "calc", BRL)
        put(ws, f"K{r}", f"=SUMIF($B$16:$B$55,$I{r},$E$16:$E$55)", "calc", BRL)
    put(ws, "I25", "Total", bold=True)
    put(ws, "J25", "=SUM(J23:J24)", "calc", BRL)
    put(ws, "K25", "=SUM(K23:K24)", "calc", BRL)
    put(ws, "I28", "Saldo previsto (entradas − gastos)", bold=True)
    put(ws, "J28", "=B11-D56", "calc", BRL)
    put(ws, "I29", "Saldo realizado (entradas − gastos)", bold=True)
    put(ws, "J29", "=C11-E56", "calc", BRL)
    # CF
    ws.conditional_formatting.add("J28:J29", CellIsRule(operator="lessThan", formula=["0"], fill=fill("FFC9C9"), font=Font(color="8B0000")))
    ws.conditional_formatting.add("J28:J29", CellIsRule(operator="greaterThanOrEqual", formula=["0"], fill=fill("D3F9D8")))
    cf_eq(ws, "G16:G55", "Acima do previsto", fg="C92A2A")
    cf_eq(ws, "G16:G55", "Pendente", fg="868E96")
    cf_eq(ws, "G16:G55", "Dentro do previsto", fg="2B8A3E")
    ws.conditional_formatting.add("F16:F55", CellIsRule(operator="lessThan", formula=["0"], font=Font(color="C92A2A")))
    ws.conditional_formatting.add("J20:K20", CellIsRule(operator="notEqual", formula=["0"], fill=fill(AMBER)))
    cf_fill(ws, "C16:C55", '=AND($D16<>"",$C16="")', AMBER)
    widths(ws, {"A": 42, "B": 16, "C": 16, "D": 16, "E": 16, "F": 16, "G": 20, "H": 3, "I": 36, "J": 16, "K": 16, "L": 20})
    ws.freeze_panes = "A16"
    if ex:
        ws["B2"] = "Março/2027"
        ws["B6"], ws["C6"], ws["A6"] = 1850, 1850, "Salário líquido"
        ws["B7"], ws["C7"], ws["A7"] = 250, 180, "Renda extra / bicos"
        ws["E16"] = 150
        for i, (it, b, c, p, rr) in enumerate(EX_ORC):
            r = 17 + i
            ws[f"A{r}"], ws[f"B{r}"], ws[f"C{r}"], ws[f"D{r}"], ws[f"E{r}"] = it, b, c, p, rr
    return ws


# ---------------------------------------------------------------- Contas Atrasadas
def sheet_contas(wb, ex):
    ws = wb.create_sheet("Contas Atrasadas")
    title(ws, "A1", "Contas atrasadas")
    put(ws, "A2", "Dívidas listadas:", bold=True)
    put(ws, "B2", "=COUNTA(B5:B34)", "calc", "0")
    put(ws, "D2", "Total atual cobrado (sem quitadas):", bold=True)
    put(ws, "E2", '=SUMIF(L5:L34,"<>Acordo quitado",E5:E34)', "calc", BRL)
    put(ws, "G2", "Parcelas mensais de acordos fechados:", bold=True)
    put(ws, "J2", '=SUMIF(L5:L34,"Acordo fechado",P5:P34)', "calc", BRL)
    hdr(ws, 4, 1, ["Nº", "Credor", "Tipo de dívida", "Valor original (R$)", "Valor atual cobrado (R$)",
                   "Diferença (R$)", "Vencimento original", "Prioridade sugerida", "Prioridade final (opcional)",
                   "Prioridade usada", "Ordem", "Status da negociação", "Último contato", "Próximo passo",
                   "Valor do acordo (R$)", "Parcela mensal do acordo (R$)"])
    ws.row_dimensions[4].height = 46
    for r in range(5, 35):
        put(ws, f"A{r}", f'=IF(B{r}="","",ROW()-4)', "calc", "0")
        for col, fm in (("B", None), ("C", None), ("D", BRL), ("E", BRL), ("G", DATE), ("I", "0"), ("L", None),
                        ("M", DATE), ("N", None), ("O", BRL), ("P", BRL)):
            put(ws, f"{col}{r}", None, "in", fm)
        put(ws, f"F{r}", f'=IF(OR(D{r}="",E{r}=""),"",E{r}-D{r})', "calc", BRL)
        put(ws, f"H{r}", f'=IF(C{r}="","",IFERROR(VLOOKUP(C{r},Listas!$E$2:$F$11,2,FALSE),""))', "calc", "0")
        put(ws, f"J{r}", f'=IF(B{r}="","",IF(I{r}<>"",I{r},H{r}))', "calc", "0")
        put(ws, f"K{r}", f'=IF(OR(B{r}="",J{r}=""),"",COUNTIF($J$5:$J$34,"<"&J{r})+COUNTIFS($J$5:J{r},J{r}))', "calc", "0")
    dv_dec(ws, "D5:E34")
    dv_dec(ws, "O5:P34")
    dv_date(ws, "G5:G34")
    dv_date(ws, "M5:M34")
    dv_list(ws, "C5:C34", "=Listas!$E$2:$E$11")
    dv_list(ws, "I5:I34", "=Listas!$H$2:$H$4")
    dv_list(ws, "L5:L34", "=Listas!$D$2:$D$8")
    put(ws, "A36", "A prioridade sugerida é uma orientação geral por tipo de dívida, não uma regra nem orientação "
        "jurídica. Em dúvida, procure o Procon, a Defensoria Pública ou um profissional.", italic=True)
    ws.conditional_formatting.add("A5:P34", FormulaRule(formula=["$J5=1"], fill=fill("FFF5F5"),
                                                         border=Border(left=Side(style="thick", color="C92A2A"))))
    cf_fill(ws, "A5:P34", "$J5=2", "FFF9DB")
    cf_fill(ws, "A5:P34", "$J5=3", "F1F3F5")
    cf_eq(ws, "L5:L34", "Acordo quitado", fg="2B8A3E", bold=True)
    cf_eq(ws, "L5:L34", "Acordo fechado", fg="2B8A3E")
    cf_eq(ws, "L5:L34", "Ainda não contatei", fg="C92A2A")
    cf_eq(ws, "L5:L34", "Contestada/em análise", fg="7048E8")
    cf_fill(ws, "M5:M34", '=AND($M5<>"",$L5<>"Acordo quitado",TODAY()-$M5>30)', "FFD8A8")
    ws.conditional_formatting.add("F5:F34", CellIsRule(operator="greaterThan", formula=["0"], font=Font(color="C92A2A")))
    widths(ws, {"A": 6, "B": 28, "C": 26, "D": 16, "E": 18, "F": 14, "G": 16, "H": 14, "I": 16, "J": 12,
                "K": 9, "L": 24, "M": 15, "N": 34, "O": 16, "P": 18})
    ws.freeze_panes = "C5"
    landscape(ws)
    if ex:
        rows = [
            ("Loja de móveis", "Loja/Crediário", 800, 1150, dt.date(2026, 6, 10), None, "Acordo fechado",
             dt.date(2026, 12, 10), "Pagar parcela todo mês", 900, 150),
            ("Companhia de energia", "Energia/Água/Gás", 210, 236.5, dt.date(2026, 9, 10), None,
             "Proposta recebida", dt.date(2026, 12, 12), "Aguardar 48h e confirmar no app", None, None),
            ("Cartão do banco X", "Cartão de crédito", 1400, 2380, dt.date(2026, 5, 10), None,
             "Pedi informações", dt.date(2026, 12, 14), "Aguardar retorno", None, None),
        ]
        for i, (cr, tp, o, a, v, pf, st, uc, ps, va, pm) in enumerate(rows):
            r = 5 + i
            for col, val in zip("BCDEGILMNOP", (cr, tp, o, a, v, pf, st, uc, ps, va, pm)):
                ws[f"{col}{r}"] = val
    return ws


# ---------------------------------------------------------------- Perguntas
PERGUNTAS = [
    ("Qual é o valor original e o atual? Como foi calculado (juros, multa, encargos)?", "Sim", "Entender de onde vem o valor"),
    ("Existe desconto para pagamento à vista? Até quando vale?", "Sim", "Comparar opções"),
    ("Se parcelar, qual é o valor total no fim e quanto é juro?", "Sim", "Custo total"),
    ("Há taxas extras, tarifas ou seguros incluídos?", "Sim", "Evitar custos escondidos"),
    ("Posso receber o contrato original ou o extrato detalhado?", "Não", "Conferir a dívida"),
    ("Quais as datas de cada parcela e como pago (boleto, Pix)? Por canal oficial?", "Sim", "Evitar golpe e atraso"),
    ("O que acontece se eu atrasar uma parcela do acordo?", "Sim", "Conhecer a consequência"),
    ("Posso receber a proposta por escrito antes de pagar?", "Sim", "Ter comprovação"),
    ("Depois do pagamento, quando a dívida deixa de constar em aberto? Como recebo a quitação?", "Sim", "Ter prova da quitação"),
    ("Qual é o prazo de validade da proposta?", "Não", "Planejar as 48h"),
    ("Anotei nome do atendente, protocolo, data e hora?", "Sim", "Registro"),
    ("O contato foi por canal oficial (contrato, app ou site oficial)?", "Sim", "Segurança"),
    ("A dívida é minha e o valor confere com meus registros?", "Sim", "Conferir antes de pagar"),
    ("A parcela cabe no Orçamento do Mês sem atrasar uma conta essencial?", "Sim", "Sustentar o acordo"),
    ("Entendi o custo total e não há pressão para decidir agora?", "Sim", "Decisão consciente"),
    ("Já esperei 48 horas antes de aceitar?", "Sim", "Regra das 48h"),
]


def sheet_perg(wb):
    ws = wb.create_sheet("Perguntas ao Credor")
    title(ws, "A1", "Perguntas ao credor — antes de aceitar qualquer proposta")
    put(ws, "A2", "Regra das 48h: depois de receber uma proposta, espere 48 horas antes de aceitar.", bold=True)
    ws["A2"].fill = fill(AMBER)
    put(ws, "D3", "Posição na ordem →", bold=True)
    ws["D3"].alignment = Alignment(horizontal="right")
    hdr(ws, 4, 1, ["Nº", "Pergunta", "Obrigatória antes de aceitar?", "Por que perguntar"])
    for i, col in enumerate("EFGHI"):
        put(ws, f"{col}3", i + 1, "calc", "0")
        ws[f"{col}3"].alignment = Alignment(horizontal="center")
        put(ws, f"{col}4", f"=IFERROR(INDEX('Contas Atrasadas'!$B$5:$B$34,MATCH({col}$3,'Contas Atrasadas'!$K$5:$K$34,0)),\"(sem dívida)\")", "hdr")
        for r in range(5, 21):
            put(ws, f"{col}{r}", None, "in")
            ws[f"{col}{r}"].alignment = Alignment(horizontal="center")
        put(ws, f"{col}22", f'=IF({col}$4="(sem dívida)","",COUNTIF({col}5:{col}20,"Sim"))', "calc", "0")
        put(ws, f"{col}23", f'=IF({col}$4="(sem dívida)","",COUNTIFS($C$5:$C$20,"Sim",{col}5:{col}20,"Sim"))', "calc", "0")
        put(ws, f"{col}24", '=COUNTIF($C$5:$C$20,"Sim")', "calc", "0")
        put(ws, f"{col}25", f'=IF({col}$4="(sem dívida)","",IF({col}23={col}24,"Pode decidir (aguarde 48h)","Faltam respostas"))', "calc", wrap=True)
    ws.row_dimensions[4].height = 40
    for i, (q, ob, why) in enumerate(PERGUNTAS):
        r = 5 + i
        put(ws, f"A{r}", i + 1, None, "0")
        put(ws, f"B{r}", q, wrap=True)
        put(ws, f"C{r}", ob)
        ws[f"C{r}"].alignment = Alignment(horizontal="center", vertical="top")
        put(ws, f"D{r}", why, wrap=True)
        ws.row_dimensions[r].height = 32
    dv_list(ws, "E5:I20", "=Listas!$G$2:$G$4")
    for r, t in ((22, 'Respostas "Sim"'), (23, 'Obrigatórias respondidas "Sim"'), (24, "Total de obrigatórias"),
                 (25, "Pronto para decidir?")):
        put(ws, f"A{r}", t, bold=True)
    ws.row_dimensions[25].height = 32
    put(ws, "A27", "O semáforo é só um lembrete. Ele não garante que o acordo seja bom para você.", italic=True)
    cf_eq(ws, "E5:I20", "Sim", "D3F9D8")
    cf_eq(ws, "E5:I20", "Não", "FFC9C9")
    cf_eq(ws, "E5:I20", "Aguardando", "FFF3BF")
    cf_eq(ws, "E25:I25", "Pode decidir (aguarde 48h)", "D3F9D8")
    cf_eq(ws, "E25:I25", "Faltam respostas", "FFD8A8")
    cf_font(ws, "E4:I4", '=E$4="(sem dívida)"', "ADB5BD")
    widths(ws, {"A": 6, "B": 62, "C": 16, "D": 30, "E": 22, "F": 22, "G": 22, "H": 22, "I": 22})
    ws.freeze_panes = "E5"
    landscape(ws)
    return ws


# ---------------------------------------------------------------- Metas e Reserva
def sheet_metas(wb, ex):
    ws = wb.create_sheet("Metas e Reserva")
    title(ws, "A1", "Metas e reserva")
    section(ws, "A3", "METAS")
    hdr(ws, 4, 1, ["Meta", "Valor alvo (R$)", "Já guardado (R$)", "Falta (R$)", "% concluído",
                   "Aporte mensal planejado (R$)", "Meses estimados"])
    ws.row_dimensions[4].height = 36
    for r in range(5, 13):
        put(ws, f"A{r}", None, "in")
        put(ws, f"B{r}", None, "in", BRL)
        put(ws, f"C{r}", None, "in", BRL)
        put(ws, f"D{r}", f'=IF(B{r}="","",MAX(0,B{r}-C{r}))', "calc", BRL)
        put(ws, f"E{r}", f'=IF(OR(B{r}="",B{r}=0),"",MIN(1,C{r}/B{r}))', "calc", "0%")
        put(ws, f"F{r}", None, "in", BRL)
        put(ws, f"G{r}", f'=IF(OR(B{r}="",F{r}="",F{r}=0),"",ROUNDUP(D{r}/F{r},0))', "calc", "0")
    dv_dec(ws, "B5:C12")
    dv_dec(ws, "F5:F12")
    put(ws, "A13", "Total", bold=True)
    for col in "BCDF":
        put(ws, f"{col}13", f"=SUM({col}5:{col}12)", "calc", BRL)
    put(ws, "A14", "Meses estimados é só uma divisão (falta ÷ aporte), sem juros. Não é previsão nem promessa.", italic=True)
    section(ws, "A16", "RESERVA DE EMERGÊNCIA — COMEÇANDO COM POUCO")
    put(ws, "A17", "Gasto mensal essencial (automático)", bold=True)
    put(ws, "B17", "=IF('Orçamento do Mês'!K16>0,'Orçamento do Mês'!K16,'Orçamento do Mês'!J16)", "calc", BRL)
    put(ws, "A18", "Valor já guardado na reserva (você preenche)", bold=True)
    put(ws, "B18", None, "in", BRL)
    dv_dec(ws, "B18")
    hdr(ws, 20, 1, ["Degrau", "Alvo (R$)", "% atingido", "Falta (R$)"])
    for r, (n, fm) in zip((21, 22, 23), (("Degrau 1: ≈ 1 semana de essenciais", "=B17/4"),
                                         ("Degrau 2: 1 mês de essenciais", "=B17"),
                                         ("Degrau 3: 3 meses de essenciais", "=B17*3"))):
        put(ws, f"A{r}", n, bold=True)
        put(ws, f"B{r}", fm, "calc", BRL)
        put(ws, f"C{r}", f"=IF(B{r}=0,0,MIN(1,$B$18/B{r}))", "calc", "0%")
        put(ws, f"D{r}", f"=MAX(0,B{r}-$B$18)", "calc", BRL)
    put(ws, "A24", "Não é recomendação de investimento. Onde guardar o dinheiro é decisão sua. Comece pelo Degrau 1 "
        "e fique nele o tempo que precisar.", italic=True)
    hdr(ws, 26, 1, ["Mês", "Valor guardado (R$)", "Acumulado (R$)"])
    for r in range(27, 39):
        put(ws, f"A{r}", None, "in")
        put(ws, f"B{r}", None, "in", BRL)
        put(ws, f"C{r}", f'=IF(B{r}="","",SUM($B$27:B{r}))', "calc", BRL)
    dv_dec(ws, "B27:B38")
    for rng in ("E5:E12", "C21:C23"):
        ws.conditional_formatting.add(rng, DataBarRule(start_type="num", start_value=0, end_type="num",
                                                       end_value=1, color=GREEN))
    ws.conditional_formatting.add("C21:C23", CellIsRule(operator="equal", formula=["1"], font=Font(color="2B8A3E", bold=True)))
    ws.conditional_formatting.add("G5:G12", CellIsRule(operator="greaterThan", formula=["24"], font=Font(color="E8590C")))
    widths(ws, {"A": 46, "B": 18, "C": 18, "D": 16, "E": 14, "F": 20, "G": 16})
    ws.freeze_panes = "A5"
    if ex:
        ws["A5"], ws["B5"], ws["C5"], ws["F5"] = "Fechar o Degrau 1 da reserva", 450.33, 60, 40
        ws["A6"], ws["B6"], ws["C6"], ws["F6"] = "Quitar a conta de energia atrasada", 236.5, 0, 50
        ws["B18"] = 60
    return ws


# ---------------------------------------------------------------- Resumo
def sheet_resumo(wb):
    ws = wb.create_sheet("Resumo")
    title(ws, "A1", "Resumo do mês")
    put(ws, "B2", "=IF('Orçamento do Mês'!B2=\"\",\"\",'Orçamento do Mês'!B2)", "calc", bold=True)
    hdr(ws, 4, 1, ["Indicador", "Previsto (R$)", "Realizado (R$)", "% da renda (realizado)"])
    O = "'Orçamento do Mês'!"
    rows = [(5, "Entradas", f"={O}B11", f"={O}C11", False),
            (6, "Gastos essenciais", f"={O}J16", f"={O}K16", True),
            (7, "Gastos ajustáveis", f"={O}J17", f"={O}K17", True),
            (8, "Gastos de escolha", f"={O}J18", f"={O}K18", True),
            (9, "Total de gastos", f"={O}D56", f"={O}E56", True)]
    for r, a, b, c, pc in rows:
        put(ws, f"A{r}", a, bold=True)
        put(ws, f"B{r}", b, "calc", BRL)
        put(ws, f"C{r}", c, "calc", BRL)
        if pc:
            put(ws, f"D{r}", f"=IF(C$5=0,0,C{r}/C$5)", "calc", PCT)
    put(ws, "A10", "Saldo do mês", bold=True)
    put(ws, "B10", "=B5-B9", "calc", BRL, bold=True)
    put(ws, "C10", "=C5-C9", "calc", BRL, bold=True)
    put(ws, "A11", "(info) Parcelas de acordos já incluídas nos gastos")
    put(ws, "B11", f"={O}D16", "calc", BRL)
    put(ws, "C11", f"={O}E16", "calc", BRL)
    section(ws, "A13", "DÍVIDAS EM ABERTO")
    CA = "'Contas Atrasadas'!"
    for r, a, fm, nf in ((14, "Dívidas listadas", f"=COUNTA({CA}B5:B34)", "0"),
                         (15, "Total atual cobrado (sem quitadas) (R$)", f"={CA}E2", BRL),
                         (16, "Com acordo fechado", f'=COUNTIF({CA}L5:L34,"Acordo fechado")', "0"),
                         (17, "Ainda sem contato", f'=COUNTIF({CA}L5:L34,"Ainda não contatei")', "0")):
        put(ws, f"A{r}", a)
        put(ws, f"B{r}", fm, "calc", nf)
    section(ws, "A19", "GASTOS DE 7 DIAS")
    G = "'Gastos 7 Dias'!"
    for r, a, fm, nf in ((20, "Total (R$)", f"={G}I8", BRL), (21, "Média por dia (R$)", f"={G}I10", BRL),
                         (22, "% essencial", f"={G}J5", PCT), (23, "% ajustável", f"={G}J6", PCT),
                         (24, "% escolha", f"={G}J7", PCT)):
        put(ws, f"A{r}", a)
        put(ws, f"B{r}", fm, "calc", nf)
    section(ws, "A26", "RESERVA")
    M = "'Metas e Reserva'!"
    put(ws, "A27", "Valor guardado (R$)")
    put(ws, "B27", f"={M}B18", "calc", BRL)
    put(ws, "A28", "Degrau atual")
    put(ws, "B28", f'=IF({M}B17=0,"Preencha o orçamento",IF({M}B18>={M}B23,"Degrau 3 atingido",'
        f'IF({M}B18>={M}B22,"Degrau 2 atingido",IF({M}B18>={M}B21,"Degrau 1 atingido","Ainda no começo"))))', "calc")
    section(ws, "A30", "LEITURA DO MÊS")
    ws.merge_cells("A31:D33")
    put(ws, "A31", f'=IF({O}C11=0,"Preencha as entradas realizadas do mês.",IF(C10<0,"Os gastos passaram das entradas '
        'neste mês. Comece olhando Escolha e Ajustável.","As entradas cobriram os gastos registrados neste mês."))',
        bold=True, wrap=True)
    ws["A31"].fill = fill(CALC)
    ws.conditional_formatting.add("B10:C10", CellIsRule(operator="lessThan", formula=["0"], fill=fill("FFC9C9")))
    ws.conditional_formatting.add("B10:C10", CellIsRule(operator="greaterThanOrEqual", formula=["0"], fill=fill("D3F9D8")))
    ws.conditional_formatting.add("D6:D9", DataBarRule(start_type="num", start_value=0, end_type="num",
                                                       end_value=1, color="4DABF7"))
    ws.conditional_formatting.add("B17", CellIsRule(operator="greaterThan", formula=["0"], fill=fill(AMBER)))
    widths(ws, {"A": 46, "B": 20, "C": 20, "D": 24, "E": 3})
    ch = PieChart()
    ch.title = "Gastos realizados por categoria"
    ch.add_data(Reference(ws, min_col=3, min_row=6, max_row=8), titles_from_data=False)
    ch.set_categories(Reference(ws, min_col=1, min_row=6, max_row=8))
    ch.height, ch.width = 9, 13
    ws.add_chart(ch, "F4")
    return ws


# ---------------------------------------------------------------- Exemplo Preenchido
def sheet_exemplo(wb):
    ws = wb.create_sheet("Exemplo Preenchido")
    ws.merge_cells("A1:I1")
    put(ws, "A1", "EXEMPLO FICTÍCIO. Os dados abaixo foram inventados para ilustrar o método e não representam "
        "ninguém. Não digite nesta aba: use as outras.", bold=True, wrap=True)
    ws["A1"].fill = fill(AMBER)
    ws.row_dimensions[1].height = 36
    section(ws, "A2", "1. Gastos de 7 dias")
    hdr(ws, 3, 1, ["Data", "Descrição", "Valor (R$)", "Classificação", "Forma de pagamento"])
    for i, (d, desc, v, cl, fp) in enumerate(EX_GASTOS):
        r = 4 + i
        put(ws, f"A{r}", d, None, DATE)
        put(ws, f"B{r}", desc)
        put(ws, f"C{r}", v, None, BRL)
        put(ws, f"D{r}", cl)
        put(ws, f"E{r}", fp)
    for r, n in ((19, "Essencial"), (20, "Ajustável"), (21, "Escolha")):
        put(ws, f"B{r}", n, bold=True)
        put(ws, f"C{r}", f"=SUMIF($D$4:$D$17,B{r},$C$4:$C$17)", "calc", BRL)
    put(ws, "B22", "Total", bold=True)
    put(ws, "C22", "=SUM(C4:C17)", "calc", BRL)
    put(ws, "B23", "Média por dia", bold=True)
    put(ws, "C23", "=C22/7", "calc", BRL)
    # bloco 2
    section(ws, "A27", "2. Orçamento do mês (Março/2027)")
    hdr(ws, 28, 1, ["Item", "Bloco", "Categoria", "Previsto", "Realizado", "Diferença"])
    put(ws, "A29", "Salário líquido")
    put(ws, "D29", 1850, None, BRL)
    put(ws, "E29", 1850, None, BRL)
    put(ws, "A30", "Renda extra / bicos")
    put(ws, "D30", 250, None, BRL)
    put(ws, "E30", 180, None, BRL)
    put(ws, "A31", "Total de entradas", bold=True)
    put(ws, "D31", "=SUM(D29:D30)", "calc", BRL)
    put(ws, "E31", "=SUM(E29:E30)", "calc", BRL)
    items = [("Parcelas de acordos", "Fixo", "Essencial", 150, 150)] + EX_ORC
    items[1:2] = [("Aluguel", "Fixo", "Essencial", 650, 650)]
    for i, (it, b, c, p, rr) in enumerate(items):
        r = 33 + i
        put(ws, f"A{r}", it)
        put(ws, f"B{r}", b)
        put(ws, f"C{r}", c)
        put(ws, f"D{r}", p, None, BRL)
        put(ws, f"E{r}", rr, None, BRL)
        put(ws, f"F{r}", round(p - rr, 2), None, BRL)
    last = 33 + len(items) - 1
    put(ws, f"A{last + 1}", "Total de gastos", bold=True)
    put(ws, f"D{last + 1}", f"=SUM(D33:D{last})", "calc", BRL)
    put(ws, f"E{last + 1}", f"=SUM(E33:E{last})", "calc", BRL)
    put(ws, f"F{last + 1}", f"=D{last + 1}-E{last + 1}", "calc", BRL)
    put(ws, f"A{last + 2}", "Saldo (entradas − gastos)", bold=True)
    put(ws, f"D{last + 2}", f"=D31-D{last + 1}", "calc", BRL)
    put(ws, f"E{last + 2}", f"=E31-E{last + 1}", "calc", BRL)
    r0 = last + 6
    section(ws, f"A{r0 - 1}", "3. Contas atrasadas")
    hdr(ws, r0, 1, ["Nº", "Credor", "Tipo", "Valor original", "Valor atual", "Prioridade", "Ordem", "Status",
                    "Parcela do acordo"])
    contas = [(1, "Loja de móveis", "Loja/Crediário", 800, 1150, 2, 2, "Acordo fechado", 150),
              (2, "Companhia de energia", "Energia/Água/Gás", 210, 236.5, 1, 1, "Proposta recebida", None),
              (3, "Cartão do banco X", "Cartão de crédito", 1400, 2380, 2, 3, "Pedi informações", None)]
    for i, row in enumerate(contas):
        for j, v in enumerate(row):
            put(ws, f"{L(1 + j)}{r0 + 1 + i}", v, None, BRL if j in (3, 4, 8) else None)
    put(ws, f"A{r0 + 5}", "No acordo da loja: valor do acordo 900,00 em 6 parcelas de 150,00. Dívidas e credores são "
        "inventados.", italic=True)
    r1 = r0 + 8
    section(ws, f"A{r1 - 1}", "4. Metas e reserva")
    hdr(ws, r1, 1, ["Meta", "Valor alvo", "Já guardado", "Aporte mensal"])
    for i, (m, a, g, ap) in enumerate([("Fechar o Degrau 1 da reserva", 450.33, 60, 40),
                                       ("Quitar a conta de energia atrasada", 236.5, 0, 50)]):
        r = r1 + 1 + i
        put(ws, f"A{r}", m)
        for col, v in zip("BCD", (a, g, ap)):
            put(ws, f"{col}{r}", v, None, BRL)
    put(ws, f"A{r1 + 4}", "Gasto mensal essencial (realizado)")
    put(ws, f"B{r1 + 4}", 1801.30, None, BRL)
    put(ws, f"A{r1 + 5}", "Valor já guardado")
    put(ws, f"B{r1 + 5}", 60, None, BRL)
    widths(ws, {"A": 38, "B": 28, "C": 22, "D": 18, "E": 20, "F": 14, "G": 10, "H": 20, "I": 18})
    ws.sheet_properties.tabColor = AMBER
    return ws


# ---------------------------------------------------------------- main
def build(out, example=False):
    wb = Workbook()
    wb.remove(wb.active)
    sheet_comece(wb)
    sheet_gastos(wb, example)
    sheet_orc(wb, example)
    sheet_contas(wb, example)
    sheet_perg(wb)
    sheet_metas(wb, example)
    sheet_resumo(wb)
    sheet_exemplo(wb)
    sheet_listas(wb)
    for ws in wb.worksheets:
        if ws.title not in ("Contas Atrasadas", "Perguntas ao Credor"):
            ws.page_setup.orientation = "portrait"
        ws.sheet_properties.tabColor = ws.sheet_properties.tabColor or PETROL
    wb.active = 0
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    wb.save(out)
    return out


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    out = args[0] if args else DEFAULT_OUT
    print(build(out, "--com-exemplo" in sys.argv))
