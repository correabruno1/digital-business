"""Vídeo de HISTÓRIA (Short) com cenário desenhado em código, de acordo com o tema de cada cena.

Tudo original (Pillow + numpy + FFmpeg): personagem, celular, quarto, Pix, cozinha em sépia,
app genérico "Loja", proposta, capa do kit. Sem clipe, marca ou tela real de terceiros.

Por cena o spec define: duração mínima, tag do cenário (`cena`), fala e efeitos sonoros.
HUD fixa: contador de dívida no topo (2º contador a partir de uma cena), rodapé "História
fictícia · material educativo" e legenda grande palavra por palavra (palavra falada em amarelo).
Efeitos (vibração, notificação, erro, plim...) são sintetizados aqui; não há trilha musical.

Uso:
  python scripts/render_historia.py <spec.json> [--voz windows|eleven] [--tempo 1.3] [--preview] [--fps 30]
Saída: workspace/media/historia/<id>.mp4  (--preview: só uma folha de quadros em <id>-preview.png)
"""
import json, math, os, subprocess, sys, wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "workspace" / "scripts"))
import narrar_videos as nv  # noqa: E402

W, H = 1080, 1920
OUT = ROOT / "workspace" / "media" / "historia"
SR = 44100

INK = (18, 18, 24)
WHITE = (250, 250, 252)
YEL = (255, 205, 60)
RED = (232, 60, 60)
GREEN = (60, 200, 120)
SKIN = (244, 196, 156)
HAIR = (40, 30, 30)
GRAY_HAIR = (200, 200, 205)
HOOD = (150, 152, 160)
NIGHT = (10, 36, 50)
NIGHT2 = (16, 58, 76)
DAY = (176, 218, 232)

_fonts = {}


def F(tam, pesado=True):
    k = (tam, pesado)
    if k not in _fonts:
        for p in (f"C:/Windows/Fonts/{'seguibl' if pesado else 'seguisb'}.ttf", "C:/Windows/Fonts/arialbd.ttf"):
            if os.path.exists(p):
                _fonts[k] = ImageFont.truetype(p, tam)
                break
        else:
            _fonts[k] = ImageFont.load_default()
    return _fonts[k]


def ease_out(x):
    return 1 - (1 - min(max(x, 0.0), 1.0)) ** 3


def pop(x):  # entrada com leve "estouro"
    x = min(max(x, 0.0), 1.0)
    return 1 + 0.18 * math.sin(x * math.pi) if x < 1 else 1.0


def quebra(d, texto, f, largura):
    linhas, atual = [], ""
    for w in texto.split():
        t = (atual + " " + w).strip()
        if d.textlength(t, font=f) <= largura:
            atual = t
        else:
            linhas.append(atual)
            atual = w
    linhas.append(atual)
    return linhas


def texto_bloco(d, cx, y, texto, f, largura, fill, lh=None, stroke=0, sfill=INK):
    lh = lh or int(f.size * 1.2)
    for ln in quebra(d, texto, f, largura):
        d.text((cx, y), ln, font=f, fill=fill, anchor="ma", stroke_width=stroke, stroke_fill=sfill)
        y += lh
    return y


def glow(d, cx, cy, r, cor, a=14, passos=6):
    for i in range(passos):
        rr = r * (1 - i / passos)
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(*cor, a))


def sepia(im, box):
    reg = ImageOps.colorize(im.crop(box).convert("L"), black=(38, 24, 12), white=(245, 226, 186), mid=(150, 110, 70))
    im.paste(reg, box[:2])


