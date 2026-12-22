"""Shorts de história no molde do vídeo de referência (23h47 v2): novas cenas para os vídeos 2 e 3.

Reaproveita o renderizador v2 (câmera, cor, legenda palavra por palavra, contadores, áudio) e só
acrescenta cenários desenhados em código, vozes novas e efeitos novos. Sem clipes nem marcas de terceiros.

Vozes no JSON (campo "voz") e o tratamento de áudio que cada uma recebe (ver r2.preparar_clip):
  narrador / narradora -> sem filtro      pensamento -> baixo, rápido, com eco
  notificacao / atendente / golpista -> voz de telefone/sistema (passa-faixa)
  mae / colega / esposa -> leve passa-baixa

Uso: igual ao render_historia2.py
  python scripts/render_historia3.py <spec.json> --lista | --preview | [--tempo 1.0]
"""
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_historia as rh  # noqa: E402
import render_historia2 as r2  # noqa: E402
from render_historia import (F, INK, WHITE, YEL, RED, GREEN, SKIN, W, H, SR, cabeca, celular, ease_out,  # noqa: E402
                             glow, pop, texto_bloco)
from render_historia2 import camiseta, chip, dedo  # noqa: E402

CAB_F = (58, 38, 32)        # cabelo da protagonista (vídeo 2)
CAB_GRIS = (176, 176, 182)  # cabelo da colega
CAB_M = (40, 30, 30)        # cabelo dos homens
COLETE = (206, 66, 66)
AZUL = (70, 110, 190)
VERDE_ESC = (24, 120, 80)

r2.TINT["frio"] = r2._tint((232, 246, 250), .30)

# ------------------------------------------------------------------ voz / efeitos
_VOZ = {"narradora": "narrador", "atendente": "notificacao", "golpista": "notificacao", "colega": "mae", "esposa": "mae"}
_prep = r2.preparar_clip
r2.preparar_clip = lambda mp3, voz, tempo: _prep(mp3, _VOZ.get(voz, voz), tempo)

_fx = rh.fx


def _fx3(nome):
    t = lambda s: np.arange(int(SR * s)) / SR
    if nome == "bipe":
        x = t(.09)
        return .35 * np.sin(2 * np.pi * 1850 * x) * np.exp(-x * 14)
    if nome == "batida":
        x = t(.35)
        return .9 * np.sin(2 * np.pi * 70 * x) * np.exp(-x * 14)
    if nome == "espera":                                # música de espera: três notas de caixinha, curta
        out = np.zeros(int(SR * 2.4), np.float32)
        for i, fr in enumerate((523.3, 659.3, 783.99, 659.3, 523.3, 392.0)):
            nt = r2.nota(fr, .5, .25)
            p0 = int(i * .38 * SR)
            out[p0:p0 + len(nt)] += nt[:len(out) - p0]
        return out * .55
    if nome == "pagina":                                # folha de calendário virando (estalo curto, sem chiado)
        x = t(.18)
        return .3 * np.sin(2 * np.pi * 260 * x) * np.exp(-x * 30)
    if nome == "carro":                                  # passagem suave e grave (tom, sem ruído/chiado)
        x = t(2.2)
        return .12 * np.sin(2 * np.pi * (70 + 18 * np.sin(np.pi * x / 2.2)) * x) * np.sin(np.pi * x / 2.2) ** 2
    return _fx(nome)


rh.fx = _fx3


# ------------------------------------------------------------------ pessoas
def mulher(d, cx, cy, r, olhos="normal", boca="neutra", cabelo=CAB_F, cor=COLETE, costas=False, oculos=False,
           olhar=(0, 0), corpo=True, cracha=True):
    if corpo:
        camiseta(d, cx, cy + r * 1.05, r * 3.1, r * 2.6, cor)
        if cracha:
            d.rounded_rectangle((cx - r * 1.2, cy + r * 1.75, cx - r * .5, cy + r * 2.3), radius=6, fill=WHITE, outline=INK, width=4)
            d.line((cx - r * 1.1, cy + r * 1.95, cx - r * .6, cy + r * 1.95), fill=INK, width=4)
    d.ellipse((cx - r * 1.12, cy - r * 1.12, cx + r * 1.12, cy + r * .9), fill=cabelo, outline=INK, width=8)      # cabelo comprido:
    for sgn in (-1, 1):                                                                                          # topo + duas mechas
        xa, xb = sorted((cx + sgn * r * 1.12, cx + sgn * r * .72))
        d.rounded_rectangle((xa, cy - r * .1, xb, cy + r * 1.55), radius=int(r * .2), fill=cabelo, outline=INK, width=8)
    if costas:
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=cabelo, outline=INK, width=8)
        d.rounded_rectangle((cx - r * .9, cy, cx + r * .9, cy + r * 1.5), radius=int(r * .3), fill=cabelo, outline=INK, width=8)
        return
    cabeca(d, cx, cy, r, olhos, boca, cabelo, olhar=olhar)
    if oculos:
        ey = cy + r * .24
        for s in (-1, 1):
            d.ellipse((cx + s * r * .42 - r * .27, ey - r * .22, cx + s * r * .42 + r * .27, ey + r * .26), outline=INK, width=6, fill=(255, 255, 255, 60))
        d.line((cx - r * .15, ey, cx + r * .15, ey), fill=INK, width=6)


