"""Short de história v2: 12 cenas, 4 vozes (narrador, pensamento, notificação, mãe), cor/câmera/ambiente.

Tudo desenhado em código (Pillow + numpy + FFmpeg). Sem clipes, marcas ou telas reais de terceiros.
Efeitos, ambiente (ventilador, geladeira) e piano são sintetizados aqui; não há música de terceiros.

As falas ficam em MP3 gerados no ElevenLabs (interface) e salvos em
  workspace/media/historia/_vozes/<id>/c<NN>-f<K>.mp3   (NN = cena, K = fala dentro da cena)
O render_historia2.py --lista mostra o que falta gerar.

Uso:
  python scripts/render_historia2.py <spec.json> --lista            (textos/arquivos de voz esperados)
  python scripts/render_historia2.py <spec.json> --preview          (folha de quadros, sem áudio)
  python scripts/render_historia2.py <spec.json> [--tempo 1.0] [--fps 30]
"""
import json, math, os, random, subprocess, sys, wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_historia as rh  # noqa: E402
from render_historia import (F, INK, WHITE, YEL, RED, GREEN, SKIN, GRAY_HAIR, W, H, SR, OUT, cabeca, celular,
                             ease_out, glow, pop, quebra, texto_bloco, nv)  # noqa: E402

TEE = (96, 132, 152)
DIRVOZ = OUT / "_vozes"


# ------------------------------------------------------------------ ativos visuais
def _tint(cor, forca):
    small = Image.new("RGB", (270, 480))
    px = small.load()
    for y in range(480):
        for x in range(270):
            dx, dy = (x - 135) / 135, (y - 240) / 240
            v = 1 - forca * min(1.0, math.hypot(dx, dy) / 1.15) ** 2
            px[x, y] = tuple(int(c * v) for c in cor)
    return small.resize((W, H), Image.BILINEAR)


TINT = {"noite": _tint((205, 222, 255), .62), "manha": _tint((255, 246, 228), .30), "quente": _tint((255, 236, 204), .38)}
_rng = np.random.default_rng(7)
GRAO = [Image.fromarray(np.stack([_rng.integers(0, 17, (H, W), dtype=np.uint8)] * 3, -1)) for _ in range(4)]


def grade(im, modo, k):
    if modo == "noite":
        im = ImageChops.multiply(ImageEnhance.Color(im).enhance(.55), TINT["noite"])
        return ImageChops.add(im, GRAO[k % 4], 1.0, -8)
    if modo == "sepia":
        g = ImageOps.colorize(im.convert("L"), black=(36, 22, 10), white=(248, 228, 188), mid=(150, 110, 70))
        return ImageChops.multiply(g, TINT["quente"])
    return ImageChops.multiply(im, TINT.get(modo, TINT["manha"]))


def camera(im, cam, u, k):
    z0, z1 = cam["z"]
    z = z0 + (z1 - z0) * (u * u * (3 - 2 * u))
    ox = oy = 0
    tr = cam.get("tremor")
    if tr and tr[0] <= u * cam["_dur"] <= tr[1]:
        r = random.Random(k)
        ox, oy = r.uniform(-14, 14), r.uniform(-14, 14)
    if z == 1 and not ox and not oy:
        return im
    cx, cy = cam["c"]
    w, h = W / z, H / z
    x0 = min(max(cx - cx / W * w + ox, 0), W - w)
    y0 = min(max(cy - cy / H * h + oy, 0), H - h)
    return im.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + w, y0 + h))


def camiseta(d, cx, y, w, h, cor=TEE):
    d.rounded_rectangle((cx - w / 2, y, cx + w / 2, y + h), radius=int(w * .2), fill=cor, outline=INK, width=8)
    d.arc((cx - w * .16, y - 34, cx + w * .16, y + 56), 0, 180, fill=INK, width=7)


def chip(d, cx, cy, texto, f, fill=(255, 255, 255), ink=INK, check=False):
    w = d.textlength(texto, font=f) + 60 + (80 if check else 0)
    d.rounded_rectangle((cx - w / 2, cy - f.size * .85, cx + w / 2, cy + f.size * .85), radius=34, fill=fill, outline=INK, width=6)
    d.text((cx - (40 if check else 0), cy), texto, font=f, fill=ink, anchor="mm")
    if check:
        x1 = cx + w / 2
        d.line((x1 - 84, cy, x1 - 62, cy + 22, x1 - 26, cy - 24), fill=(20, 140, 70), width=11, joint="curve")


def relogio(d, txt, k=1.0, cor=RED, y=290):
    f = F(int(54 * k))
    d.rounded_rectangle((W - 330, y, W - 40, y + 100), radius=24, fill=(10, 14, 22), outline=INK, width=6)
    d.text((W - 185, y + 50), txt, font=f, fill=cor, anchor="mm")


def dedo(d, x, y, comp=420):
    d.rounded_rectangle((x - 48, y, x + 48, y + comp), radius=48, fill=SKIN, outline=INK, width=7)