# ------------------------------------------------------------------ personagem
def cabeca(d, cx, cy, r, olhos="normal", boca="neutra", cabelo=HAIR, pele=SKIN, olhar=(0, 0), coque=False):
    if coque:
        d.ellipse((cx - r * .38, cy - r * 1.3, cx + r * .38, cy - r * .62), fill=cabelo, outline=INK, width=7)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=pele, outline=INK, width=8)
    d.chord((cx - r - 3, cy - r - 3, cx + r + 3, cy + r + 3), 192, 348, fill=cabelo, outline=INK, width=8)
    ey = cy + r * .12
    for s in (-1, 1):
        x = cx + s * r * .40
        if olhos == "susto":
            d.ellipse((x - r * .21, ey - r * .25, x + r * .21, ey + r * .25), fill=WHITE, outline=INK, width=5)
            d.ellipse((x - r * .08 + olhar[0], ey - r * .08 + olhar[1], x + r * .08 + olhar[0], ey + r * .08 + olhar[1]), fill=INK)
            d.line((x - r * .26, ey - r * (.40 if s < 0 else .50), x + r * .26, ey - r * (.50 if s < 0 else .40)), fill=INK, width=7)
        elif olhos == "cima":
            d.ellipse((x - r * .16, ey - r * .17, x + r * .16, ey + r * .17), fill=WHITE, outline=INK, width=4)
            d.ellipse((x - r * .06, ey - r * .15, x + r * .06, ey - r * .03), fill=INK)
        else:
            d.ellipse((x - r * .07, ey - r * .09, x + r * .07, ey + r * .09), fill=INK)
    my = cy + r * .55
    if boca == "susto":
        d.ellipse((cx - r * .14, my - r * .05, cx + r * .14, my + r * .26), fill=(90, 20, 30), outline=INK, width=5)
    elif boca == "sorriso":
        d.arc((cx - r * .34, my - r * .30, cx + r * .34, my + r * .22), 15, 165, fill=INK, width=7)
    elif boca == "preocupado":
        d.arc((cx - r * .26, my - r * .02, cx + r * .26, my + r * .30), 200, 340, fill=INK, width=7)
    else:
        d.line((cx - r * .24, my, cx + r * .24, my), fill=INK, width=7)


def moletom(d, cx, y, w, h, cor=HOOD):
    d.rounded_rectangle((cx - w / 2, y, cx + w / 2, y + h), radius=int(w * .22), fill=cor, outline=INK, width=8)
    d.ellipse((cx - w * .24, y - 24, cx + w * .24, y + w * .16), fill=tuple(int(c * .8) for c in cor), outline=INK, width=6)


def celular(d, cx, cy, w, h, tela, dx=0, dy=0):
    x0, y0, x1, y1 = cx - w / 2 + dx, cy - h / 2 + dy, cx + w / 2 + dx, cy + h / 2 + dy
    d.rounded_rectangle((x0, y0, x1, y1), radius=62, fill=(28, 30, 40), outline=INK, width=9)
    s = (x0 + 20, y0 + 20, x1 - 20, y1 - 20)
    d.rounded_rectangle(s, radius=44, fill=tela)
    return s


def chama(d, cx, cy, s, t=0):
    k = 1 + .08 * math.sin(t * 12)
    pts = [(cx, cy - 60 * s * k), (cx + 34 * s, cy - 10 * s), (cx + 40 * s, cy + 30 * s), (cx, cy + 58 * s), (cx - 40 * s, cy + 30 * s), (cx - 30 * s, cy - 14 * s)]
    d.polygon(pts, fill=(255, 140, 40), outline=INK, width=4)
    d.polygon([(cx, cy - 10 * s), (cx + 18 * s, cy + 28 * s), (cx, cy + 46 * s), (cx - 18 * s, cy + 28 * s)], fill=YEL)


# ------------------------------------------------------------------ cenas
def fundo(im, cor):
    ImageDraw.Draw(im).rectangle((0, 0, W, H), fill=cor)


def c_celular_mensagem(im, d, t, sc):
    fundo(im, NIGHT)
    d.ellipse((90, 300, 250, 460), fill=(235, 235, 210), outline=INK, width=6)          # lua
    d.ellipse((140, 280, 300, 440), fill=NIGHT)
    d.rectangle((0, 1180, W, H), fill=(58, 38, 30))                                    # criado-mudo
    d.line((0, 1180, W, 1180), fill=INK, width=9)
    dx = math.sin(t * 70) * 9 if t < .85 else 0
    dy = math.cos(t * 83) * 6 if t < .85 else 0
    glow(d, 540, 700, 760, (110, 190, 255), 12)
    s = celular(d, 540, 700, 470, 820, (16, 26, 40), dx, dy)
    if t < .9:
        d.text(((s[0] + s[2]) / 2, s[1] + 330), "23:47", font=F(120), fill=(220, 235, 250), anchor="mm")
    else:
        e = ease_out((t - .9) / .3)
        x0, y0, x1 = s[0] + 22, s[1] + 130, s[2] - 22
        y1 = y0 + 90 + 340 * e
        d.rounded_rectangle((x0, y0, x1, y1), radius=34, fill=(240, 244, 250), outline=INK, width=5)
        d.ellipse((x0 + 24, y0 + 22, x0 + 76, y0 + 74), fill=RED)
        d.text((x0 + 50, y0 + 48), "!", font=F(44), fill=WHITE, anchor="mm")
        d.text((x0 + 96, y0 + 48), "ÚLTIMO AVISO", font=F(33), fill=RED, anchor="lm")
        if e > .55:
            texto_bloco(d, (x0 + x1) / 2, y0 + 96, "Seu nome será negativado HOJE. Pague R$ 89 e libere 90% de desconto.", F(37, False), x1 - x0 - 50, INK, 46)