def homem(d, cx, cy, r, olhos="normal", boca="neutra", cor=(96, 132, 152), cabelo=CAB_M, olhar=(0, 0), corpo=True):
    if corpo:
        camiseta(d, cx, cy + r * 1.05, r * 3.0, r * 2.6, cor)
    cabeca(d, cx, cy, r, olhos, boca, cabelo, olhar=olhar)


def cliente(d, cx, y, cor, r=64, boca="neutra"):
    camiseta(d, cx, y + r * 1.0, r * 2.4, r * 2.2, cor)
    cabeca(d, cx, y, r, boca=boca, cabelo=(80, 60, 50) if cx % 2 else (30, 30, 36))
    d.rounded_rectangle((cx - 62, y + r * 2.0, cx + 62, y + r * 2.0 + 62), radius=10, fill=(230, 120, 60), outline=INK, width=6)
    d.arc((cx - 62, y + r * 1.6, cx + 62, y + r * 2.5), 180, 360, fill=INK, width=6)


# ------------------------------------------------------------------ mercado (vídeo 2)
PROD = [(226, 96, 86), (96, 160, 226), (240, 196, 80), (110, 190, 120), (180, 120, 200)]


def mercado_fundo(d):
    d.rectangle((0, 0, W, H), fill=(222, 234, 230))
    d.rectangle((0, 0, W, 110), fill=(246, 250, 246))
    for x in range(40, W, 260):
        d.rounded_rectangle((x, 22, x + 190, 70), radius=10, fill=(255, 255, 255), outline=(190, 200, 196), width=4)
    for row, y in enumerate((330, 560)):
        d.rectangle((0, y + 150, W, y + 176), fill=(150, 130, 110), outline=INK, width=5)
        for i in range(16):
            h = 90 + ((i * 37) % 50)
            d.rectangle((i * 70 + 8, y + 150 - h, i * 70 + 66, y + 150), fill=PROD[(i + row * 2) % 5], outline=INK, width=4)
    d.rounded_rectangle((880, 190, 1060, 250), radius=12, fill=(40, 120, 90), outline=INK, width=5)
    d.text((970, 220), "MERCADO", font=F(34), fill=WHITE, anchor="mm")
    d.rectangle((0, 1330, W, H), fill=(188, 196, 196))
    for x in range(-200, W + 200, 180):
        d.line((x, 1330, x - 120, H), fill=(160, 168, 168), width=4)
    d.line((0, 1330, W, 1330), fill=INK, width=8)


def mercado_balcao(d, t):
    d.rectangle((0, 1150, W, 1330), fill=(100, 112, 130), outline=INK, width=8)
    d.rectangle((0, 1110, W, 1160), fill=(54, 56, 64), outline=INK, width=6)
    for i in range(5):
        x = ((i * 230 + t * 120) % 1300) - 100
        d.rounded_rectangle((x, 1060, x + 110, 1110), radius=10, fill=PROD[i % 5], outline=INK, width=5)
    d.rounded_rectangle((800, 950, 1030, 1120), radius=14, fill=(84, 92, 110), outline=INK, width=7)
    d.rectangle((830, 970, 1000, 1040), fill=(120, 200, 150), outline=INK, width=5)


def borda_desfocada(im):
    if not hasattr(borda_desfocada, "m"):
        small = Image.new("L", (270, 480))
        px = small.load()
        for y in range(480):
            for x in range(270):
                v = max(0, math.hypot((x - 135) / 135, (y - 240) / 240) - .42) / .58
                px[x, y] = min(255, int(255 * v ** 1.1))
        borda_desfocada.m = small.resize((W, H), Image.BILINEAR)
    return Image.composite(im.filter(ImageFilter.GaussianBlur(24)), im, borda_desfocada.m)


def c_caixa(im, d, t, sc):
    if t < 1.0:                                              # close no bolso vibrando
        d.rectangle((0, 0, W, H), fill=COLETE)
        celular(d, 540 + math.sin(t * 85) * 14, 760, 360, 640, (20, 32, 48))
        d.text((540, 450), "Número", font=F(56), fill=WHITE, anchor="mm")
        d.text((540, 520), "desconhecido", font=F(56), fill=WHITE, anchor="mm")
        d.rounded_rectangle((150, 700, 930, 1300), radius=50, fill=(190, 56, 56), outline=INK, width=9)
        d.line((150, 790, 930, 790), fill=INK, width=8)
        return "frio"
    mercado_fundo(d)
    for cx, cor in ((150, (96, 160, 110)), (390, (214, 170, 70))):
        cliente(d, cx, 960, cor, boca="preocupado" if cx > 300 else "neutra")
    mulher(d, 650, 730, 130, olhos="susto", boca="preocupado", olhar=(-10, 6))
    mercado_balcao(d, t)
    return "frio"


def c_costas(im, d, t, sc):
    u = t / sc["dur_real"]
    if .55 <= u < .78:                                       # corte: cliente impaciente
        d.rectangle((0, 0, W, H), fill=(214, 226, 222))
        homem(d, 540, 820, 230, olhos="normal", boca="preocupado", cor=(150, 110, 70), olhar=(0, 0))
        d.line((300, 720, 460, 740), fill=INK, width=14)                      # sobrancelha brava
        d.line((780, 720, 620, 740), fill=INK, width=14)
        d.rounded_rectangle((760, 1180, 1000, 1330), radius=34, fill=SKIN, outline=INK, width=8)   # pulso com relógio
        d.ellipse((800, 1200, 960, 1360), fill=(240, 240, 240), outline=INK, width=8)
        d.line((880, 1280, 880, 1228), fill=INK, width=8)
        d.line((880, 1280, 920, 1296), fill=INK, width=8)
        return "frio"
    mercado_fundo(d)
    for cx, cor in ((150, (96, 160, 110)), (390, (214, 170, 70))):
        cliente(d, cx, 960, cor, boca="preocupado")
    mulher(d, 650, 730, 130, costas=True)
    d.line((800, 960, 780, 800), fill=COLETE, width=54)                         # braço até o ouvido
    d.rounded_rectangle((750, 650, 812, 800), radius=20, fill=(20, 32, 48), outline=INK, width=7)
    d.ellipse((730, 780, 830, 880), fill=SKIN, outline=INK, width=6)
    mercado_balcao(d, t)
    return "frio"