# ------------------------------------------------------------------ cenários
def quarto(d, t, cel=False):
    d.rectangle((0, 0, W, H), fill=(18, 36, 58))
    d.rectangle((0, 1240, W, H), fill=(34, 30, 40))
    d.line((0, 1240, W, 1240), fill=INK, width=8)
    d.rounded_rectangle((70, 300, 340, 820), radius=10, fill=(40, 62, 96), outline=INK, width=8)   # janela
    d.line((205, 300, 205, 820), fill=INK, width=6)
    d.line((70, 560, 340, 560), fill=INK, width=6)
    for i in range(6):
        d.line((70 + i * 50, 300, 80 + i * 50, 820), fill=(90, 110, 140, 70), width=10)            # cortina fina
    d.polygon([(340, 420), (340, 760), (900, 1100), (520, 940)], fill=(255, 235, 160, 24))        # luz do poste
    cx, cy = 850, 990                                                                              # ventilador de chão
    d.ellipse((740, 1215, 960, 1262), fill=(70, 76, 90), outline=INK, width=6)
    d.line((cx, 1240, cx, cy + 90), fill=(90, 98, 116), width=16)
    d.ellipse((cx - 98, cy - 98, cx + 98, cy + 98), fill=(54, 64, 84), outline=INK, width=7)
    for k in range(3):
        a = t * 15 + k * 2.094
        d.line((cx, cy, cx + 72 * math.cos(a), cy + 72 * math.sin(a)), fill=(130, 146, 172), width=30)
    d.ellipse((cx - 14, cy - 14, cx + 14, cy + 14), fill=INK)
    d.rounded_rectangle((50, 1010, 1030, 1262), radius=24, fill=(92, 64, 48), outline=INK, width=8)  # cama
    d.rounded_rectangle((80, 930, 1000, 1045), radius=30, fill=(86, 104, 140), outline=INK, width=8)
    d.ellipse((110, 850, 440, 965), fill=(200, 210, 225), outline=INK, width=7)
    d.rounded_rectangle((430, 900, 1000, 1055), radius=46, fill=(64, 78, 112), outline=INK, width=8)
    camiseta(d, 440, 935, 140, 80)
    cabeca(d, 280, 885, 112, olhos="cima", boca="preocupado")
    if cel:
        glow(d, 300, 880, 360, (110, 190, 255), 12)
        celular(d, 520, 840, 150, 260, (200, 226, 252))


def c_quarto(im, d, t, sc):
    quarto(d, t)
    relogio(d, "23:47")
    return "noite"


def c_olhos(im, d, t, sc):
    d.rectangle((0, 0, W, H), fill=(14, 26, 44))
    glow(d, 540, 760, 720, (110, 170, 255), 8)
    for cx in (310, 770):
        d.ellipse((cx - 190, 575, cx + 190, 825), fill=(232, 236, 240), outline=INK, width=8)
        ox, oy = math.sin(t * 1.3) * 32, math.cos(t * .9) * 10
        d.ellipse((cx + ox - 82, 700 + oy - 82, cx + ox + 82, 700 + oy + 82), fill=(92, 60, 40), outline=INK, width=5)
        d.ellipse((cx + ox - 34, 700 + oy - 34, cx + ox + 34, 700 + oy + 34), fill=INK)
        d.ellipse((cx + ox + 10, 700 + oy - 40, cx + ox + 34, 700 + oy - 16), fill=WHITE)
        d.ellipse((cx - 205, 500, cx + 205, 690), fill=SKIN, outline=INK, width=8)               # pálpebra pesada
        d.arc((cx - 175, 770, cx + 175, 900), 20, 160, fill=(120, 80, 110), width=16)             # olheira
        d.line((cx - 150, 480 + (cx > 500) * -20, cx + 150, 470 + (cx > 500) * 20), fill=(40, 30, 30), width=16)
    palavras = [(0.3, "aluguel", 230, 1010), (1.3, "luz", 720, 1050), (2.3, "gás", 410, 1190), (3.3, "cartão", 780, 1200)]
    for t0, tx, x, y in palavras:
        e = ease_out((t - t0) / .25)
        if e > 0:
            chip(d, x, y + (1 - e) * 40 + math.sin(t * 2 + x) * 8, tx, F(74), (255, 255, 255, int(255 * e)))
    chip(d, 540, 400, "Dia 5: salário caiu" if t < 2.9 else "Dia 18: acabou", F(60), YEL if t < 2.9 else (255, 120, 110))
    return "noite"


def c_vibra(im, d, t, sc):
    d.rectangle((0, 0, W, H), fill=(16, 30, 50))
    d.rounded_rectangle((60, 960, 1020, 1560), radius=120, fill=(188, 198, 214), outline=INK, width=9)   # travesseiro
    glow(d, 540, 1150, 700, (110, 190, 255), 12)
    dx = math.sin(t * 70) * 10 if t < 1.25 else 0
    dy = math.cos(t * 83) * 6 if t < 1.25 else 0
    s = celular(d, 540, 1180, 330, 560, (20, 34, 52), dx, dy)
    d.text(((s[0] + s[2]) / 2, s[1] + 150), "23:47", font=F(86), fill=(225, 238, 252), anchor="mm")
    if t >= 1.25:
        e = ease_out((t - 1.25) / .3)
        box = tuple(s[i] + (tgt - s[i]) * e for i, tgt in enumerate((0, 0, W, H)))
        d.rounded_rectangle(box, radius=int(40 * (1 - e)), fill=(246, 248, 252))
        if e > .9:
            d.rectangle((0, 0, W, 420), fill=RED)
            d.rectangle((0, 420, W, 430), fill=INK)
            d.text((W / 2, 300), "ÚLTIMO AVISO", font=F(120), fill=WHITE, anchor="mm", stroke_width=4, stroke_fill=INK)
            d.text((W / 2, 560), "seu nome será", font=F(120), fill=INK, anchor="mm")
            d.text((W / 2, 720), "negativado", font=F(150), fill=RED, anchor="mm", stroke_width=3, stroke_fill=INK)
            d.text((W / 2, 880), "HOJE.", font=F(130), fill=INK, anchor="mm")
    return "noite"