def c_deitado(im, d, t, sc):
    fundo(im, NIGHT)
    d.rectangle((0, 1200, W, H), fill=(40, 26, 24))
    d.line((0, 1200, W, 1200), fill=INK, width=8)
    d.line((300, 250, 330, 330), fill=NIGHT2, width=6)                                 # rachadura no teto
    d.line((330, 330, 300, 380), fill=NIGHT2, width=6)
    d.rounded_rectangle((110, 960, 970, 1110), radius=20, fill=(100, 62, 44), outline=INK, width=8)   # cama
    d.rounded_rectangle((140, 880, 950, 975), radius=30, fill=(160, 190, 210), outline=INK, width=8)   # colchão
    d.ellipse((150, 830, 440, 930), fill=WHITE, outline=INK, width=7)                                  # travesseiro
    d.rounded_rectangle((440, 840, 945, 950), radius=44, fill=(80, 104, 140), outline=INK, width=8)     # cobertor
    glow(d, 300, 790, 330, (110, 190, 255), 12)
    cabeca(d, 300, 800, 112, olhos="cima", boca="preocupado")
    # cartão da loja na mesa de cabeceira
    pulse = 1 + .03 * math.sin(t * 6)
    cx, cy = 780, 560
    d.rounded_rectangle((cx - 190 * pulse, cy - 115 * pulse, cx + 190 * pulse, cy + 115 * pulse), radius=26, fill=(230, 230, 240), outline=INK, width=7)
    d.rectangle((cx - 190 * pulse, cy - 60 * pulse, cx + 190 * pulse, cy - 20 * pulse), fill=(70, 70, 90))
    d.text((cx, cy + 50), "CARTÃO DA LOJA", font=F(32), fill=INK, anchor="mm")
    d.rounded_rectangle((cx - 175, cy + 82, cx + 175, cy + 132), radius=12, fill=RED, outline=INK, width=4)
    d.text((cx, cy + 107), "8 MESES ATRASADO", font=F(27), fill=WHITE, anchor="mm")
    for i in range(3):  # pensamento
        r = 12 + i * 8
        d.ellipse((380 + i * 70 - r, 650 - i * 40 - r, 380 + i * 70 + r, 650 - i * 40 + r), fill=(220, 230, 240, 200 if int(t * 2) % 3 >= i else 80), outline=INK, width=3)


def c_susto_relogio(im, d, t, sc):
    fundo(im, NIGHT2)
    # relógio de parede 23:52
    cx, cy, r = 830, 400, 140
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=WHITE, outline=INK, width=10)
    for i in range(12):
        a = i * math.pi / 6
        d.line((cx + (r - 26) * math.sin(a), cy - (r - 26) * math.cos(a), cx + (r - 10) * math.sin(a), cy - (r - 10) * math.cos(a)), fill=INK, width=6)
    for ang, L, wd, cor in (((11 + 52 / 60) * 30, 70, 10, INK), (52 * 6, 105, 7, INK), ((t * 6) % 360, 112, 4, RED)):
        a = math.radians(ang)
        d.line((cx, cy, cx + L * math.sin(a), cy - L * math.cos(a)), fill=cor, width=wd)
    d.text((cx, cy + r + 36), "23:52", font=F(40), fill=YEL, anchor="mm", stroke_width=3, stroke_fill=INK)
    # segunda mensagem
    e = ease_out((t - .2) / .3)
    if e > 0:
        bx0, by0 = 70, 560 + (1 - e) * 80
        d.rounded_rectangle((bx0, by0, 1010, by0 + 210), radius=40, fill=(240, 244, 250), outline=INK, width=7)
        chama(d, bx0 + 90, by0 + 105, 1.2, t)
        texto_bloco(d, 580, by0 + 40, "Oferta válida só até meia-noite", F(48), 780, INK, 58)
    # personagem assustado
    treme = math.sin(t * 40) * 3
    glow(d, 420, 1010, 360, (110, 190, 255), 10)
    moletom(d, 380, 1130, 520, 250)
    cabeca(d, 380 + treme, 970, 165, olhos="susto", boca="susto", olhar=(0, -4))
    d.line((560, 1180, 720, 1010), fill=HOOD, width=54)                                # braço
    s = celular(d, 770, 930, 220, 380, (205, 230, 255))
    d.ellipse((690, 960, 770, 1040), fill=SKIN, outline=INK, width=6)
    for i in range(3):  # suor
        sy = 800 + ((t * 120 + i * 90) % 220)
        d.ellipse((560, sy, 586, sy + 36), fill=(120, 200, 255), outline=INK, width=3)


