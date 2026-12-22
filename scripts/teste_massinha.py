"""Teste de visual "massinha" (2D em código): abertura de ~10 s do vídeo 1 da série da Rafa.

Personagens se movem a 12 quadros/s (stop motion), câmera e legenda a 30. Voz PROVISÓRIA do Windows
(Maria), só para avaliar o visual. Não publicar.

Uso: python scripts/teste_massinha.py [--quadros]   (--quadros salva só 4 quadros em PNG)
"""
import math
import subprocess
import sys
import wave
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_historia as rh  # noqa: E402
from render_historia import F, W, H, SR, nv  # noqa: E402

OUT = rh.OUT
ROOT = Path(__file__).resolve().parents[1]

# ------------------------------------------------------------------ massinha
_r = np.random.default_rng(3)


def _ruido(sig):
    n = gaussian_filter(_r.standard_normal((2500, 2000)).astype(np.float32), sig)
    return n / n.std()


DENTES, GRAO = _ruido(11), _ruido(1.6)
LUZ = np.array((-.52, -.60, .61), np.float32)
BOIL = 0          # muda a cada quadro de stop motion: a textura "ferve"


def clay(im, formas, cor, bevel=22, sombra=True, textura=1.0):
    """formas: lista de ('e'|'r'|'p'|'l', ...) em coordenadas da tela; vira uma peça de massinha."""
    xs, ys = [], []
    for f in formas:
        if f[0] in "er":
            x0, y0, x1, y1 = f[1]
            xs += [x0, x1]
            ys += [y0, y1]
        else:
            pad = f[2] if f[0] == "l" else 0
            for x, y in f[1]:
                xs += [x - pad, x + pad]
                ys += [y - pad, y + pad]
    m = bevel + 30
    bx, by = int(min(xs)) - m, int(min(ys)) - m
    bw, bh = int(max(xs)) + m - bx, int(max(ys)) + m - by
    mask = Image.new("L", (bw * 2, bh * 2), 0)          # 2x para borda lisa
    d = ImageDraw.Draw(mask)

    def p(x, y):
        return ((x - bx) * 2, (y - by) * 2)
    for f in formas:
        if f[0] == "e":
            x0, y0, x1, y1 = f[1]
            d.ellipse((*p(x0, y0), *p(x1, y1)), fill=255)
        elif f[0] == "r":
            x0, y0, x1, y1 = f[1]
            d.rounded_rectangle((*p(x0, y0), *p(x1, y1)), radius=f[2] * 2, fill=255)
        elif f[0] == "p":
            d.polygon([p(*q) for q in f[1]], fill=255)
        else:
            pts = [p(*q) for q in f[1]]
            d.line(pts, fill=255, width=int(f[2] * 4), joint="curve")
            for x, y in pts:
                d.ellipse((x - f[2] * 2, y - f[2] * 2, x + f[2] * 2, y + f[2] * 2), fill=255)
    a = np.asarray(mask.resize((bw, bh), Image.LANCZOS), np.float32) / 255
    ox, oy = (bx * 3 + BOIL * 2) % 300, (by * 5 + BOIL) % 300
    dn = DENTES[oy:oy + bh, ox:ox + bw][:a.shape[0], :a.shape[1]]
    gr = GRAO[oy:oy + bh, ox:ox + bw][:a.shape[0], :a.shape[1]]
    alt = np.clip((gaussian_filter(a, bevel * .6) - .5) * 2, 0, 1) ** .6 * bevel * 1.25
    alt = alt + (dn * 1.7 + gr * .28) * textura * a
    gy, gx = np.gradient(alt)
    nz = 1 / np.sqrt(gx * gx + gy * gy + 1)
    luz = (-gx * LUZ[0] - gy * LUZ[1] + LUZ[2]) * nz
    tom = .50 + .80 * np.clip(luz, 0, 1)
    rgb = np.array(cor, np.float32) * tom[..., None] + (np.clip(luz, 0, 1) ** 24 * 34)[..., None]
    rgb = np.clip(rgb, 0, 255)
    if sombra:
        s = gaussian_filter(np.roll(a, (14, 11), (0, 1)), 9) * .42
        preto = Image.new("RGB", (bw, bh), (18, 14, 26))
        im.paste(preto, (bx, by), Image.fromarray((s * 255).astype(np.uint8)))
    im.paste(Image.fromarray(rgb.astype(np.uint8)), (bx, by), Image.fromarray((a * 255).astype(np.uint8)))