def c_cartao(im, d, t, sc):
    def flash():
        d.rectangle((0, 0, W, H), fill=(246, 208, 150))
        d.ellipse((780, 200, 960, 380), fill=(255, 236, 140), outline=INK, width=6)
        d.rectangle((110, 440, 970, 1240), fill=(232, 130, 110), outline=INK, width=8)
        for i in range(10):
            d.rectangle((110 + i * 86, 440, 196 + i * 86, 580), fill=(245, 245, 240) if i % 2 else (220, 70, 70), outline=INK, width=4)
        d.rounded_rectangle((350, 350, 730, 440), radius=16, fill=(255, 250, 235), outline=INK, width=7)
        d.text((540, 395), "LOJA", font=F(80), fill=INK, anchor="mm")
        d.rounded_rectangle((430, 760, 650, 1240), radius=12, fill=(150, 200, 220), outline=INK, width=7)
        d.rectangle((0, 1240, W, H), fill=(190, 150, 110))
        d.line((0, 1240, W, 1240), fill=INK, width=8)
        for x, cor in ((270, (240, 190, 70)), (800, (110, 170, 110))):            # as crianças
            d.rounded_rectangle((x - 70, 1120, x + 70, 1260), radius=30, fill=cor, outline=INK, width=7)
            cabeca(d, x, 1030, 62, boca="sorriso")
            d.rectangle((x - 30, 1150, x + 30, 1210), fill=(250, 250, 255), outline=INK, width=5)   # caderno
    if t < 2.6:
        flash()
        if t > 2.2:
            im.paste(im.filter(ImageFilter.GaussianBlur((t - 2.2) * 40)))
        modo = "quente"
    else:
        quarto(d, t)
        r = 60 + (t - 2.6) * 130
        bx = 300 + (t - 2.6) * 190
        d.ellipse((bx - r, 1240 - 2 * r, bx + r, 1240), fill=(244, 240, 226), outline=INK, width=8)
        for a in range(0, 180, 40):
            d.arc((bx - r + 20, 1240 - 2 * r + 20, bx + r - 20, 1240 - 20), a + t * 90, a + 70 + t * 90, fill=(170, 170, 160), width=6)
        d.text((bx, 1240 - r), "FATURA", font=F(max(30, int(r * .32))), fill=RED, anchor="mm")
        if t < 3.1:
            im.paste(im.filter(ImageFilter.GaussianBlur((3.1 - t) * 30)))
        modo = "noite"
    chip(d, 540, 410, "CARTÃO DA LOJA · 8 MESES ATRASADO", F(48), YEL)
    return modo


def c_chamadas(im, d, t, sc):
    d.rectangle((0, 0, W, H), fill=(16, 28, 46))
    glow(d, 540, 860, 700, (110, 170, 255), 8)
    s = celular(d, 540, 880, 660, 1120, (22, 32, 48))
    d.text(((s[0] + s[2]) / 2, s[1] + 60), "Recentes", font=F(46, False), fill=(170, 190, 210), anchor="mm")
    n = min(6, int(t / .33) + 1)
    for i in range(n):
        y = s[1] + 150 + i * 135
        d.rounded_rectangle((s[0] + 24, y, s[2] - 24, y + 115), radius=24, fill=(34, 46, 66))
        d.polygon([(s[0] + 70, y + 40), (s[0] + 100, y + 40), (s[0] + 100, y + 70)], fill=RED)
        d.text((s[0] + 130, y + 58), "Número desconhecido", font=F(40), fill=WHITE, anchor="lm")
    ydec = s[1] + 150 + (n - 1) * 135 + 58
    d.ellipse((s[2] - 110, ydec - 38, s[2] - 34, ydec + 38), fill=RED, outline=INK, width=5)
    dedo(d, s[2] - 72, ydec + 30)
    chip(d, 540, 400, f"{n} chamada{'s' if n > 1 else ''} perdida{'s' if n > 1 else ''}", F(60), (255, 255, 255))
    return "noite"


def c_nova_msg(im, d, t, sc):
    d.rectangle((0, 0, W, H), fill=(14, 26, 44))
    glow(d, 540, 960, 760, (110, 190, 255), 13)
    camiseta(d, 540, 1300, 640, 600)
    cabeca(d, 540, 990, 300, olhos="susto", boca="susto", olhar=(math.sin(t * 3) * 6, -6))
    for i in range(3):
        sy = 760 + ((t * 150 + i * 110) % 300)
        d.ellipse((190, sy, 226, sy + 52), fill=(120, 200, 255), outline=INK, width=4)
    e = ease_out(t / .3)
    d.rounded_rectangle((60, 300 - (1 - e) * 120, 1020, 620 - (1 - e) * 120), radius=44, fill=(244, 247, 252), outline=INK, width=8)
    d.text((540, 390 - (1 - e) * 120), "Pague R$ 89 →", font=F(84), fill=INK, anchor="mm")
    d.text((540, 500 - (1 - e) * 120), "90% de desconto", font=F(84), fill=INK, anchor="mm")
    if int(t * 4) % 2 == 0 or t < .5:
        d.rounded_rectangle((120, 660, 960, 790), radius=30, fill=RED, outline=INK, width=7)
        d.text((540, 725), "SÓ ATÉ MEIA-NOITE", font=F(78), fill=WHITE, anchor="mm")
    relogio(d, "23:47" if t < 2.2 else "23:52", 1.0 if t < 2.2 else 1.0 + .25 * max(0, 1 - (t - 2.2) * 4), y=1230)
    return "noite"