def c_pix_flashback(im, d, t, sc):
    fb = sc.get("flashback_a_partir_de", .62) * sc["dur_real"]
    if t < fb:
        fundo(im, NIGHT2)
        glow(d, 540, 760, 700, (110, 190, 255), 10)
        s = celular(d, 540, 760, 540, 960, (238, 244, 250))
        d.rounded_rectangle((s[0], s[1], s[2], s[1] + 130), radius=40, fill=GREEN)
        d.text(((s[0] + s[2]) / 2, s[1] + 70), "Pix", font=F(70), fill=WHITE, anchor="mm")
        d.text(((s[0] + s[2]) / 2, s[1] + 240), "Valor a pagar", font=F(36, False), fill=(90, 100, 110), anchor="mm")
        d.text(((s[0] + s[2]) / 2, s[1] + 340), "R$ 89,00", font=F(110), fill=INK, anchor="mm")
        d.text(((s[0] + s[2]) / 2, s[1] + 450), "Chave: ***.***.***-**", font=F(34, False), fill=(90, 100, 110), anchor="mm")
        by = s[3] - 190
        d.rounded_rectangle((s[0] + 50, by, s[2] - 50, by + 120), radius=40, fill=GREEN, outline=INK, width=6)
        d.text(((s[0] + s[2]) / 2, by + 60), "Confirmar", font=F(60), fill=WHITE, anchor="mm")
        k = ease_out(t / 2.6)
        fy = 1500 - k * (1500 - (by + 95)) + math.sin(t * 38) * 4 * k
        fx = 560
        d.rounded_rectangle((fx - 48, fy, fx + 48, fy + 420), radius=48, fill=SKIN, outline=INK, width=7)
    else:
        u = t - fb
        fundo(im, (214, 186, 146))
        d.rectangle((0, 1180, W, H), fill=(150, 112, 82))
        d.line((0, 1180, W, 1180), fill=INK, width=8)
        d.rounded_rectangle((690, 330, 960, 640), radius=18, fill=(250, 240, 210), outline=INK, width=7)  # janela
        d.line((825, 330, 825, 640), fill=INK, width=6)
        d.line((690, 485, 960, 485), fill=INK, width=6)
        d.rounded_rectangle((520, 1020, 1030, 1200), radius=14, fill=(170, 120, 84), outline=INK, width=7)  # mesa
        d.ellipse((620, 940, 800, 1030), fill=(120, 120, 130), outline=INK, width=6)                          # panela
        moletom(d, 300, 940, 430, 380, (176, 80, 100))
        d.polygon([(190, 960), (410, 960), (440, 1320), (160, 1320)], fill=(246, 238, 220), outline=INK)    # avental
        cabeca(d, 300, 760, 150, olhos="normal", boca="sorriso", cabelo=GRAY_HAIR, coque=True)
        d.line((420, 1010, 650, 860), fill=(176, 80, 100), width=50)                                         # braço
        d.ellipse((625, 825, 695, 895), fill=SKIN, outline=INK, width=6)
        d.rounded_rectangle((650, 760, 688, 850), radius=18, fill=SKIN, outline=INK, width=5)                # dedo
        e = ease_out(u / .3)
        d.rounded_rectangle((470, 390 + (1 - e) * 40, 1010, 560 + (1 - e) * 40), radius=40, fill=(252, 250, 244), outline=INK, width=7)
        texto_bloco(d, 740, 415 + (1 - e) * 40, "Quem tem pressa paga duas vezes.", F(46), 480, INK, 56)
        sepia(im, (0, 200, W, 1330))
        if u < .18:
            d.rectangle((0, 0, W, H), fill=(255, 255, 255, int(255 * (1 - u / .18))))


