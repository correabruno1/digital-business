#!/usr/bin/env python3
"""Teste das fórmulas: gera cópia com o exemplo, recalcula no LibreOffice e compara com a spec."""
import subprocess
import sys
from pathlib import Path
from openpyxl import load_workbook

sys.path.insert(0, str(Path(__file__).parent))
from build_planilha import build, DEFAULT_OUT  # noqa: E402

TMP = Path("/tmp/claude-0/s/606046181084/scratchpad/xl")
TMP.mkdir(parents=True, exist_ok=True)
src = TMP / "teste.xlsx"
outdir = TMP / "calc"
outdir.mkdir(exist_ok=True)


def recalc(path):
    subprocess.run(["soffice", "--headless", "--convert-to", "xlsx", "--outdir", str(outdir), str(path)],
                   check=True, capture_output=True)
    return load_workbook(outdir / Path(path).name, data_only=True)


def check_errors(wb, label):
    bad = []
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and c.value.startswith("#"):
                    bad.append(f"{ws.title}!{c.coordinate}={c.value}")
    print(f"[{label}] células com erro: {len(bad)} {bad[:10]}")
    return not bad


build(src, True)
wb = recalc(src)
ok = check_errors(wb, "com exemplo")

EXP = {
    "Gastos 7 Dias": {"I5": 344.20, "J5": 0.675, "I6": 43.20, "J6": 0.085, "I7": 122.30, "J7": 0.24, "I8": 509.70,
                      "I9": 0, "I10": 72.81, "I11": 142.30, "I12": 14, "M5": 27.5, "M6": 37, "M7": 189.2,
                      "M8": 16.5, "M9": 51.4, "M10": 67.9, "M11": 120.2},
    "Contas Atrasadas": {"B2": 3, "E2": 3766.50, "J2": 150, "J5": 2, "J6": 1, "J7": 2, "K5": 2, "K6": 1, "K7": 3},
    "Orçamento do Mês": {"D16": 150, "J16": 1782.90, "J17": 150, "J18": 159.90, "J19": 2092.80, "K16": 1801.30,
                         "K17": 118, "K18": 226.70, "K19": 2146, "J23": 929.80, "J24": 1163, "B11": 2100,
                         "C11": 2030, "J28": 7.20, "J29": -116, "L16": 0.887, "L17": 0.058, "L18": 0.112,
                         "L19": 1.057},
    "Perguntas ao Credor": {"E4": "Companhia de energia", "F4": "Loja de móveis", "G4": "Cartão do banco X",
                            "H4": "(sem dívida)", "I4": "(sem dívida)"},
    "Metas e Reserva": {"D5": 390.33, "E5": 0.13, "G5": 10, "D6": 236.50, "G6": 5, "B17": 1801.30, "B21": 450.33,
                        "B22": 1801.30, "B23": 5403.90, "C21": 0.13, "D21": 390.33},
    "Resumo": {"B10": 7.20, "C10": -116,
               "A31": "Os gastos passaram das entradas neste mês. Comece olhando Escolha e Ajustável.",
               "B28": "Ainda no começo"},
}
fails = 0
for sh, cells in EXP.items():
    for ref, exp in cells.items():
        got = wb[sh][ref].value
        if isinstance(exp, str):
            good = got == exp
        else:
            tol = 0.0051 if (abs(exp) < 2 and exp != 0 and exp not in (1, 2)) else 0.006
            good = got is not None and abs(got - exp) <= tol
        if not good:
            fails += 1
            print(f"DIVERGE {sh}!{ref}: esperado {exp!r}, obtido {got!r}")
print(f"Comparações: {sum(len(v) for v in EXP.values())}, divergências: {fails}")

# arquivo de entrega (vazio): sem erros também
build(DEFAULT_OUT, False)
ok2 = check_errors(recalc(DEFAULT_OUT), "entrega vazia")
sys.exit(0 if ok and ok2 and not fails else 1)