def c_ligacao(im, d, t, sc):
    d.rectangle((0, 0, W, H), fill=(206, 220, 214))
    cx, cy, r = 430, 1000, 330
    mulher(d, cx, cy, r, olhos="susto", boca="preocupado", olhar=(math.sin(t * 2) * 8, 12), cracha=False)
    x = cx + r + 70
    d.rounded_rectangle((x - 70, cy - 240, x + 70, cy + 200), radius=40, fill=(20, 32, 48), outline=INK, width=8)
    d.ellipse((x - 100, cy - 10, x + 50, cy + 170), fill=SKIN, outline=INK, width=7)
    chip(d, 540, 330, "Jurídico · Número desconhecido", F(44), (255, 255, 255))
    for fr, txt, y in zip(sc["txt_frac"], ("PROCESSO NO SEU CPF", "OFICIAL DE JUSTIÇA"), (470, 590)):
        if t >= fr * sc["dur_real"]:
            k = pop((t - fr * sc["dur_real"]) / .22)
            chip(d, 540, y, txt, F(int(66 * min(k, 1.1))), (255, 255, 255), ink=RED)
    return "frio"


def c_imaginada(im, d, t, sc):
    dur = sc["dur_real"]
    if t < .45 or t > dur - .45:                             # entra e sai do caixa, desfocado
        mercado_fundo(d)
        mulher(d, 650, 730, 130, olhos="susto", boca="preocupado")
        mercado_balcao(d, t)
        im.paste(im.filter(ImageFilter.GaussianBlur(30 * (1 - t / .45 if t < .45 else (t - (dur - .45)) / .45))))
        return "frio"
    d.rectangle((0, 0, W, H), fill=(240, 226, 196))
    d.rounded_rectangle((90, 280, 990, 1300), radius=12, fill=(255, 244, 214), outline=INK, width=10)       # batente / porta aberta
    d.polygon([(90, 280), (300, 330), (300, 1250), (90, 1300)], fill=(150, 100, 64), outline=INK)
    d.rectangle((0, 1300, W, H), fill=(200, 170, 130))
    for x, cor in ((520, (240, 190, 70)), (700, (110, 170, 110))):                                           # as crianças
        camiseta(d, x, 1040, 150, 190, cor)
        cabeca(d, x, 990, 62, olhos="cima", boca="sorriso", cabelo=(70, 50, 40))
    homem(d, 830, 840, 76, boca="neutra", cor=(36, 38, 56), corpo=False)                                      # homem de terno
    d.rounded_rectangle((760, 920, 900, 1290), radius=18, fill=(36, 38, 56), outline=INK, width=7)
    d.polygon([(830, 925), (812, 1000), (830, 1090), (848, 1000)], fill=RED, outline=INK)
    im.paste(borda_desfocada(im))
    return "manha"


def pix340(d, t):
    d.rectangle((0, 0, W, H), fill=(214, 226, 222))
    s = celular(d, 540, 900, 640, 1100, (238, 244, 250))
    cx = (s[0] + s[2]) / 2
    d.rounded_rectangle((s[0], s[1], s[2], s[1] + 130), radius=40, fill=GREEN)
    d.text((cx, s[1] + 70), "Pix", font=F(70), fill=WHITE, anchor="mm")
    d.text((cx, s[1] + 230), "Valor a pagar", font=F(36, False), fill=(90, 100, 110), anchor="mm")
    d.text((cx, s[1] + 340), "R$ 340,00", font=F(110), fill=INK, anchor="mm")
    chip(d, cx, s[1] + 460, "CUSTAS", F(54), (255, 236, 160))
    if int(t * 4) % 2 == 0:
        chip(d, cx, s[1] + 590, "AGORA", F(70), (255, 255, 255), ink=RED)
    by = s[3] - 200
    d.rounded_rectangle((s[0] + 50, by, s[2] - 50, by + 120), radius=40, fill=GREEN, outline=INK, width=6)
    d.text((cx, by + 60), "Confirmar", font=F(60), fill=WHITE, anchor="mm")
    dedo(d, cx + 40 + math.sin(t * 38) * 3, by + 80, 380)


def c_pix340(im, d, t, sc):
    if int(t / 1.0) % 2 == 0 or t > sc["dur_real"] - .5:
        d.rectangle((0, 0, W, H), fill=(214, 226, 222))
        mulher(d, 540, 900, 300, olhos="susto", boca="susto", olhar=(math.sin(t * 3) * 6, 18))
        return "frio"
    pix340(d, t)
    return "frio"