def cozinha_mae(d, u):
    d.rectangle((0, 0, W, H), fill=(214, 186, 146))
    d.rectangle((0, 1180, W, H), fill=(150, 112, 82))
    d.line((0, 1180, W, 1180), fill=INK, width=8)
    d.rounded_rectangle((690, 330, 960, 640), radius=18, fill=(250, 240, 210), outline=INK, width=7)
    d.line((825, 330, 825, 640), fill=INK, width=6)
    d.line((690, 485, 960, 485), fill=INK, width=6)
    d.rounded_rectangle((520, 1020, 1030, 1200), radius=14, fill=(170, 120, 84), outline=INK, width=7)
    d.ellipse((620, 940, 800, 1030), fill=(120, 120, 130), outline=INK, width=6)
    camiseta(d, 300, 940, 430, 380, (176, 80, 100))
    d.polygon([(190, 960), (410, 960), (440, 1320), (160, 1320)], fill=(246, 238, 220), outline=INK)
    d.rounded_rectangle((120, 930, 190, 1090), radius=10, fill=(240, 240, 240), outline=INK, width=5)   # pano de prato no ombro
    cabeca(d, 300, 760, 150, boca="sorriso", cabelo=GRAY_HAIR, coque=True)
    d.line((420, 1010, 650, 880), fill=(176, 80, 100), width=50)
    d.ellipse((625, 845, 695, 915), fill=SKIN, outline=INK, width=6)
    d.rounded_rectangle((650, 780, 688, 870), radius=18, fill=SKIN, outline=INK, width=5)
    e = ease_out(u / .3)
    d.rounded_rectangle((440, 390 + (1 - e) * 40, 1010, 580 + (1 - e) * 40), radius=40, fill=(252, 250, 244), outline=INK, width=7)
    texto_bloco(d, 725, 420 + (1 - e) * 40, "Quem tem pressa paga duas vezes.", F(50), 520, INK, 60)


def pix_tela(d, t):
    d.rectangle((0, 0, W, H), fill=(16, 32, 52))
    glow(d, 540, 760, 720, (110, 190, 255), 10)
    s = celular(d, 540, 760, 560, 980, (238, 244, 250))
    d.rounded_rectangle((s[0], s[1], s[2], s[1] + 130), radius=40, fill=GREEN)
    d.text(((s[0] + s[2]) / 2, s[1] + 70), "Pix", font=F(70), fill=WHITE, anchor="mm")
    d.text(((s[0] + s[2]) / 2, s[1] + 250), "Valor a pagar", font=F(36, False), fill=(90, 100, 110), anchor="mm")
    d.text(((s[0] + s[2]) / 2, s[1] + 350), "R$ 89,00", font=F(112), fill=INK, anchor="mm")
    by = s[3] - 190
    d.rounded_rectangle((s[0] + 50, by, s[2] - 50, by + 120), radius=40, fill=GREEN, outline=INK, width=6)
    d.text(((s[0] + s[2]) / 2, by + 60), "Confirmar", font=F(60), fill=WHITE, anchor="mm")
    dedo(d, 560 + math.sin(t * 38) * 3, by + 78 + math.cos(t * 31) * 3)


def c_pix_mae(im, d, t, sc):
    t_mae = sc.get("t_mae", sc["dur_real"] * .55)
    if t < t_mae:
        pix_tela(d, t)
        return "noite"
    cozinha_mae(d, t - t_mae)
    return "sepia"


def c_golpe(im, d, t, sc):
    dur = sc["dur_real"]
    d.rectangle((0, 0, W, H), fill=(16, 32, 52))
    glow(d, 540, 820, 740, (110, 190, 255), 10)
    s = celular(d, 540, 860, 700, 1200, (22, 32, 48))
    d.text(((s[0] + s[2]) / 2, s[1] + 60), "Pagar com Pix", font=F(40, False), fill=(170, 190, 210), anchor="mm")
    d.rounded_rectangle((s[0] + 30, s[1] + 110, s[2] - 30, s[1] + 330), radius=28, fill=(60, 70, 90), outline=INK, width=4)
    d.text((s[0] + 60, s[1] + 160), "Chave Pix: CPF", font=F(44), fill=WHITE, anchor="lm")
    pulse = 1 + .04 * math.sin(t * 8)
    d.rounded_rectangle((s[0] + 54, s[1] + 205, s[2] - 54, s[1] + 300), radius=18, fill=(80, 60, 20, 200), outline=YEL, width=int(5 * pulse))
    d.text((s[0] + 80, s[1] + 252), "Nome: Jeferson", font=F(60), fill=YEL, anchor="lm")
    for i, (tx, fr) in enumerate(zip(["Pix pra pessoa física", "Taxa pra liberar", "Pressa"], sc["itens_frac"])):
        ti = fr * dur
        a = ease_out((t - (ti - .3)) / .25)
        if a <= 0:
            continue
        y = s[1] + 380 + i * 150 + (1 - a) * 40
        d.rounded_rectangle((s[0] + 30, y, s[2] - 30, y + 125), radius=30, fill=(244, 246, 250), outline=INK, width=6)
        d.text((s[0] + 55, y + 62), tx, font=F(42), fill=INK, anchor="lm")
        k = pop((t - ti) / .22) if t >= ti else 0
        if k:
            r = 40 * k
            xx, yy = s[2] - 90, y + 62
            d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=RED, outline=INK, width=5)
            d.line((xx - r * .45, yy - r * .45, xx + r * .45, yy + r * .45), fill=WHITE, width=9)
            d.line((xx - r * .45, yy + r * .45, xx + r * .45, yy - r * .45), fill=WHITE, width=9)
    ts = sc["stamp_frac"] * dur
    if t >= ts:
        k = pop((t - ts) / .25)
        st = Image.new("RGBA", (640, 180), (0, 0, 0, 0))
        sd = ImageDraw.Draw(st)
        sd.rounded_rectangle((8, 8, 632, 172), radius=24, fill=(255, 255, 255, 235), outline=RED, width=12)
        sd.text((320, 92), "ERA GOLPE", font=F(100), fill=RED, anchor="mm")
        st = st.rotate(8, expand=True, resample=Image.BICUBIC)
        st = st.resize((int(st.width * k), int(st.height * k)))
        im.paste(st, (int(540 - st.width / 2), int(1150 - st.height / 2)), st)
    return "noite"