def c_tres_alertas(im, d, t, sc):
    fundo(im, NIGHT2)
    glow(d, 540, 760, 720, (110, 190, 255), 10)
    s = celular(d, 540, 780, 700, 1040, (22, 32, 48))
    d.text(((s[0] + s[2]) / 2, s[1] + 60), "Mensagem recebida", font=F(38, False), fill=(170, 190, 210), anchor="mm")
    if t > .5:
        d.rounded_rectangle((s[0] + 30, s[1] + 110, s[2] - 30, s[1] + 250), radius=28, fill=(60, 70, 90), outline=INK, width=4)
        d.text((s[0] + 60, s[1] + 150), "Chave Pix: CPF", font=F(40), fill=WHITE, anchor="lm")
        d.text((s[0] + 60, s[1] + 210), "Nome: Jeferson", font=F(40), fill=YEL, anchor="lm")
    textos = ["Pix pra pessoa física", "Taxa pra liberar acordo", "Pressão de tempo"]
    for i, (tx, ti) in enumerate(zip(textos, sc["itens_t"])):
        a = ease_out((t - (ti - .45)) / .35)
        if a <= 0:
            continue
        y = s[1] + 310 + i * 210 + (1 - a) * 50
        d.rounded_rectangle((s[0] + 30, y, s[2] - 30, y + 170), radius=34, fill=(244, 246, 250), outline=INK, width=6)
        d.text((s[0] + 50, y + 85), tx, font=F(36), fill=INK, anchor="lm")
        k = pop((t - ti) / .25) if t >= ti else 0
        if k:
            r = 46 * k
            xx, yy = s[2] - 100, y + 85
            d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=RED, outline=INK, width=5)
            d.line((xx - r * .45, yy - r * .45, xx + r * .45, yy + r * .45), fill=WHITE, width=10)
            d.line((xx - r * .45, yy + r * .45, xx + r * .45, yy - r * .45), fill=WHITE, width=10)


def c_app_dia(im, d, t, sc):
    fundo(im, DAY)
    d.rectangle((0, 1220, W, H), fill=(214, 192, 156))
    d.line((0, 1220, W, 1220), fill=INK, width=8)
    d.ellipse((80, 280, 260, 460), fill=(255, 236, 140), outline=INK, width=6)         # sol
    # personagem calmo
    moletom(d, 220, 1010, 360, 330)
    cabeca(d, 220, 860, 125, olhos="normal", boca="sorriso")
    d.line((330, 1090, 470, 980), fill=HOOD, width=46)
    # app genérico
    s = celular(d, 700, 760, 500, 880, (246, 248, 252))
    d.rectangle((s[0], s[1] + 20, s[2], s[1] + 120), fill=(70, 110, 190))
    d.text(((s[0] + s[2]) / 2, s[1] + 72), "Loja", font=F(54), fill=WHITE, anchor="mm")
    d.rounded_rectangle((s[0] + 24, s[1] + 160, s[2] - 120, s[1] + 330), radius=30, fill=(226, 230, 238))
    texto_bloco(d, (s[0] + s[2] - 96) / 2 + 0, s[1] + 182, "Sua dívida está aqui. Sem taxa para negociar.", F(33, False), 290, INK, 40)
    frase = "Podem me enviar as opções de pagamento por escrito?"
    if t > 2.0:
        n = int(len(frase) * min(1.0, (t - 2.0) / max(sc["dur_real"] - 3.2, 1)))
        digitado = frase[:n]
        f = F(34, False)
        linhas = quebra(d, digitado or " ", f, 300)
        h = 40 + len(linhas) * 42
        y1 = s[3] - 140
        d.rounded_rectangle((s[0] + 80, y1 - h, s[2] - 24, y1), radius=30, fill=(170, 230, 190), outline=INK, width=4)
        yy = y1 - h + 18
        for ln in linhas:
            d.text((s[0] + 100, yy), ln, font=f, fill=INK)
            yy += 42
        if int(t * 3) % 2 == 0 and n < len(frase):
            d.rectangle((s[0] + 100, y1 + 40, s[0] + 108, y1 + 80), fill=INK)


def c_proposta(im, d, t, sc):
    fundo(im, DAY)
    d.rounded_rectangle((120, 350, 960, 1330), radius=30, fill=(40, 60, 80, 60))       # sombra
    d.rounded_rectangle((100, 330, 940, 1310), radius=26, fill=(252, 252, 255), outline=INK, width=8)
    d.rectangle((100, 330, 940, 450), fill=(70, 110, 190))
    d.text((520, 390), "PROPOSTA POR ESCRITO", font=F(56), fill=WHITE, anchor="mm")
    for i in range(5):
        d.rounded_rectangle((160, 510 + i * 66, 880 - (i % 2) * 140, 540 + i * 66), radius=10, fill=(214, 220, 232))
    d.text((160, 920), "Parcela que cabe no mês: R$ ____", font=F(40, False), fill=INK, anchor="lm")
    d.text((160, 995), "Protocolo nº ____", font=F(46), fill=INK, anchor="lm")
    d.line((160, 1130, 520, 1130), fill=INK, width=4)
    d.text((160, 1160), "assinatura", font=F(28, False), fill=(110, 120, 130), anchor="lm")
    if t >= sc["sfx"][0][0]:
        k = pop((t - sc["sfx"][0][0]) / .3)
        r = 120 * k
        cx, cy = 760, 1090
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=GREEN, width=14, fill=(60, 200, 120, 60))
        d.line((cx - r * .45, cy, cx - r * .1, cy + r * .38), fill=GREEN, width=20)
        d.line((cx - r * .1, cy + r * .38, cx + r * .5, cy - r * .35), fill=GREEN, width=20)