def c_colega(im, d, t, sc):
    mercado_fundo(d)
    mulher(d, 540, 880, 250, olhos="normal", boca="neutra", cabelo=CAB_GRIS, cor=AZUL, oculos=True)
    d.line((350, 800, 480, 820), fill=INK, width=14)                                # sobrancelhas firmes
    d.line((730, 800, 600, 820), fill=INK, width=14)
    d.rectangle((0, 1380, W, 1420), fill=(100, 112, 130))
    return "frio"


# ------------------------------------------------------------------ copa, noite, atende, kit, final (vídeo 2)
def c_copa(im, d, t, sc):
    dur = sc["dur_real"]
    d.rectangle((0, 0, W, H), fill=(218, 212, 198))
    d.rectangle((0, 1250, W, H), fill=(170, 150, 126))
    d.line((0, 1250, W, 1250), fill=INK, width=8)
    d.rounded_rectangle((680, 300, 1000, 640), radius=14, fill=(190, 226, 240), outline=INK, width=8)          # janela
    d.line((840, 300, 840, 640), fill=INK, width=6)
    d.rounded_rectangle((40, 1180, 520, 1290), radius=16, fill=(236, 236, 236), outline=INK, width=7)           # marmita
    d.ellipse((70, 1160, 300, 1230), fill=(250, 246, 230), outline=INK, width=5)
    d.ellipse((290, 1160, 480, 1230), fill=(110, 70, 50), outline=INK, width=5)
    s = celular(d, 600, 790, 640, 1020, (246, 248, 252))
    cx = (s[0] + s[2]) / 2
    d.text((cx, s[1] + 70), "Checklist antigolpe", font=F(46), fill=INK, anchor="mm")
    for i, (tx, fr) in enumerate(zip(["Ameaça de oficial", "Taxa pra suspender", "Pix pra pessoa física"], sc["itens_frac"])):
        ti = fr * dur
        a = ease_out((t - (ti - .3)) / .25)
        if a <= 0:
            continue
        y = s[1] + 150 + i * 140 + (1 - a) * 40
        d.rounded_rectangle((s[0] + 30, y, s[2] - 30, y + 115), radius=28, fill=(236, 240, 246), outline=INK, width=5)
        d.text((s[0] + 55, y + 58), tx, font=F(38), fill=INK, anchor="lm")
        k = pop((t - ti) / .22) if t >= ti else 0
        if k:
            r = 36 * k
            xx, yy = s[2] - 80, y + 58
            d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=RED, outline=INK, width=5)
            d.line((xx - r * .45, yy - r * .45, xx + r * .45, yy + r * .45), fill=WHITE, width=8)
            d.line((xx - r * .45, yy + r * .45, xx + r * .45, yy - r * .45), fill=WHITE, width=8)
    ts = sc["stamp_frac"] * dur
    if t >= ts:
        k = pop((t - ts) / .25)
        st = Image.new("RGBA", (640, 180), (0, 0, 0, 0))
        sd = ImageDraw.Draw(st)
        sd.rounded_rectangle((8, 8, 632, 172), radius=24, fill=(255, 255, 255, 235), outline=RED, width=12)
        sd.text((320, 92), "ERA GOLPE", font=F(100), fill=RED, anchor="mm")
        st = st.rotate(8, expand=True, resample=Image.BICUBIC).resize((int(640 * k * 1.1), int(190 * k * 1.1)))
        im.paste(st, (int(600 - st.width / 2), int(930 - st.height / 2)), st)
    if t >= sc["preso_frac"] * dur:
        d.rounded_rectangle((70, 1040, 1010, 1350), radius=36, fill=(255, 255, 255, 245), outline=RED, width=10)
        texto_bloco(d, 540, 1070, "NINGUÉM VAI PRESO POR DÍVIDA DE CARTÃO", F(70), 820, RED, 82)
    mulher(d, 160, 1000, 96, olhos="cima", boca="neutra", cor=COLETE)
    return "manha"


def c_noite_cozinha(im, d, t, sc):
    d.rectangle((0, 0, W, H), fill=(236, 200, 128))
    glow(d, 540, 560, 760, (255, 226, 150), 14)
    d.rectangle((0, 1260, W, H), fill=(150, 104, 66))
    d.line((0, 1260, W, 1260), fill=INK, width=8)
    d.rounded_rectangle((60, 760, 560, 1000), radius=30, fill=(150, 90, 100), outline=INK, width=8)               # sofá com as crianças dormindo
    for x in (210, 380):
        d.ellipse((x - 52, 840, x + 52, 944), fill=SKIN, outline=INK, width=6)
        d.arc((x - 24, 880, x + 24, 916), 10, 170, fill=INK, width=5)
    d.rounded_rectangle((60, 900, 560, 1000), radius=20, fill=(110, 150, 190), outline=INK, width=8)
    d.rounded_rectangle((40, 1170, 1040, 1330), radius=18, fill=(170, 120, 80), outline=INK, width=8)             # mesa
    mulher(d, 330, 1010, 120, olhos="cima", boca="sorriso", cor=(150, 110, 150), cracha=False)
    s = celular(d, 760, 960, 440, 780, (250, 252, 255))
    d.rectangle((s[0], s[1] + 10, s[2], s[1] + 90), fill=(70, 150, 110))
    d.text(((s[0] + s[2]) / 2, s[1] + 50), "Minhas dívidas", font=F(38), fill=WHITE, anchor="mm")
    for i, (nome, fr) in enumerate((("Cartão da loja", .25), ("Cartão do banco", .45), ("Conta atrasada", .65))):
        if t >= fr * sc["dur_real"]:
            y = s[1] + 120 + i * 150
            k = ease_out((t - fr * sc["dur_real"]) / .3)
            d.rounded_rectangle((s[0] + 18, y, s[2] - 18, y + 125), radius=20, fill=(232, 238, 244), outline=INK, width=4)
            d.text((s[0] + 36, y + 35), nome, font=F(34), fill=INK, anchor="lm")
            d.text((s[0] + 36, y + 90), "valor R$ ___", font=F(30, False), fill=(90, 100, 110), anchor="lm")
            d.ellipse((s[2] - 100, y + 28, s[2] - 38, y + 90), fill=YEL, outline=INK, width=5)
            d.text((s[2] - 69, y + 60), str(i + 1), font=F(38), fill=INK, anchor="mm")
    chip(d, 540, 400, "Nome · valor · ordem", F(52), (255, 255, 255))
    return "quente"