def E(cx, cy, rx, ry):
    return ("e", (cx - rx, cy - ry, cx + rx, cy + ry))


def R(x0, y0, x1, y1, r=20):
    return ("r", (x0, y0, x1, y1), r)


def L(pts, raio):
    return ("l", pts, raio)


# ------------------------------------------------------------------ cenário
PELE_R, PELE_N = (214, 156, 118), (232, 180, 148)
CABELO, CABELO_N = (84, 48, 34), (150, 140, 138)
VERDE, VERDE_E = (52, 142, 92), (34, 104, 68)


@lru_cache(maxsize=1)
def fundo():
    im = Image.new("RGB", (W, H))
    clay(im, [R(-60, -60, 1140, 1980, 1)], (104, 130, 160), 8, False, .8)          # parede de papelão pintado
    clay(im, [R(60, 250, 430, 700, 24)], (176, 128, 88), 18)                        # janela
    clay(im, [R(88, 278, 402, 672, 12)], (160, 200, 226), 10, False)
    clay(im, [L([(245, 278), (245, 672)], 11)], (176, 128, 88), 9)
    clay(im, [L([(88, 475), (402, 475)], 11)], (176, 128, 88), 9)
    clay(im, [R(560, 560, 1030, 600, 12)], (160, 112, 76), 12)                      # prateleira
    for x, cor, h in ((600, (196, 82, 74), 130), (700, (226, 178, 74), 100), (800, (92, 130, 184), 150), (910, (120, 164, 108), 112)):
        clay(im, [R(x, 560 - h, x + 76, 564, 22)], cor, 20)
    clay(im, [E(790, 310, 92, 92)], (236, 228, 210), 16)                             # relógio
    clay(im, [L([(790, 310), (790, 252)], 7)], (50, 40, 44), 6, False)
    clay(im, [L([(790, 310), (832, 330)], 7)], (50, 40, 44), 6, False)
    return im


def mesa(im):
    clay(im, [R(-60, 1575, 1140, 1990, 40)], (150, 100, 66), 30, textura=1.5)
    clay(im, [R(-60, 1575, 1140, 1640, 30)], (182, 128, 84), 22)
    clay(im, [E(540, 1665, 150, 38)], (226, 222, 214), 16)                           # pratinho
    clay(im, [E(520, 1655, 56, 22), E(580, 1662, 40, 18)], (214, 158, 86), 12)


# ------------------------------------------------------------------ personagens
def olho(im, x, y, rx, ry, px=0, py=0, fechado=False, pele=PELE_R):
    if fechado:
        clay(im, [L([(x - rx, y), (x, y + 7), (x + rx, y)], 5)], (90, 50, 40), 5, False, .3)
        return
    clay(im, [E(x, y, rx, ry)], (244, 240, 232), 10, False, .3)
    clay(im, [E(x + px, y + py, rx * .5, rx * .5)], (86, 54, 36), 7, False, .2)
    clay(im, [E(x + px, y + py, rx * .24, rx * .24)], (24, 18, 20), 3, False, 0)
    ImageDraw.Draw(im).ellipse((x + px - 11, y + py - 11, x + px - 3, y + py - 3), fill=(255, 255, 255))
    clay(im, [L([(x - rx, y - ry * .55), (x, y - ry - 3), (x + rx, y - ry * .55)], 7)], pele, 7, False, .4)


def boca(im, x, y, ab, larg=44, cor=(150, 60, 62), labio=(184, 96, 92), triste=0):
    if ab < .15:
        clay(im, [L([(x - larg, y + triste), (x, y), (x + larg, y + triste)], 8)], labio, 7, False, .3)
        return
    h = 8 + 34 * ab
    clay(im, [E(x, y + h * .3, larg * .86, h)], labio, 10, False, .3)
    clay(im, [E(x, y + h * .36, larg * .62, h * .64)], (70, 24, 32), 6, False, 0)