def c_manha(im, d, t, sc):
    d.rectangle((0, 0, W, H), fill=(252, 232, 190))
    d.rectangle((0, 1250, W, H), fill=(196, 150, 104))
    d.line((0, 1250, W, 1250), fill=INK, width=8)
    d.rounded_rectangle((90, 300, 450, 760), radius=14, fill=(180, 226, 245), outline=INK, width=8)   # janela de dia
    d.line((270, 300, 270, 760), fill=INK, width=6)
    d.polygon([(90, 760), (450, 760), (760, 1220), (330, 1220)], fill=(255, 244, 190, 70))
    d.rounded_rectangle((60, 1090, 1020, 1270), radius=18, fill=(170, 120, 80), outline=INK, width=8)  # mesa
    d.rounded_rectangle((250, 1010, 350, 1090), radius=14, fill=(250, 250, 250), outline=INK, width=6)  # café
    for i in range(3):
        sy = 960 - ((t * 60 + i * 30) % 90)
        d.arc((270 + i * 20, sy - 30, 300 + i * 20, sy + 20), 200, 340, fill=(255, 255, 255, 200), width=6)
    camiseta(d, 330, 880, 380, 250)
    cabeca(d, 330, 720, 125, boca="sorriso")
    d.line((470, 960, 640, 900), fill=TEE, width=46)
    s = celular(d, 760, 760, 400, 700, (248, 250, 253))
    d.rectangle((s[0], s[1] + 20, s[2], s[1] + 110), fill=(70, 150, 110))
    d.text(((s[0] + s[2]) / 2, s[1] + 65), "Meu mês", font=F(48), fill=WHITE, anchor="mm")
    for i, (nome, cor, larg) in enumerate((("Entra", (110, 190, 130), .8), ("Sai", (230, 130, 110), .55), ("Sobra", (240, 200, 90), .25))):
        y = s[1] + 150 + i * 120
        d.text((s[0] + 30, y), nome, font=F(36), fill=INK, anchor="lm")
        d.rounded_rectangle((s[0] + 30, y + 30, s[0] + 30 + (s[2] - s[0] - 60) * larg * min(1, t / 1.5), y + 70), radius=12, fill=cor, outline=INK, width=4)
    if t > 3.5:
        k = pop((t - 3.5) / .3)
        chip(d, 760, 1130, "CABE NO MÊS", F(int(46 * min(k, 1.15))), (190, 240, 200), check=True)
    return "manha"


def c_app(im, d, t, sc):
    d.rectangle((0, 0, W, H), fill=(252, 232, 190))
    d.rectangle((0, 1250, W, H), fill=(196, 150, 104))
    d.line((0, 1250, W, 1250), fill=INK, width=8)
    camiseta(d, 200, 960, 330, 300)
    cabeca(d, 200, 810, 118, boca="sorriso")
    d.line((330, 1040, 470, 960), fill=TEE, width=44)
    s = celular(d, 700, 915, 500, 900, (246, 248, 252))
    d.rectangle((s[0], s[1] + 20, s[2], s[1] + 120), fill=(70, 110, 190))
    d.text(((s[0] + s[2]) / 2, s[1] + 72), "Loja", font=F(54), fill=WHITE, anchor="mm")
    d.rounded_rectangle((s[0] + 24, s[1] + 160, s[2] - 110, s[1] + 330), radius=30, fill=(226, 230, 238))
    texto_bloco(d, (s[0] + s[2] - 86) / 2, s[1] + 182, "Olá! Como posso ajudar?", F(34, False), 290, INK, 40)
    frase = "Podem me enviar as opções de pagamento por escrito?"
    n = int(len(frase) * min(1, max(0, (t - .8) / 2.6)))
    if n:
        linhas = quebra(d, frase[:n], F(34, False), 300)
        h = 40 + len(linhas) * 42
        y1 = s[3] - 150
        d.rounded_rectangle((s[0] + 80, y1 - h, s[2] - 24, y1), radius=30, fill=(170, 230, 190), outline=INK, width=4)
        yy = y1 - h + 18
        for ln in linhas:
            d.text((s[0] + 100, yy), ln, font=F(34, False), fill=INK)
            yy += 42
    if t > 3.4:
        k = pop((t - 3.4) / .25)
        d.rounded_rectangle((s[0] + 60, s[3] - 130, s[2] - 60, s[3] - 50), radius=30, fill=(70, 110, 190), outline=INK, width=5)
        d.text(((s[0] + s[2]) / 2, s[3] - 90), "Enviar", font=F(int(44 * min(k, 1.15))), fill=WHITE, anchor="mm")
    if t > 2.0:
        chip(d, 540, 325, "Mensagem pronta", F(44), (190, 240, 200), check=True)
    if t > 3.6:
        chip(d, 540, 415, "Proposta por escrito", F(44), (190, 240, 200), check=True)
    return "manha"