def c_atende(im, d, t, sc):
    mercado_fundo(d)
    cliente(d, 170, 960, (96, 160, 110), boca="sorriso")
    mulher(d, 650, 700, 130, olhos="normal", boca="sorriso")
    x, y = 930 + math.sin(t * 70) * (6 if t < 1.6 else 0), 820
    d.rounded_rectangle((x - 50, y - 90, x + 50, y + 90), radius=20, fill=(20, 32, 48), outline=INK, width=7)
    d.ellipse((x - 60, y + 40, x + 60, y + 140), fill=SKIN, outline=INK, width=6)
    mercado_balcao(d, t)
    if t >= sc["txt_frac"] * sc["dur_real"]:
        d.rounded_rectangle((70, 330, 1010, 640), radius=36, fill=(255, 255, 255, 245), outline=INK, width=8)
        texto_bloco(d, 540, 360, "ESSES DADOS EU NÃO PASSO POR TELEFONE", F(70), 820, INK, 82)
    return "frio"


def c_kit2(im, d, t, sc):
    d.rectangle((0, 0, W, H), fill=(252, 232, 196))
    e = ease_out(t / .4)
    s = celular(d, 330, 1010 + (1 - e) * 60, 420, 700, (250, 250, 252))
    d.rectangle((s[0], s[1] + 10, s[2], s[1] + 190), fill=(20, 50, 90))
    texto_bloco(d, (s[0] + s[2]) / 2, s[1] + 40, "KIT NEGOCIE SEM GOLPE", F(40), 330, YEL, 48)
    for i in range(6):
        d.rounded_rectangle((s[0] + 30, s[1] + 230 + i * 62, s[2] - 30 - (i % 3) * 50, s[1] + 256 + i * 62), radius=8, fill=(206, 214, 228))
    x0, y0 = 600, 700 + (1 - e) * 60
    d.rounded_rectangle((x0, y0, x0 + 420, y0 + 520), radius=18, fill=WHITE, outline=INK, width=8)
    d.rectangle((x0, y0, x0 + 420, y0 + 80), fill=(70, 150, 110))
    d.text((x0 + 210, y0 + 40), "Planilha", font=F(44), fill=WHITE, anchor="mm")
    for r in range(5):
        for c in range(3):
            d.rectangle((x0 + 20 + c * 128, y0 + 110 + r * 80, x0 + 138 + c * 128, y0 + 170 + r * 80), outline=(160, 170, 180), width=3)
    chip(d, 540, 400, sc.get("kit_titulo", "KIT NEGOCIE SEM GOLPE · PDF + PLANILHA"), F(42), YEL)
    itens = sc.get("kit_itens", ["Roteiro de ligação", "Checklist antigolpe", "Planilha simuladora"])
    for i, (tx, fr) in enumerate(zip(itens, (.25, .45, .65))):
        if t >= fr * sc["dur_real"]:
            chip(d, 540, 490 + i * 82, tx, F(38), (190, 240, 200), check=True)
    return "manha"


def c_final_salva(im, d, t, sc):
    mercado_fundo(d)
    cliente(d, 170, 960, (96, 160, 110), boca="sorriso")
    mulher(d, 650, 730, 130, olhos="normal", boca="sorriso")
    mercado_balcao(d, t)
    bob = math.sin(t * 7) * 14
    chip(d, 540, 400, "SALVA · MANDA PRA ALGUÉM", F(58), YEL)
    chip(d, 540, 1215, "LINK NO PERFIL", F(58), (255, 255, 255))
    d.polygon([(540, 1275 + bob / 2), (490, 1325 + bob / 2), (522, 1325 + bob / 2), (522, 1372), (558, 1372), (558, 1325 + bob / 2), (590, 1325 + bob / 2)], fill=YEL, outline=INK)
    return "frio"


# ------------------------------------------------------------------ vídeo 3: acordo que não cabia
TEE = (96, 132, 152)
CAB_E = (90, 56, 40)         # cabelo da esposa
ROUPA_E = (150, 110, 150)


def sala_fundo(d, cor=(226, 214, 190)):
    d.rectangle((0, 0, W, H), fill=cor)
    d.rectangle((0, 1300, W, H), fill=(176, 146, 112))
    d.line((0, 1300, W, 1300), fill=INK, width=8)
    d.rounded_rectangle((690, 320, 1000, 700), radius=14, fill=(190, 226, 240), outline=INK, width=8)
    d.line((845, 320, 845, 700), fill=INK, width=6)