def c_mae_kit(im, d, t, sc):
    fundo(im, (214, 186, 146))
    d.rectangle((0, 1180, W, H), fill=(150, 112, 82))
    d.line((0, 1180, W, 1180), fill=INK, width=8)
    moletom(d, 270, 950, 410, 380, (176, 80, 100))
    d.polygon([(170, 970), (370, 970), (396, 1320), (146, 1320)], fill=(246, 238, 220), outline=INK)
    cabeca(d, 270, 770, 145, olhos="normal", boca="sorriso", cabelo=GRAY_HAIR, coque=True)
    sepia(im, (0, 200, 520, 1330))
    d.line((520, 200, 520, 1330), fill=INK, width=6)
    # capa do kit
    e = ease_out(t / .5)
    x0, y0 = 590, 430 - (1 - e) * 60
    d.rounded_rectangle((x0 + 14, y0 + 14, x0 + 410, y0 + 600), radius=18, fill=(10, 20, 30, 90))
    d.rounded_rectangle((x0, y0, x0 + 396, y0 + 586), radius=18, fill=(20, 50, 90), outline=INK, width=8)
    d.polygon([(x0 + 198, y0 + 60), (x0 + 288, y0 + 96), (x0 + 276, y0 + 210), (x0 + 198, y0 + 262), (x0 + 120, y0 + 210), (x0 + 108, y0 + 96)], fill=YEL, outline=INK)
    d.line((x0 + 150, y0 + 160, x0 + 186, y0 + 198), fill=INK, width=14)
    d.line((x0 + 186, y0 + 198, x0 + 250, y0 + 120), fill=INK, width=14)
    texto_bloco(d, x0 + 198, y0 + 300, "KIT NEGOCIE SEM GOLPE", F(48), 340, WHITE, 56)
    d.text((x0 + 198, y0 + 520), "PDF + planilhas", font=F(32, False), fill=YEL, anchor="mm")
    # seta "link no perfil"
    bob = math.sin(t * 6) * 14
    ay = 1090 + bob
    d.polygon([(788, ay + 100), (728, ay + 30), (768, ay + 30), (768, ay - 40), (808, ay - 40), (808, ay + 30), (848, ay + 30)], fill=YEL, outline=INK)
    d.text((788, 1050 + 140 + 60), "link no perfil", font=F(46), fill=WHITE, anchor="mm", stroke_width=5, stroke_fill=INK)


def c_pergunta(im, d, t, sc):
    fundo(im, NIGHT2)
    glow(d, 540, 700, 700, (255, 205, 60), 9)
    s = celular(d, 540, 590, 300, 520, (22, 32, 48))
    d.rounded_rectangle((s[0] + 18, s[1] + 70, s[2] - 18, s[1] + 210), radius=22, fill=(240, 244, 250))
    d.text(((s[0] + s[2]) / 2, s[1] + 118), "ÚLTIMO AVISO", font=F(30), fill=RED, anchor="mm")
    d.rounded_rectangle((s[0] + 30, s[1] + 150, s[2] - 30, s[1] + 168), radius=8, fill=(200, 206, 216))
    k = pop(t / .35)
    texto_bloco(d, 540, 880, "Já recebeu uma assim?", F(int(104 * min(k, 1.1))), 940, WHITE, 116, stroke=7)
    bob = math.sin(t * 7) * 18
    ay = 1270 + bob
    d.polygon([(540, ay + 110), (450, ay), (510, ay), (510, ay - 90), (570, ay - 90), (570, ay), (630, ay)], fill=YEL, outline=INK)


CENAS = {
    "celular-mensagem": c_celular_mensagem, "deitado": c_deitado, "susto-relogio": c_susto_relogio,
    "pix-flashback": c_pix_flashback, "tres-alertas": c_tres_alertas, "app-dia": c_app_dia,
    "proposta": c_proposta, "mae-kit": c_mae_kit, "pergunta": c_pergunta,
}


# ------------------------------------------------------------------ HUD
def pill(d, cx, y, texto, f, fill, ink=WHITE):
    w = d.textlength(texto, font=f) + 70
    d.rounded_rectangle((cx - w / 2, y, cx + w / 2, y + f.size + 36), radius=40, fill=fill, outline=INK, width=6)
    d.text((cx, y + 18 + f.size / 2), texto, font=f, fill=ink, anchor="mm")