def rafa(im, cx, cy, fala=0.0, susto=False, encolhe=0.0, pao=None, pisca=False):
    cy += encolhe * 46
    ombro = cy + 250 - encolhe * 30
    clay(im, [E(cx + 118, cy - 215, 92, 80), E(cx + 62, cy - 238, 70, 60)], CABELO, 34)            # coque bagunçado
    clay(im, [L([(cx + 170, cy - 250), (cx + 222, cy - 290)], 11)], CABELO, 10)
    clay(im, [E(cx, cy - 20, 178, 215)], CABELO, 36)
    clay(im, [R(cx - 55, cy + 130, cx + 55, cy + 290, 40)], PELE_R, 26)                            # pescoço
    clay(im, [R(cx - 250, ombro, cx + 250, cy + 900, 130)], VERDE, 62)                             # uniforme
    clay(im, [("p", [(cx - 72, ombro), (cx, ombro + 104), (cx - 16, ombro + 122), (cx - 112, ombro + 22)])], VERDE_E, 12)
    clay(im, [("p", [(cx + 72, ombro), (cx, ombro + 104), (cx + 16, ombro + 122), (cx + 112, ombro + 22)])], VERDE_E, 12)
    clay(im, [R(cx - 196, ombro + 170, cx - 62, ombro + 254, 14)], (240, 236, 226), 12)            # crachá
    clay(im, [L([(cx - 172, ombro + 200), (cx - 88, ombro + 200)], 6)], (70, 66, 80), 5, False)
    clay(im, [L([(cx - 172, ombro + 228), (cx - 118, ombro + 228)], 4)], (150, 146, 156), 4, False)
    clay(im, [E(cx - 148, cy + 22, 28, 42), E(cx + 148, cy + 22, 28, 42)], PELE_R, 14)             # orelhas
    clay(im, [R(cx - 145, cy - 160, cx + 145, cy + 188, 130)], PELE_R, 60)                         # rosto adulto, alongado
    clay(im, [("p", [(cx - 160, cy - 40), (cx - 140, cy - 160), (cx - 40, cy - 205), (cx + 100, cy - 185), (cx + 160, cy - 70),
                     (cx + 90, cy - 118), (cx + 30, cy - 128), (cx - 60, cy - 104), (cx - 122, cy - 56)])], CABELO, 24)
    clay(im, [L([(cx - 122, cy - 60), (cx - 150, cy + 50), (cx - 136, cy + 96)], 13)], CABELO, 12)  # mecha solta
    sobe = 22 if susto else 0
    for s in (-1, 1):
        olho(im, cx + s * 64, cy - 4, 39, 46 if susto else 34, -s * 3, 4, pisca)
        clay(im, [L([(cx + s * 110, cy - 58 - sobe + 14), (cx + s * 28, cy - 70 - sobe - 10)], 9)], CABELO, 8, False)
    clay(im, [E(cx, cy + 62, 24, 40)], (206, 140, 106), 18)                                        # nariz
    if pao == "boca":
        boca(im, cx, cy + 122, .7, 46)
        clay(im, [E(cx + 34, cy + 146, 112, 48)], (210, 150, 80), 30)
        clay(im, [E(cx + 58, cy + 138, 62, 24)], (236, 192, 120), 12, False)
    else:
        boca(im, cx, cy + 122, fala, 46, triste=18 if encolhe > .3 else 0)
    if pao == "mao":
        mx, my = cx + 190, ombro + 250
        clay(im, [L([(cx + 196, ombro + 90), (cx + 262, ombro + 330), (mx + 10, my + 40)], 52)], VERDE, 34)
        clay(im, [E(mx + 6, my - 40, 92, 46)], (210, 150, 80), 28)
        clay(im, [E(mx, my + 10, 60, 52), L([(mx - 40, my - 6), (mx - 56, my - 48)], 17)], PELE_R, 24)