def c_kit(im, d, t, sc):
    d.rectangle((0, 0, W, H), fill=(252, 232, 196))
    e = ease_out(t / .4)
    # PDF no celular
    s = celular(d, 330, 880 + (1 - e) * 60, 420, 760, (250, 250, 252))
    d.rectangle((s[0], s[1] + 10, s[2], s[1] + 190), fill=(20, 50, 90))
    texto_bloco(d, (s[0] + s[2]) / 2, s[1] + 40, "KIT NEGOCIE SEM GOLPE", F(40), 330, YEL, 48)
    for i in range(6):
        d.rounded_rectangle((s[0] + 30, s[1] + 230 + i * 62, s[2] - 30 - (i % 3) * 50, s[1] + 256 + i * 62), radius=8, fill=(206, 214, 228))
    # planilha ao lado
    x0, y0 = 600, 560 + (1 - e) * 60
    d.rounded_rectangle((x0, y0, x0 + 420, y0 + 520), radius=18, fill=(255, 255, 255), outline=INK, width=8)
    d.rectangle((x0, y0, x0 + 420, y0 + 80), fill=(70, 150, 110))
    d.text((x0 + 210, y0 + 40), "Planilha", font=F(44), fill=WHITE, anchor="mm")
    for r in range(5):
        for c in range(3):
            d.rectangle((x0 + 20 + c * 128, y0 + 110 + r * 80, x0 + 138 + c * 128, y0 + 170 + r * 80), outline=(160, 170, 180), width=3)
    # mãe em sépia (canto)
    mae = Image.new("RGB", (300, 300), (214, 186, 146))
    md = ImageDraw.Draw(mae)
    camiseta(md, 150, 190, 230, 120, (176, 80, 100))
    cabeca(md, 150, 140, 80, boca="sorriso", cabelo=GRAY_HAIR, coque=True)
    mae = ImageOps.colorize(mae.convert("L"), black=(36, 22, 10), white=(248, 228, 188), mid=(150, 110, 70))
    mask = Image.new("L", (300, 300), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, 299, 299), fill=255)
    im.paste(mae, (60, 1010), mask)
    d.ellipse((60, 1010, 360, 1310), outline=INK, width=8)
    chip(d, 540, 400, "KIT NEGOCIE SEM GOLPE · PDF + PLANILHA", F(42), YEL)
    bob = math.sin(t * 6) * 12
    chip(d, 780, 1200, "LINK NO PERFIL", F(52), (255, 255, 255))
    d.polygon([(780, 1040 + bob), (730, 1090 + bob), (762, 1090 + bob), (762, 1150 + bob), (798, 1150 + bob), (798, 1090 + bob), (830, 1090 + bob)], fill=YEL, outline=INK)
    return "manha"


def c_loop(im, d, t, sc):
    quarto(d, t, cel=True)
    relogio(d, "23:52")
    chip(d, 540, 480, "Também perde o sono?", F(62), (255, 255, 255))
    bob = math.sin(t * 7) * 14
    d.polygon([(540, 1530 + bob), (470, 1450 + bob), (515, 1450 + bob), (515, 1380 + bob), (565, 1380 + bob), (565, 1450 + bob), (610, 1450 + bob)], fill=YEL, outline=INK)
    return "noite"


CENAS = {"quarto": c_quarto, "olhos": c_olhos, "vibra": c_vibra, "cartao": c_cartao, "chamadas": c_chamadas,
         "nova-mensagem": c_nova_msg, "pix-mae": c_pix_mae, "golpe": c_golpe, "manha": c_manha, "app": c_app,
         "kit": c_kit, "loop": c_loop}


# ------------------------------------------------------------------ HUD e legenda
def palavras_tempos(texto, ini, dur):
    ps = texto.split()
    pesos = [len(p) + 2 + (4 if p[-1] in ".,:;?!…" else 0) for p in ps]
    tot, t, tempos = sum(pesos), ini, []
    for p in pesos:
        tempos.append(t)
        t += dur * p / tot
    return ps, tempos


def grupos(ps, limite=19):
    gs, atual = [], []
    for i, p in enumerate(ps):
        if atual and sum(len(x) + 1 for _, x in atual) + len(p) > limite:
            gs.append(atual)
            atual = []
        atual.append((i, p))
    if atual:
        gs.append(atual)
    return gs


def hud(d, spec, sc, i, t):
    pisc = sc.get("piscar_divida") and int(t * 3) % 2 == 0
    topo = sc.get("topo", spec.get("contador_divida"))
    if isinstance(topo, list):                                   # [[t, texto], ...]: contador que muda na cena
        topo = [x for ti, x in topo if ti <= t][-1]
    if topo:
        rh.pill(d, W / 2, 70, topo, F(54), RED if pisc else (24, 30, 44))
    cg = spec.get("contador_golpe")
    if cg and (i > cg["cena"] or (i == cg["cena"] and t >= sc["stamp_t"])):
        e = ease_out((t - sc["stamp_t"]) / .3) if i == cg["cena"] else 1
        rh.pill(d, W / 2, 178 - (1 - e) * 40, cg["texto"], F(54), (24, 120, 80))
    for clip in sc.get("clips", []):
        if clip["ini"] <= t < clip["fim"] + .25:
            idx = max(j for j, ti in enumerate(clip["tempos"]) if ti <= t) if t >= clip["tempos"][0] else 0
            grupo = next(g for g in clip["grupos"] if any(j == idx for j, _ in g))
            f = F(88)
            esp = d.textlength(" ", font=f)
            larg = sum(d.textlength(p, font=f) for _, p in grupo) + esp * (len(grupo) - 1)
            d.rounded_rectangle((W / 2 - larg / 2 - 34, 1384, W / 2 + larg / 2 + 34, 1530), radius=30, fill=(8, 10, 18, 205))
            x = W / 2 - larg / 2
            for j, p in grupo:
                chave = p.strip(".,:;?!…").lower()
                cor = YEL if j == idx else WHITE
                if chave in spec["palavras_perigo"]:
                    cor = RED
                d.text((x, 1500), p, font=f, fill=cor, anchor="ls", stroke_width=6, stroke_fill=INK)
                x += d.textlength(p, font=f) + esp
            break
    d.text((W / 2, 1852), spec["rodape"], font=F(32, False), fill=(235, 238, 245), anchor="mm", stroke_width=4, stroke_fill=INK)