def grupos(palavras, limite=17):
    gs, atual = [], []
    for i, p in enumerate(palavras):
        if atual and sum(len(x) + 1 for _, x in atual) + len(p) > limite:
            gs.append(atual)
            atual = []
        atual.append((i, p))
    if atual:
        gs.append(atual)
    return gs


def tempos_palavras(fala, inicio, dur_fala):
    palavras = fala.split()
    pesos = [len(p) + 2 + (4 if p[-1] in ".,:;?!…" else 0) for p in palavras]
    tot = sum(pesos)
    t, ini = inicio, []
    for p in pesos:
        ini.append(t)
        t += dur_fala * p / tot
    return palavras, ini


def hud(d, spec, sc, i, t):
    # contadores
    piscando = sc.get("piscar_divida") and int(t * 3) % 2 == 0
    pill(d, W / 2, 70, spec["contador_divida"], F(54), RED if piscando else (24, 30, 44))
    cg = spec.get("contador_golpe")
    if cg and i >= cg["a_partir_da_cena"]:
        e = ease_out(sc["t_abs"] / .3) if i == cg["a_partir_da_cena"] else 1
        pill(d, W / 2, 70 + 108 + (1 - e) * -40, cg["texto"], F(54), (24, 120, 80))
    # legenda
    if t >= sc["fala_ini"] and sc["palavras"]:
        idx = max(j for j, ti in enumerate(sc["ini"]) if ti <= t)
        grupo = next(g for g in sc["grupos"] if any(j == idx for j, _ in g))
        f = F(96)
        espaco = d.textlength(" ", font=f)
        larg = sum(d.textlength(p, font=f) for _, p in grupo) + espaco * (len(grupo) - 1)
        x = W / 2 - larg / 2
        for j, p in grupo:
            d.text((x, 1470), p, font=f, fill=YEL if j == idx else WHITE, anchor="ls", stroke_width=10, stroke_fill=INK)
            x += d.textlength(p, font=f) + espaco
    d.text((W / 2, 1852), spec["rodape"], font=F(32, False), fill=(235, 238, 245), anchor="mm", stroke_width=4, stroke_fill=INK)


# ------------------------------------------------------------------ áudio (efeitos sintetizados, sem trilha)
def fx(nome):
    def env(n, a=.005, r=1.0):
        x = np.arange(n) / SR
        return np.minimum(x / a, 1) * np.exp(-x / r * 5)
    t = lambda s: np.arange(int(SR * s)) / SR
    if nome == "vibra":
        x = t(.9)
        return .55 * np.sin(2 * np.pi * 85 * x) * (np.sin(2 * np.pi * 9 * x) > 0)
    if nome == "notif":
        a, b = t(.14), t(.3)
        return .5 * np.concatenate([np.sin(2 * np.pi * 880 * a) * env(len(a), r=.3), np.sin(2 * np.pi * 1318 * b) * env(len(b), r=.3)])
    if nome == "grave":
        x = t(1.6)
        return .45 * np.sin(2 * np.pi * 55 * x) * np.sin(np.pi * x / 1.6)
    if nome == "coracao":
        x = t(.5)
        beat = np.sin(2 * np.pi * 58 * x) * np.exp(-x * 22)
        beat2 = np.roll(np.sin(2 * np.pi * 52 * x) * np.exp(-x * 26), int(SR * .17)) * .7
        return .8 * (beat + beat2)
    if nome == "erro":
        x = t(.3)
        return .35 * np.sign(np.sin(2 * np.pi * 190 * x)) * env(len(x), r=.22)
    if nome == "plim":
        x = t(.7)
        return .5 * (np.sin(2 * np.pi * 1568 * x) + .5 * np.sin(2 * np.pi * 2093 * x)) * env(len(x), r=.5)
    raise SystemExit(f"efeito desconhecido: {nome}")