def neide(im, cx, cy, fala=0.0, pisca=False, gole=0.0):
    ombro = cy + 235
    clay(im, [E(cx, cy - 45, 168, 178), E(cx - 118, cy + 45, 72, 100), E(cx + 118, cy + 45, 72, 100)], CABELO_N, 34)
    clay(im, [R(cx - 46, cy + 120, cx + 46, cy + 270, 36)], PELE_N, 22)
    clay(im, [R(cx - 205, ombro, cx + 205, cy + 900, 115)], VERDE, 56)
    clay(im, [R(cx - 46, ombro - 6, cx + 46, ombro + 62, 28)], (232, 224, 206), 14)
    clay(im, [R(cx - 122, cy - 142, cx + 122, cy + 172, 112)], PELE_N, 52)
    clay(im, [("p", [(cx - 135, cy - 30), (cx - 112, cy - 150), (cx, cy - 188), (cx + 116, cy - 150), (cx + 136, cy - 26),
                     (cx + 70, cy - 108), (cx - 20, cy - 92), (cx - 100, cy - 100)])], CABELO_N, 24)
    for s in (-1, 1):
        olho(im, cx + s * 52, cy - 22, 30, 26, -8, -5, pisca, PELE_N)
        clay(im, [L([(cx + s * 88, cy - 68), (cx + s * 24, cy - 72 + (16 if s < 0 else -2))], 7)], (108, 98, 98), 6, False)
    clay(im, [E(cx, cy + 46, 20, 40)], (220, 160, 132), 16)
    for s in (-1, 1):                                                                              # óculos na ponta do nariz
        x, y = cx + s * 58, cy + 34
        clay(im, [L([(x + 42 * math.cos(a), y + 26 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 22)], 6)], (116, 46, 66), 6, False, .2)
    clay(im, [L([(cx - 17, cy + 30), (cx + 17, cy + 30)], 5)], (116, 46, 66), 5, False, .2)
    boca(im, cx, cy + 116, fala, 40, labio=(196, 36, 52))                                          # batom vermelho
    mx, my = cx - 168, ombro + 250 - gole * 200
    clay(im, [L([(cx - 160, ombro + 110), (cx - 232, ombro + 330), (mx, my + 60)], 46)], VERDE, 30)
    clay(im, [("p", [(mx - 52, my - 70), (mx + 52, my - 70), (mx + 38, my + 60), (mx - 38, my + 60)])], (232, 228, 220), 22)
    clay(im, [E(mx, my - 70, 52, 15)], (112, 70, 46), 7, False)
    clay(im, [E(mx - 26, my + 14, 46, 34), L([(mx - 6, my + 20), (mx + 34, my + 12)], 16)], PELE_N, 18)


def papeis(im, cx, cy, k, t):
    for i, (dx, dy) in enumerate(((-330, -330), (300, -390), (-380, 30), (370, -60))):
        if k < i * .18:
            continue
        x, y = cx + dx + math.sin(t * 2 + i) * 16, cy + dy + math.cos(t * 2.4 + i * 2) * 18
        g = .18 * math.sin(t * 1.7 + i * 3)
        c, s = math.cos(g), math.sin(g)
        pts = [(x + u * c - v * s, y + u * s + v * c) for u, v in ((-74, -96), (74, -96), (74, 96), (-74, 96))]
        clay(im, [("p", pts)], (196, 190, 196), 12)
        for j in range(4):
            v = -52 + j * 34
            clay(im, [L([(x - 46 * c - v * s, y - 46 * s + v * c), (x + 46 * c - v * s, y + 46 * s + v * c)], 5)],
                 (190, 70, 74) if j == 0 else (92, 86, 108), 4, False)


# ------------------------------------------------------------------ roteiro / tempo
FALAS = [  # (quem, texto, tom)
    ("neide", "Rafa… quanto você deve, no total?", .86),
    ("rafa", "…Sei lá. Uns mil? Dois? Tô com medo de olhar.", 1.09),
]
PERIGO = {"deve", "medo"}
RX, RY, NX, NY = 385, 1000, 815, 900


def vozes():
    import pyttsx3
    nv.TMP.mkdir(parents=True, exist_ok=True)
    eng = pyttsx3.init()
    eng.setProperty("voice", next(v.id for v in eng.getProperty("voices") if "PT-BR" in v.id.upper()))
    eng.setProperty("rate", 185)
    for i, (_, texto, _t) in enumerate(FALAS):
        eng.save_to_file(texto.replace("…", ""), str(nv.TMP / f"mass-{i}.wav"))
    eng.runAndWait()
    clips = []
    for i, (_, _x, tom) in enumerate(FALAS):
        sai = nv.TMP / f"mass-{i}-f.wav"
        corta = "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse"
        nv.run(["-i", str(nv.TMP / f"mass-{i}.wav"), "-af",
                f"{corta},aresample={SR},asetrate={int(SR * tom)},aresample={SR},atempo={1.1 / tom:.4f}",
                "-ac", "1", str(sai)])
        with wave.open(str(sai)) as w:
            clips.append(np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768)
    return clips