def c_sofa(im, d, t, sc):
    sala_fundo(d)
    d.rounded_rectangle((40, 1000, 1040, 1340), radius=60, fill=(120, 96, 150), outline=INK, width=9)           # sofá
    d.rounded_rectangle((40, 900, 1040, 1100), radius=60, fill=(138, 112, 168), outline=INK, width=9)
    homem(d, 540, 760, 175, olhos="cima", boca="sorriso", olhar=(0, 0))
    d.line((700, 1000, 720, 760), fill=TEE, width=60)                                                         # braço com celular no ouvido
    d.rounded_rectangle((690, 600, 760, 780), radius=22, fill=(20, 32, 48), outline=INK, width=7)
    d.ellipse((670, 740, 770, 840), fill=SKIN, outline=INK, width=6)
    k = pop((t - .2) / .3)
    st = Image.new("RGBA", (860, 170), (0, 0, 0, 0))
    sd = ImageDraw.Draw(st)
    sd.rounded_rectangle((6, 6, 854, 164), radius=34, fill=(222, 248, 230, 240), outline=VERDE_ESC, width=12)
    sd.text((380, 88), "ACORDO FECHADO", font=F(72), fill=VERDE_ESC, anchor="mm")
    sd.line((772, 92, 802, 124, 840, 56), fill=VERDE_ESC, width=14, joint="curve")
    st = st.resize((int(860 * k), int(170 * k)))
    im.paste(st, (int(540 - st.width / 2), int(330 - st.height / 2)), st)
    return "manha"


def c_flash_ligacao(im, d, t, sc):
    seg = int(t / .9) % 3
    d.rectangle((0, 0, W, H), fill=(240, 220, 170))
    if seg == 0:                                              # ele assentindo
        homem(d, 540 + math.sin(t * 9) * 10, 900 + abs(math.sin(t * 9)) * 18, 260, olhos="normal", boca="sorriso")
        d.rounded_rectangle((820, 620, 920, 900), radius=28, fill=(20, 32, 48), outline=INK, width=8)
    elif seg == 1:                                            # o caderno em branco
        d.rounded_rectangle((200, 520, 880, 1380), radius=18, fill=(250, 250, 244), outline=INK, width=9)
        for y in range(620, 1340, 80):
            d.line((240, y, 840, y), fill=(190, 200, 214), width=4)
        d.line((470, 1000, 500, 1000), fill=(120, 120, 120), width=5)
        dedo(d, 700, 760, 520)
    else:                                                     # tela com a oferta
        s_ = celular(d, 540, 900, 600, 1000, (250, 250, 252))
        d.text((540, 760), "12x", font=F(150), fill=INK, anchor="mm")
        d.text((540, 930), "R$ 280", font=F(130), fill=INK, anchor="mm")
    if int(t * 4) % 2 == 0:
        chip(d, 540, 420, "SÓ HOJE!", F(80), (255, 255, 255), ink=RED)
    chip(d, 540, 540, "12x R$ 280", F(70), YEL)
    return "quente"


def c_calendario(im, d, t, sc):
    u = t / sc["dur_real"]
    mes = min(2, int(u * 3))
    d.rectangle((0, 0, W, H), fill=(236, 226, 204))
    d.rounded_rectangle((120, 340, 960, 1360), radius=24, fill=(252, 250, 244), outline=INK, width=10)
    d.rectangle((120, 340, 960, 480), fill=(200, 80, 80) if mes == 2 else (90, 140, 200))
    d.text((540, 410), ("MÊS 1", "MÊS 2", "MÊS 3")[mes], font=F(90), fill=WHITE, anchor="mm")
    for r in range(4):
        for c in range(7):
            d.rectangle((150 + c * 114, 520 + r * 100, 150 + c * 114 + 100, 520 + r * 100 + 88), outline=(200, 200, 206), width=3)
    if mes == 0:
        d.line((420, 800, 480, 880, 640, 690), fill=(30, 150, 80), width=30, joint="curve")
        chip(d, 540, 1180, "PAGO", F(70), (200, 240, 210))
    elif mes == 1:
        d.line((420, 800, 480, 880, 640, 690), fill=(220, 170, 30), width=30, joint="curve")
        chip(d, 540, 1180, "PAGO ATRASADO", F(64), (255, 240, 170))
    else:
        for i, (tx, cor, yy) in enumerate((("PARCELA", (240, 230, 210), 780), ("LUZ", (250, 240, 150), 900), ("GÁS", (200, 230, 250), 1020))):
            d.rounded_rectangle((200 + i * 40, yy, 760 + i * 40, yy + 100), radius=14, fill=cor, outline=INK, width=6)
            d.text((230 + i * 40, yy + 50), tx, font=F(52), fill=INK, anchor="lm")
        if int(t * 4) % 2 == 0:
            chip(d, 540, 1270, "VENCE HOJE", F(80), (255, 255, 255), ink=RED)
    im.paste(ImageEnhance.Color(im).enhance(1.0 - .6 * u))                      # perde cor a cada mês
    return "manha"