def mixar(narr_wav, cenas, saida):
    with wave.open(str(narr_wav)) as w:
        n = w.getnframes()
        base = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768
    ini = 0.0
    for sc in cenas:
        for tt, nome in sc.get("sfx", []):
            e = fx(nome)
            i0 = int((ini + tt) * SR)
            fim = min(len(base), i0 + len(e))
            if i0 < len(base):
                base[i0:fim] += e[:fim - i0]
        ini += sc["dur_real"]
    base = np.clip(base, -1, 1)
    with wave.open(str(saida), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((base * 32767).astype(np.int16).tobytes())


# ------------------------------------------------------------------ pipeline
def main():
    args = sys.argv[1:]

    def opt(nome, padrao=None, flag=False):
        if nome in args:
            i = args.index(nome)
            if flag:
                del args[i]
                return True
            v = args[i + 1]
            del args[i:i + 2]
            return v
        return padrao

    voz = opt("--voz", "windows")
    preview = opt("--preview", False, True)
    fps = int(opt("--fps", "30"))
    tempo = opt("--tempo")
    spec = json.load(open(args[0], encoding="utf-8"))
    cenas = spec["cenas"]
    OUT.mkdir(parents=True, exist_ok=True)
    nv.TMP.mkdir(parents=True, exist_ok=True)
    nv.carregar_env()
    id_ = spec["id"]

    if preview:
        for sc in cenas:
            sc["dur_real"] = sc["dur"]
    else:
        eleven = voz == "eleven"
        if eleven:
            nv.TEMPO = nv.TEMPO_ELEVEN
        else:
            import pyttsx3
            eng = pyttsx3.init()
            eng.setProperty("voice", next(x for x in eng.getProperty("voices") if "PT-BR" in x.id.upper()).id)
            eng.setProperty("rate", 200)
        if tempo:
            nv.TEMPO = float(tempo)
        for i, sc in enumerate(cenas):
            sc["wav"] = nv.TMP / f"hist-{id_}-{i}.wav"
            nv.eleven_tts(sc["fala"], sc["wav"]) if eleven else eng.save_to_file(sc["fala"], str(sc["wav"]))
        if not eleven:
            eng.runAndWait()
        partes = []
        for i, sc in enumerate(cenas):
            sc["fala_dur"] = nv.duracao(sc["wav"]) / nv.TEMPO
            sc["dur_real"] = max(sc["dur"], sc["fala_dur"] + .4)
            seg = nv.TMP / f"hist-{id_}-a{i}.wav"
            nv.run(["-i", str(sc["wav"]), "-af", f"aresample={SR},atempo={nv.TEMPO},adelay=150:all=1,apad,volume=1.4",
                    "-t", f"{sc['dur_real']:.3f}", "-ac", "1", str(seg)])
            partes.append(seg)
        lista = nv.TMP / f"hist-{id_}-lista.txt"
        lista.write_text("".join(f"file '{p.as_posix()}'\n" for p in partes), encoding="utf-8")
        narr = nv.TMP / f"hist-{id_}-narr.wav"
        nv.run(["-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy", str(narr)])
        audio = nv.TMP / f"hist-{id_}-audio.wav"
        mixar(narr, cenas, audio)

    for sc in cenas:
        dur_fala = sc.get("fala_dur", sc["dur_real"] * .85)
        sc["fala_ini"] = .15
        sc["palavras"], sc["ini"] = tempos_palavras(sc["fala"], sc["fala_ini"], dur_fala)
        sc["grupos"] = grupos(sc["palavras"])

    def quadro(i, sc, t):
        sc["t_abs"] = t
        im = Image.new("RGB", (W, H))
        d = ImageDraw.Draw(im, "RGBA")
        CENAS[sc["cena"]](im, d, t, sc)
        d = ImageDraw.Draw(im, "RGBA")
        hud(d, spec, sc, i, t)
        return im

    if preview:
        miniaturas = []
        for i, sc in enumerate(cenas):
            t = min(sc["dur"] * .8, sc["dur"] - .1)
            miniaturas.append(quadro(i, sc, t).resize((360, 640)))
        folha = Image.new("RGB", (360 * 5, 640 * 2), (0, 0, 0))
        for i, m in enumerate(miniaturas):
            folha.paste(m, ((i % 5) * 360, (i // 5) * 640))
        p = OUT / f"{id_}-preview.png"
        folha.save(p)
        print("preview:", p)
        return

    mudo = nv.TMP / f"hist-{id_}-mudo.mp4"
    total = sum(sc["dur_real"] for sc in cenas)
    print(f"{id_}: renderizando {total:.1f}s ...", flush=True)
    p = subprocess.Popen([nv.FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", str(mudo)], stdin=subprocess.PIPE)
    for i, sc in enumerate(cenas):
        for k in range(int(round(sc["dur_real"] * fps))):
            p.stdin.write(quadro(i, sc, k / fps).tobytes())
    p.stdin.close()
    p.wait()
    final = OUT / f"{id_}.mp4"
    nv.run(["-i", str(mudo), "-i", str(audio), "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", str(final)])
    print("ok:", final)


if __name__ == "__main__":
    main()