def montar():
    clips = vozes()
    ini1 = .25
    tum = ini1 + len(clips[0]) / SR + .1
    ini2 = tum + .9                                  # silêncio antes da resposta
    fim2 = ini2 + len(clips[1]) / SR
    total = max(10.0, fim2 + .9)
    linha = [(ini1, clips[0]), (ini2, clips[1])]
    return linha, tum, total


def abertura(a, t0, t):
    """Abertura da boca a partir do volume da própria fala (0 a 1)."""
    i = int((t - t0) * SR)
    if i < 0 or i >= len(a):
        return 0.0
    return min(1.0, float(np.sqrt(np.mean(a[i:i + SR // 12] ** 2))) / .16)


@lru_cache(maxsize=4)
def pose(n):
    """Quadro dos personagens (12 fps)."""
    global BOIL
    linha, tum, _ = LINHA
    t = n / 12
    BOIL = 0
    im = fundo().copy()
    BOIL = n % 3 * 7
    f1, f2 = abertura(linha[0][1], linha[0][0], t), abertura(linha[1][1], linha[1][0], t)
    ini2 = linha[1][0]
    fim2 = ini2 + len(linha[1][1]) / SR
    congela = tum <= t < ini2
    enc = 0.0 if t < ini2 else min(1.0, (t - ini2) / .5)
    resp = math.sin(t * 2.2) * 5
    if t >= ini2:
        papeis(im, RX, RY, t - ini2 - .4, t)
    neide(im, NX, NY + resp + (6 if f1 > .5 else 0), f1, n % 37 in (20, 21),
          gole=max(0.0, min(1.0, (t - fim2 - .1) / .5)))
    rafa(im, RX + (math.sin(n * 2.6) * 4 if enc > .9 else 0), RY + (0 if congela else resp), f2,
         susto=t >= tum, encolhe=enc, pao="boca" if t < ini2 - .15 else "mao", pisca=n % 41 in (9, 10) and not congela)
    BOIL = 0
    mesa(im)
    return im


def suave(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def camera(t):
    """(centro x, centro y, zoom): plano aberto, close seco no susto, aproximação, volta ao plano aberto."""
    linha, tum, total = LINHA
    fim2 = linha[1][0] + len(linha[1][1]) / SR
    if t < tum:
        return 560, 1010, 1.04 + .09 * suave(t / tum)
    if t < fim2 + .05:
        u = (t - tum) / (fim2 - tum)
        if u < .62:
            return RX + 30, 1030, 1.42 + .08 * u
        return RX + 10, 1000, 1.62 + .10 * (u - .62)
    return 560, 1010, 1.10 - .05 * suave((t - fim2) / .9)


def legenda(d, t):
    for (ini, a), (_, texto, _t) in zip(LINHA[0], FALAS):
        dur = len(a) / SR
        if not ini <= t < ini + dur + .2:
            continue
        ps = texto.split()
        pesos = [len(p) + 2 + (5 if p[-1] in ".?…" else 0) for p in ps]
        ac = np.cumsum([0] + pesos) / sum(pesos) * dur + ini
        atual = max(0, int(np.searchsorted(ac, t, "right")) - 1)
        atual = min(atual, len(ps) - 1)
        grupos, g = [], []
        for i, p in enumerate(ps):
            g.append((i, p))
            if len(g) == 4 or p[-1] in ".?":
                grupos.append(g)
                g = []
        if g:
            grupos.append(g)
        grupo = next(g for g in grupos if any(i == atual for i, _ in g))
        f = F(76)
        while sum(d.textlength(p + " ", font=f) for _, p in grupo) > 980:
            f = F(f.size - 4)
        larg = sum(d.textlength(p + " ", font=f) for _, p in grupo) - d.textlength(" ", font=f)
        d.rounded_rectangle((W / 2 - larg / 2 - 34, 1384, W / 2 + larg / 2 + 34, 1520), radius=30, fill=(8, 10, 18, 215))
        x = W / 2 - larg / 2
        for i, p in grupo:
            cor = (255, 92, 84) if p.strip("….,?").lower() in PERIGO else (255, 214, 10) if i == atual else (255, 255, 255)
            d.text((x, 1486), p, font=f, fill=cor, anchor="ls", stroke_width=5, stroke_fill=(10, 8, 14))
            x += d.textlength(p + " ", font=f)


def quadro(t):
    cx, cy, z = camera(t)
    w, h = W / z, H / z
    x0, y0 = min(max(cx - w / 2, 0), W - w), min(max(cy - h / 2, 0), H - h)
    im = pose(int(t * 12)).resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + w, y0 + h))
    ini2 = LINHA[0][1][0]
    frio = suave((t - LINHA[1] + .2) / .4)                                  # luz esfria no susto
    if frio:
        k = np.array((1 - .20 * frio, 1 - .10 * frio, 1 + .06 * frio), np.float32)
        im = Image.fromarray(np.clip(np.asarray(im, np.float32) * k, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im, "RGBA")
    if t >= .1:
        k = min(1.0, .6 + (t - .1) * 2)
        f = F(int(68 * k))
        lw = d.textlength("QUANTO VOCÊ DEVE?", font=f)
        d.rounded_rectangle((W / 2 - lw / 2 - 36, 130, W / 2 + lw / 2 + 36, 244), radius=34, fill=(255, 214, 10), outline=(20, 16, 26), width=7)
        d.text((W / 2, 187), "QUANTO VOCÊ DEVE?", font=f, fill=(20, 16, 26), anchor="mm")
    legenda(d, t)
    d.text((W / 2, 1852), "História fictícia · material educativo", font=F(32, False), fill=(240, 240, 248), anchor="mm",
           stroke_width=4, stroke_fill=(12, 10, 16))
    return im


def audio(caminho):
    linha, tum, total = LINHA
    mix = np.zeros(int(total * SR), np.float32)

    def soma(t0, a):
        i = int(t0 * SR)
        mix[i:i + len(a)] += a[:len(mix) - i]
    for ini, a in linha:
        soma(ini, a * .9)
    x = np.arange(int(SR * .5)) / SR
    soma(tum, (.8 * np.sin(2 * np.pi * 68 * x) * np.exp(-x * 9)).astype(np.float32))              # "tum" seco
    ini2 = linha[1][0]
    x = np.arange(int(SR * (len(linha[1][1]) / SR))) / SR
    soma(ini2, (.07 * np.sin(2 * np.pi * 55 * x) * np.minimum(1, x / .4) * np.minimum(1, (x[-1] - x) / .4)).astype(np.float32))
    with wave.open(str(caminho), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())


LINHA = None

if __name__ == "__main__":
    LINHA = montar()
    linha, tum, total = LINHA
    OUT.mkdir(parents=True, exist_ok=True)
    print(f"total {total:.1f}s  tum {tum:.2f}s  resposta {linha[1][0]:.2f}s", flush=True)
    if "--quadros" in sys.argv:
        ts = [1.2, tum + .4, linha[1][0] + 1.6, total - .2]
        folha = Image.new("RGB", (540 * 4, 960))
        for i, t in enumerate(ts):
            folha.paste(quadro(t).resize((540, 960)), (540 * i, 0))
        folha.save(OUT / "teste-massinha-quadros.png")
        print(OUT / "teste-massinha-quadros.png")
        sys.exit()
    wav, mudo, final = nv.TMP / "mass-mix.wav", nv.TMP / "mass-mudo.mp4", OUT / "teste-massinha-rafa.mp4"
    audio(wav)
    p = subprocess.Popen([nv.FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30",
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", str(mudo)],
                         stdin=subprocess.PIPE)
    for q in range(int(round(total * 30))):
        p.stdin.write(quadro(q / 30).tobytes())
    p.stdin.close()
    p.wait()
    nv.run(["-i", str(mudo), "-i", str(wav), "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000",
            "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(final)])
    print("ok:", final)