def c_notif_esposa(im, d, t, sc):
    t_e = sc.get("t_mae", sc["dur_real"] * .6)
    if t < t_e:
        d.rectangle((0, 0, W, H), fill=(244, 246, 250))
        d.rectangle((0, 0, W, 420), fill=RED)
        d.text((540, 290), "AVISO", font=F(120), fill=WHITE, anchor="mm", stroke_width=4, stroke_fill=INK)
        d.text((540, 650), "ACORDO", font=F(160), fill=RED, anchor="mm", stroke_width=4, stroke_fill=INK)
        d.text((540, 850), "CANCELADO", font=F(128), fill=RED, anchor="mm", stroke_width=4, stroke_fill=INK)
        d.text((540, 1040), "por falta de pagamento", font=F(64, False), fill=INK, anchor="mm")
        return "noite"
    sala_fundo(d)
    mulher(d, 540, 820, 220, olhos="normal", boca="preocupado", cabelo=CAB_E, cor=ROUPA_E, cracha=False)
    d.rounded_rectangle((120, 1180, 380, 1420), radius=10, fill=(250, 250, 244), outline=INK, width=7)           # conta de luz
    d.text((250, 1240), "LUZ", font=F(64), fill=INK, anchor="mm")
    for yy in (1300, 1340, 1380):
        d.line((150, yy, 350, yy), fill=(170, 180, 196), width=5)
    return "manha"