# ------------------------------------------------------------------ áudio
def ruido_filtrado(n, expoente, seed):
    r = np.random.default_rng(seed).standard_normal(n)
    esp = np.fft.rfft(r)
    f = np.fft.rfftfreq(n, 1 / SR)
    f[0] = 1
    y = np.fft.irfft(esp / f ** expoente, n)
    return y / np.max(np.abs(y))


def nota(freq, dur, vol=1.0):
    x = np.arange(int(SR * dur)) / SR
    s = np.sin(2 * np.pi * freq * x) + .4 * np.sin(4 * np.pi * freq * x) + .15 * np.sin(6 * np.pi * freq * x)
    return vol * s * np.exp(-x * 2.2) * np.minimum(x / .01, 1)


ACORDES = [(261.6, 329.6, 392.0, 523.3), (196.0, 246.9, 392.0, 493.9), (220.0, 261.6, 329.6, 440.0), (174.6, 261.6, 349.2, 440.0)]


def preparar_clip(mp3, voz, tempo):
    wav = nv.TMP / (mp3.stem + f"-{voz}-{tempo}.wav")
    filtros = {"narrador": [], "mae": ["lowpass=f=6500"],
               "notificacao": ["highpass=f=320", "lowpass=f=3800", "volume=.95"],
               "pensamento": ["atempo=1.08", "volume=.62", "aecho=0.8:0.6:70|140:0.35|0.2", "lowpass=f=5200"]}[voz]
    filtros = [f"aresample={SR}", f"atempo={tempo}"] + filtros if tempo != 1 else [f"aresample={SR}"] + filtros
    nv.run(["-i", str(mp3), "-af", ",".join(filtros), "-ac", "1", "-ar", str(SR), str(wav)])
    with wave.open(str(wav)) as w:
        return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768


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

    lista, preview = opt("--lista", False, True), opt("--preview", False, True)
    tempo, fps = float(opt("--tempo", "1.0")), int(opt("--fps", "30"))
    spec = json.load(open(args[0], encoding="utf-8"))
    cenas, id_ = spec["cenas"], spec["id"]
    pasta = DIRVOZ / id_
    OUT.mkdir(parents=True, exist_ok=True)
    nv.TMP.mkdir(parents=True, exist_ok=True)

    for ci, sc in enumerate(cenas):
        for fi, fala in enumerate(sc["falas"]):
            fala["arquivo"] = pasta / f"c{ci:02d}-f{fi}.mp3"
    if lista:
        for ci, sc in enumerate(cenas):
            for fala in sc["falas"]:
                print(f"{fala['arquivo'].name} [{fala['voz']}] ({'OK' if fala['arquivo'].exists() else 'FALTA'}) {fala['texto']}")
        return

    # ---- linha do tempo de cada cena
    wavs = {}
    for ci, sc in enumerate(cenas):
        cur = .15
        sc["clips"] = []
        for fi, fala in enumerate(sc["falas"]):
            if preview:
                dur_clip = 2.0
            else:
                if not fala["arquivo"].exists():
                    raise SystemExit(f"falta o áudio: {fala['arquivo']} (use --lista)")
                wavs[(ci, fi)] = preparar_clip(fala["arquivo"], fala["voz"], tempo)
                dur_clip = len(wavs[(ci, fi)]) / SR
            cur += fala.get("pausa_antes", .2 if fi else 0)
            ps, tempos = palavras_tempos(fala["texto"], cur, dur_clip)
            sc["clips"].append({"ini": cur, "fim": cur + dur_clip, "ps": ps, "tempos": tempos, "grupos": grupos(ps), "voz": fala["voz"]})
            fala["_ini"] = cur
            cur += dur_clip
        sc["dur_real"] = sc["dur"] if preview else max(sc["dur"], cur + .3)
        sc["cam"]["_dur"] = sc["dur_real"]
        if "silencio_antes_da_fala" in sc:
            k = sc["silencio_antes_da_fala"]
            sc["t_mae"] = sc["clips"][k]["ini"]
            sc["gate"] = (sc["clips"][k - 1]["fim"], sc["clips"][k]["ini"])
        sc["stamp_t"] = sc.get("stamp_frac", .86) * sc["dur_real"]

    def quadro(i, sc, t, k):
        im = Image.new("RGB", (W, H))
        d = ImageDraw.Draw(im, "RGBA")
        modo = CENAS[sc["cena"]](im, d, t, sc) or sc["modo"]
        im = camera(im, sc["cam"], t / sc["dur_real"], k)
        im = grade(im, modo, k)
        hud(ImageDraw.Draw(im, "RGBA"), spec, sc, i, t)
        return im

    if preview:
        m = []
        for i, sc in enumerate(cenas):
            sc["t_mae"] = sc["dur_real"] * .5
            m.append(quadro(i, sc, sc["dur_real"] * .78, i).resize((270, 480)))
        folha = Image.new("RGB", (270 * 6, 480 * 2))
        for i, x in enumerate(m):
            folha.paste(x, ((i % 6) * 270, (i // 6) * 480))
        p = OUT / f"{id_}-preview.png"
        folha.save(p)
        print("preview:", p)
        return

    # ---- áudio: vozes + efeitos + ambiente + piano
    total = sum(sc["dur_real"] for sc in cenas)
    n = int(total * SR) + SR
    voz, sfx, amb, pia = (np.zeros(n, np.float32) for _ in range(4))
    ini = 0.0
    masks = {}
    for ci, sc in enumerate(cenas):
        o = int(ini * SR)
        for fi, fala in enumerate(sc["falas"]):
            a = wavs[(ci, fi)]
            s0 = o + int(fala["_ini"] * SR)
            voz[s0:s0 + len(a)] += a
        lista_sfx = list(sc.get("sfx", []))
        if "itens_frac" in sc:
            lista_sfx += [[f * sc["dur_real"], "erro"] for f in sc["itens_frac"]] + [[sc["stamp_frac"] * sc["dur_real"], "plim"]]
        for tt, nome in lista_sfx:
            e = rh.fx(nome) if nome not in ("tique", "toque", "pop") else {
                "tique": lambda: .5 * np.sin(2 * np.pi * 1900 * np.arange(int(SR * .03)) / SR) * np.exp(-np.arange(int(SR * .03)) / SR * 90),
                "toque": lambda: .4 * np.sign(np.sin(2 * np.pi * 480 * np.arange(int(SR * .22)) / SR)) * np.minimum(1, np.exp(-np.arange(int(SR * .22)) / SR * 6)),
                "pop": lambda: .5 * np.sin(2 * np.pi * 620 * np.arange(int(SR * .12)) / SR) * np.exp(-np.arange(int(SR * .12)) / SR * 30)}[nome]()
            p0 = o + int(tt * SR)
            sfx[p0:p0 + len(e)] += e[:max(0, n - p0)][:len(e)]
        if sc.get("ambiente"):
            tipo = "quarto" if sc["ambiente"] is True else sc["ambiente"]      # quarto | mercado | abafado | rua
            mk = masks.setdefault(tipo, np.zeros(n, np.float32))
            mk[o:o + int(sc["dur_real"] * SR)] = 1
            if "gate" in sc:
                mk[o + int(sc["gate"][0] * SR):o + int(sc["gate"][1] * SR)] = 0
        if sc.get("piano_na_fala") is not None:
            t0 = sc["clips"][sc["piano_na_fala"]]["ini"]
            for k, fr in enumerate(ACORDES[0]):
                nt = nota(fr, 1.8, .22)
                p0 = o + int((t0 + k * .45) * SR)
                pia[p0:p0 + len(nt)] += nt[:max(0, n - p0)]
        if sc.get("trilha"):
            dur = sc["dur_real"]
            vol = .12 if sc["cena"] != "kit" else .16
            for k in range(int(dur / 2.0) + 1):
                for j, fr in enumerate(ACORDES[(ci + k) % 4]):
                    nt = nota(fr, 1.6, vol)
                    p0 = o + int((k * 2.0 + j * .5) * SR)
                    if p0 < n:
                        pia[p0:p0 + len(nt)] += nt[:max(0, n - p0)]
        ini += sc["dur_real"]
    suav = np.ones(int(.06 * SR)) / int(.06 * SR)
    masks = {k: np.convolve(v, suav, mode="same") for k, v in masks.items()}
    x = np.arange(n) / SR
    ventilador = ruido_filtrado(n, 1.0, 1) * .10 * (.75 + .25 * np.sin(2 * np.pi * 2.3 * x))
    geladeira = (np.sin(2 * np.pi * 50 * x) + .5 * np.sin(2 * np.pi * 100 * x)) * .015
    # REGRA DO USUÁRIO (2026-12-21): sem chiado no fundo dos vídeos. Ambientes feitos de ruído ficam desligados
    # por padrão; use RUIDO_AMBIENTE=1 só para reproduzir os vídeos antigos (23h47 v2, ligação no caixa).
    silencio = np.zeros(n, np.float32)
    bases = {"quarto": ventilador + geladeira,
             "mercado": ruido_filtrado(n, .55, 5) * .13 * (.8 + .2 * np.sin(2 * np.pi * .7 * x)),
             "abafado": np.convolve(ruido_filtrado(n, .55, 6), np.ones(70) / 70, mode="same") * .55,
             "rua": ruido_filtrado(n, 1.5, 8) * .06 * (.7 + .3 * np.sin(2 * np.pi * .13 * x))}
    if not os.environ.get("RUIDO_AMBIENTE"):
        bases = {k: silencio for k in bases}
    amb = sum((bases[k] * m for k, m in masks.items()), np.zeros(n, np.float32))
    mix = np.clip(voz + sfx + amb + pia, -1, 1)
    audio = nv.TMP / f"hist2-{id_}.wav"
    with wave.open(str(audio), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mix[:int(total * SR)] * 32767).astype(np.int16).tobytes())

    mudo = nv.TMP / f"hist2-{id_}-mudo.mp4"
    print(f"{id_}: renderizando {total:.1f}s ...", flush=True)
    p = subprocess.Popen([nv.FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps),
                          "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", str(mudo)], stdin=subprocess.PIPE)
    k = 0
    for i, sc in enumerate(cenas):
        for q in range(int(round(sc["dur_real"] * fps))):
            p.stdin.write(quadro(i, sc, q / fps, k).tobytes())
            k += 1
    p.stdin.close()
    p.wait()
    final = OUT / f"{id_}.mp4"
    nv.run(["-i", str(mudo), "-i", str(audio), "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", str(final)])
    print("ok:", final)


if __name__ == "__main__":
    main()