def c_varanda(im, d, t, sc):
    d.rectangle((0, 0, W, H), fill=(14, 22, 48))
    d.ellipse((780, 220, 900, 340), fill=(236, 236, 214), outline=INK, width=5)
    for i, (x, h) in enumerate(((20, 520), (190, 700), (360, 460), (520, 820), (720, 560), (880, 640))):
        d.rectangle((x, 1180 - h, x + 150, 1180), fill=(26, 34, 62), outline=INK, width=5)
        for yy in range(1180 - h + 40, 1150, 90):
            if (yy // 90 + i) % 3:
                d.rectangle((x + 30, yy, x + 60, yy + 40), fill=(250, 224, 130))
    d.rectangle((0, 1180, W, H), fill=(30, 28, 38))
    d.rectangle((0, 1060, W, 1100), fill=(70, 70, 86), outline=INK, width=6)                                # guarda-corpo
    for x in range(30, W, 130):
        d.rectangle((x, 1100, x + 24, 1300), fill=(70, 70, 86), outline=INK, width=4)
    camiseta(d, 540, 1360, 420, 380, TEE)
    d.ellipse((410, 1180, 670, 1440), fill=CAB_M, outline=INK, width=8)                                       # nuca
    d.rounded_rectangle((330, 1420, 520, 1520), radius=40, fill=TEE, outline=INK, width=8)                    # cotovelos nos joelhos
    d.rounded_rectangle((560, 1420, 750, 1520), radius=40, fill=TEE, outline=INK, width=8)
    return "noite"


def c_mesa_planilha(im, d, t, sc):
    d.rectangle((0, 0, W, H), fill=(246, 226, 168))
    d.rectangle((0, 1250, W, H), fill=(196, 150, 104))
    d.line((0, 1250, W, 1250), fill=INK, width=8)
    d.rounded_rectangle((80, 1180, 1000, 1330), radius=18, fill=(170, 120, 80), outline=INK, width=8)
    homem(d, 250, 880, 120, olhos="cima", boca="neutra")
    mulher(d, 470, 900, 108, olhos="cima", boca="neutra", cabelo=CAB_E, cor=ROUPA_E, cracha=False)
    for x in (140, 600):                                                                                       # copos americanos
        d.polygon([(x, 1110), (x + 76, 1110), (x + 66, 1190), (x + 10, 1190)], fill=(246, 246, 250), outline=INK)
        d.rectangle((x + 8, 1120, x + 68, 1140), fill=(90, 60, 40))
    s = celular(d, 800, 840, 440, 760, (250, 252, 255))
    d.rectangle((s[0], s[1] + 10, s[2], s[1] + 90), fill=(70, 150, 110))
    d.text(((s[0] + s[2]) / 2, s[1] + 50), "Meu mês", font=F(38), fill=WHITE, anchor="mm")
    for i, (nome, cor, fr) in enumerate((("Entradas", (110, 190, 130), .2), ("Essenciais", (230, 130, 110), .42), ("Margem pra imprevistos", (240, 200, 90), .64))):
        if t >= fr * sc["dur_real"]:
            y = s[1] + 150 + i * 170
            k = ease_out((t - fr * sc["dur_real"]) / .3)
            d.text((s[0] + 24, y), nome, font=F(27 if i == 2 else 34), fill=INK, anchor="lm")
            d.rounded_rectangle((s[0] + 24, y + 30, s[0] + 24 + (s[2] - s[0] - 48) * k * (.8, .6, .25)[i], y + 80), radius=14, fill=cor, outline=INK, width=4)
    return "quente"


def c_numero(im, d, t, sc):
    d.rectangle((0, 0, W, H), fill=(246, 226, 168))
    s = celular(d, 540, 900, 860, 1240, (250, 252, 255))
    cx = (s[0] + s[2]) / 2
    d.rectangle((s[0], s[1] + 10, s[2], s[1] + 120), fill=(70, 150, 110))
    d.text((cx, s[1] + 65), "Planilha simuladora", font=F(50), fill=WHITE, anchor="mm")
    d.text((cx, s[1] + 260), "DISPONÍVEL", font=F(70), fill=INK, anchor="mm")
    d.text((cx, s[1] + 345), "PRA DÍVIDAS", font=F(70), fill=INK, anchor="mm")
    if t >= .5:
        k = pop((t - .5) / .3)
        d.rounded_rectangle((s[0] + 50, s[1] + 430, s[2] - 50, s[1] + 640), radius=36, fill=(200, 240, 214), outline=VERDE_ESC, width=10)
        d.text((cx, s[1] + 535), "R$ 150", font=F(int(190 * min(k, 1.1))), fill=VERDE_ESC, anchor="mm")
    if t >= 1.6:
        d.text((cx, s[1] + 760), "PARCELA: R$ 280", font=F(84), fill=RED, anchor="mm")
        d.line((cx - 360, s[1] + 760, cx + 360, s[1] + 760), fill=RED, width=12)
    return "quente"


def c_contraproposta(im, d, t, sc):
    d.rectangle((0, 0, W, H), fill=(246, 226, 168))
    d.rectangle((0, 1250, W, H), fill=(196, 150, 104))
    d.line((0, 1250, W, 1250), fill=INK, width=8)
    homem(d, 330, 900, 135, olhos="cima", boca="neutra")
    mulher(d, 200, 770, 100, olhos="cima", boca="neutra", cabelo=CAB_E, cor=ROUPA_E, cracha=False, corpo=False)
    s = celular(d, 700, 900, 520, 900, (246, 248, 252))
    d.rectangle((s[0], s[1] + 20, s[2], s[1] + 120), fill=(70, 110, 190))
    d.text(((s[0] + s[2]) / 2, s[1] + 72), "Atendimento", font=F(48), fill=WHITE, anchor="mm")
    frase = "Proponho pagar R$ 150 por mês. Pode enviar por escrito?"
    n = int(len(frase) * min(1, max(0, (t - .6) / 2.4)))
    if n:
        linhas = r2.quebra(d, frase[:n], F(34, False), 340) if hasattr(r2, "quebra") else [frase[:n]]
        h = 40 + len(linhas) * 42
        y1 = s[3] - 190
        d.rounded_rectangle((s[0] + 50, y1 - h, s[2] - 24, y1), radius=30, fill=(170, 230, 190), outline=INK, width=4)
        yy = y1 - h + 18
        for ln in linhas:
            d.text((s[0] + 70, yy), ln, font=F(34, False), fill=INK)
            yy += 42
    if t > 3.2:
        k = pop((t - 3.2) / .25)
        d.rounded_rectangle((s[0] + 60, s[3] - 140, s[2] - 60, s[3] - 50), radius=30, fill=(70, 110, 190), outline=INK, width=5)
        d.text(((s[0] + s[2]) / 2, s[3] - 95), "Enviar", font=F(int(44 * min(k, 1.15))), fill=WHITE, anchor="mm")
    if t > 2.0:
        chip(d, 540, 325, "Parcela que cabe: R$ 150", F(44), (190, 240, 200), check=True)
    if t > 3.6:
        chip(d, 540, 415, "Contraproposta por escrito", F(44), (190, 240, 200), check=True)
    return "quente"


def c_ombro(im, d, t, sc):
    d.rectangle((0, 0, W, H), fill=(250, 232, 184))
    d.rectangle((0, 1250, W, H), fill=(200, 156, 110))
    d.line((0, 1250, W, 1250), fill=INK, width=8)
    d.rounded_rectangle((690, 300, 1000, 680), radius=14, fill=(190, 226, 240), outline=INK, width=8)
    d.line((845, 300, 845, 680), fill=INK, width=6)
    homem(d, 400, 900, 170, olhos="cima", boca="sorriso")
    mulher(d, 720, 800, 130, olhos="cima", boca="sorriso", cabelo=CAB_E, cor=ROUPA_E, cracha=False)
    d.line((650, 1100, 540, 1030), fill=ROUPA_E, width=52)                                                    # mão no ombro dele
    d.ellipse((500, 990, 580, 1070), fill=SKIN, outline=INK, width=6)
    d.rounded_rectangle((60, 1180, 1040, 1330), radius=18, fill=(170, 120, 80), outline=INK, width=8)
    return "quente"


def c_pergunta(im, d, t, sc):
    d.rectangle((0, 0, W, H), fill=(16, 24, 44))
    glow(d, 540, 800, 760, (90, 140, 230), 10)
    ps = ["QUANTO", "CABE", "NO SEU", "MÊS?"]
    y = 520
    for i, p in enumerate(ps):
        t0 = .3 + i * .55
        if t >= t0:
            k = pop((t - t0) / .25)
            d.text((540, y), p, font=F(int(170 * min(k, 1.08))), fill=YEL if i == 1 else WHITE, anchor="mm", stroke_width=6, stroke_fill=INK)
        y += 190
    if t >= 2.6:
        chip(d, 540, 1285, "Comenta CABE", F(70), (255, 255, 255))
        bob = math.sin(t * 7) * 14
        d.polygon([(540, 1380 + bob / 2), (500, 1352 + bob / 2), (524, 1352 + bob / 2), (524, 1338), (556, 1338), (556, 1352 + bob / 2), (580, 1352 + bob / 2)], fill=YEL, outline=INK)
    return "noite"


r2.CENAS.update({"caixa": c_caixa, "costas": c_costas, "ligacao": c_ligacao, "imaginada": c_imaginada, "pix340": c_pix340,
                 "colega": c_colega, "copa": c_copa, "noite-cozinha": c_noite_cozinha, "atende": c_atende, "kit2": c_kit2,
                 "final-salva": c_final_salva, "sofa": c_sofa, "flash-ligacao": c_flash_ligacao,
                 "calendario": c_calendario, "notif-esposa": c_notif_esposa, "varanda": c_varanda, "mesa-planilha": c_mesa_planilha,
                 "numero": c_numero, "contraproposta": c_contraproposta, "ombro": c_ombro, "pergunta": c_pergunta})

if __name__ == "__main__":
    r2.main()
