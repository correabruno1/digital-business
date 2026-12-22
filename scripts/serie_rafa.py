"""Série da Rafa em "massinha" 2D: os três roteiros de 22/12, voz gratuita Kokoro (Apache 2.0), custo zero.

Uso:
  python scripts/serie_rafa.py 1            (1 = manhã, 2 = tarde, 3 = noite)
  python scripts/serie_rafa.py 1 --quadros  (só a folha de quadros)
"""
import hashlib
import json
import math
import re
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import teste_massinha as m  # noqa: E402
from teste_massinha import clay, E, R, L, olho, boca, PELE_R, PELE_N, CABELO, VERDE, F, W, H, SR, nv, OUT, ROOT  # noqa: E402
from render_historia2 import nota  # noqa: E402

VOZDIR = OUT / "_vozes" / "serie-rafa"
KIT = ROOT / "workspace" / "products" / "kit-novo-corrigido" / "Kit-Negocie-Sem-Golpe.pdf"
INK = (20, 16, 26)
AMARELO, VERMELHO, BRANCO = (255, 214, 10), (226, 60, 60), (255, 255, 255)

# ------------------------------------------------------------------ voz
VOZ = {  # quem: (voz Kokoro, tom, velocidade)
    "narrador": ("pm_alex", 1.0, 1.12), "rafa": ("pf_dora", 1.07, 1.15), "pensa": ("pf_dora", 1.07, 1.0),
    "neide": ("pf_dora", .86, 1.06), "davi": ("pf_dora", 1.28, 1.05), "atendente": ("pf_dora", 1.13, 1.22),
}
FALADO = {"CPF": "cê pê éfe"}
_pipe = None


def voz(quem, texto, ritmo=1.0):
    global _pipe
    nome, tom, vel = VOZ[quem]
    vel = round(vel * ritmo, 3)
    dito = texto.replace("…", ",").strip(", ")
    for a, b in FALADO.items():
        dito = dito.replace(a, b)
    h = hashlib.sha1(f"{quem}|{nome}|{tom}|{vel}|{dito}".encode()).hexdigest()[:12]
    VOZDIR.mkdir(parents=True, exist_ok=True)
    sai = VOZDIR / f"{quem}-{h}.wav"
    if not sai.exists():
        if _pipe is None:
            from kokoro import KPipeline
            _pipe = KPipeline(lang_code="p", repo_id="hexgrad/Kokoro-82M")
        a = np.concatenate([np.asarray(x) for _, _, x in _pipe(dito, voice=nome)])
        cru = VOZDIR / "_cru.wav"
        with wave.open(str(cru), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(24000)
            w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())
        ini = "silenceremove=start_periods=1:start_threshold=-45dB"
        filtros = [f"{ini},areverse,{ini},areverse",
                   "silenceremove=stop_periods=-1:stop_duration=0.16:stop_threshold=-42dB",      # encurta respiros
                   f"aresample={SR}", f"asetrate={int(SR * tom)}", f"aresample={SR}", f"atempo={vel / tom:.4f}"]
        if quem == "pensa":
            filtros += ["volume=.7", "aecho=0.8:0.6:70|140:0.3|0.18"]
        nv.run(["-i", str(cru), "-af", ",".join(filtros), "-ac", "1", str(sai)])
    with wave.open(str(sai)) as w:
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768


# ------------------------------------------------------------------ peças comuns
def texto(d, cx, cy, s, tam, fill=BRANCO, cor=INK, larg=980):
    marca_ = s[-1] if s[-1] in "✓✕" else ""
    s = s.rstrip(" ✓✕")
    f = F(tam)
    while d.textlength(s, font=f) > larg - 130:
        f = F(f.size - 3)
    w = d.textlength(s, font=f) + (f.size * 1.1 if marca_ else 0)
    d.rounded_rectangle((cx - w / 2 - 34, cy - f.size * .85, cx + w / 2 + 34, cy + f.size * .85), radius=32,
                        fill=fill, outline=INK, width=6)
    d.text((cx - (f.size * .55 if marca_ else 0), cy), s, font=f, fill=cor, anchor="mm")
    if marca_:
        marca(d, cx + w / 2 - f.size * .4, cy, marca_, f.size * .8, (20, 130, 70) if marca_ == "✓" else cor)


def marca(d, x, y, tipo, t, cor):
    r, esp = t / 2, max(6, int(t * .18))
    if tipo == "✓":
        d.line((x - r, y, x - r * .3, y + r * .7, x + r, y - r * .7), fill=cor, width=esp, joint="curve")
    else:
        d.line((x - r * .7, y - r * .7, x + r * .7, y + r * .7), fill=cor, width=esp)
        d.line((x - r * .7, y + r * .7, x + r * .7, y - r * .7), fill=cor, width=esp)


def surge(t, t0):
    """0..1 com um pequeno salto."""
    u = min(1.0, max(0.0, (t - t0) / .25))
    return 0 if u == 0 else 1 + .18 * math.sin(u * math.pi) - (1 - u) * .5


def treme(n, semente):
    r = np.random.default_rng(n * 31 + semente)
    return int(r.integers(-3, 4)), int(r.integers(-3, 4))


def liso(cor, forca=.8):
    im = Image.new("RGB", (W, H))
    clay(im, [R(-60, -60, 1140, 1980, 1)], cor, 8, False, forca)
    return im


_cache = {}


def fixo(nome, fn):
    if nome not in _cache:
        m.BOIL = 0
        _cache[nome] = fn()
    return _cache[nome].copy()


def copa():
    return fixo("copa", lambda: m.fundo().copy())


def caixa_fundo():
    def f():
        im = liso((92, 122, 152))
        for y in (360, 620):
            clay(im, [R(-40, y, 1120, y + 40, 12)], (150, 110, 80), 12)
            for i in range(11):
                cor = ((196, 82, 74), (226, 178, 74), (92, 130, 184), (120, 164, 108), (168, 112, 176))[(i + y // 100) % 5]
                clay(im, [R(20 + i * 100, y - 90 - (i * 37) % 60, 100 + i * 100, y + 6, 18)], cor, 18)
        return im
    return fixo("caixa", f)


def balcao(im):
    clay(im, [R(-60, 1540, 1140, 1990, 30)], (108, 116, 132), 26)
    clay(im, [R(-60, 1540, 1140, 1610, 24)], (62, 62, 74), 18)


def cozinha(dia=True):
    def f():
        im = liso((224, 190, 138) if dia else (86, 104, 136))
        clay(im, [R(80, 260, 440, 720, 24)], (168, 120, 80), 18)
        clay(im, [R(108, 288, 412, 692, 12)], (178, 222, 244) if dia else (44, 58, 96), 10, False)
        clay(im, [L([(260, 288), (260, 692)], 11)], (168, 120, 80), 9)
        clay(im, [R(640, 520, 1040, 558, 10)], (168, 120, 80), 12)
        clay(im, [R(700, 420, 790, 524, 22)], (240, 196, 70), 22)                  # caneca amarela
        clay(im, [R(880, 400, 960, 524, 30)], (196, 82, 74), 22)
        return im
    return fixo(f"cozinha{dia}", f)


def mesa(im, y=1540):
    clay(im, [R(-60, y, 1140, 1990, 40)], (150, 100, 66), 30, textura=1.5)
    clay(im, [R(-60, y, 1140, y + 62, 28)], (182, 128, 84), 20)


def mao(im, x, y, braco=None, cor=VERDE, pele=PELE_R):
    if braco:
        clay(im, [L([braco, (x, y + 46)], 46)], cor, 30)
    clay(im, [E(x, y, 58, 52), L([(x - 36, y - 14), (x - 52, y - 58)], 16)], pele, 24)


def pao(im, x, y):
    """Pão francês com um pedaço mordido (nunca sobre a boca)."""
    a = [(x - 112, y + 4), (x - 86, y - 34), (x - 20, y - 50), (x + 30, y - 46),
         (x + 44, y - 18), (x + 66, y - 28), (x + 72, y + 2), (x + 100, y - 4),
         (x + 100, y + 22), (x + 50, y + 46), (x - 40, y + 48), (x - 96, y + 30)]
    clay(im, [("p", a)], (206, 142, 72), 26)
    for i in range(3):
        clay(im, [L([(x - 66 + i * 42, y - 24), (x - 38 + i * 42, y + 8)], 8)], (238, 200, 130), 7, False)


def rafa(im, c, cx, cy, quem="rafa", triste=0.0, susto=False, ri=False, pisca=None, coque=True):
    dx, dy = treme(c["n"], 1)
    pisca = c["n"] % 29 in (7, 8) if pisca is None else pisca
    m.rafa(im, cx + dx, cy + dy, c["ab"](quem), susto=susto, encolhe=triste, pisca=pisca)
    if ri:
        boca(im, cx + dx, cy + dy + triste * 46 + 122, max(.45, c["ab"](quem)), 58)


def neide(im, c, cx, cy, gole=0.0):
    dx, dy = treme(c["n"], 2)
    m.neide(im, cx + dx, cy + dy + (8 if c["ab"]("neide") > .5 else 0), c["ab"]("neide"), c["n"] % 37 in (20, 21), gole)


def menino(im, c, cx, cy, bilhete=False, moeda=False, sorri=True):
    dx, dy = treme(c["n"], 3)
    cx, cy = cx + dx, cy + dy
    clay(im, [R(cx - 140, cy + 130, cx + 140, cy + 620, 80)], (62, 100, 190), 46)
    clay(im, [("p", [(cx, cy + 190), (cx + 66, cy + 250), (cx, cy + 330), (cx - 66, cy + 250)])], (240, 196, 60), 18)
    clay(im, [E(cx, cy - 20, 128, 132)], (60, 40, 32), 30)
    clay(im, [R(cx - 108, cy - 100, cx + 108, cy + 140, 96)], PELE_R, 44)
    clay(im, [("p", [(cx - 118, cy - 40), (cx - 90, cy - 122), (cx + 20, cy - 140), (cx + 112, cy - 80), (cx + 40, cy - 66), (cx - 30, cy - 82)])], (60, 40, 32), 18)
    for s in (-1, 1):
        olho(im, cx + s * 44, cy + 6, 28, 30, 0, -4, c["n"] % 33 in (11, 12))
    boca(im, cx, cy + 84, c["ab"]("davi"), 34, triste=-10 if sorri else 8)
    if bilhete:
        clay(im, [R(cx + 80, cy + 220, cx + 220, cy + 330, 10)], (240, 236, 224), 10)
        for i in range(3):
            clay(im, [L([(cx + 100, cy + 248 + i * 28), (cx + 196, cy + 248 + i * 28)], 4)], (110, 100, 130), 4, False)
        mao(im, cx + 90, cy + 320, pele=PELE_R)
    if moeda:
        clay(im, [R(cx + 70, cy + 210, cx + 250, cy + 310, 14)], (210, 110, 100), 14)
        ImageDraw.Draw(im).text((cx + 160, cy + 260), "R$10", font=F(54), fill=BRANCO, anchor="mm")
        mao(im, cx + 92, cy + 312, pele=PELE_R)


def aparelho(im, x0, y0, x1, y1, tela=(244, 246, 250)):
    clay(im, [R(x0, y0, x1, y1, 60)], (52, 56, 72), 28)
    clay(im, [R(x0 + 24, y0 + 44, x1 - 24, y1 - 44, 30)], tela, 6, False, .15)
    return x0 + 40, y0 + 62, x1 - 40, y1 - 62


def cola(im, pagina, caixa_frac, x, y, larg):
    """Recorte real de uma página do PDF do kit."""
    chave = (pagina, caixa_frac)
    if chave not in _cache:
        import pymupdf
        px = pymupdf.open(KIT)[pagina - 1].get_pixmap(dpi=220)
        img = Image.frombytes("RGB", (px.width, px.height), px.samples)
        a, b, c, d = caixa_frac
        _cache[chave] = img.crop((int(a * px.width), int(b * px.height), int(c * px.width), int(d * px.height)))
    r = _cache[chave]
    r = r.resize((int(larg), int(r.height * larg / r.width)), Image.LANCZOS)
    im.paste(r, (int(x), int(y)))
    return r.height


def capa_kit(im, x, y, larg):
    clay(im, [R(x - 18, y - 18, x + larg + 18, y + larg * 1.414 + 18, 16)], (34, 104, 68), 14)
    cola(im, 1, (0, 0, 1, 1), x, y, larg)


def lista_papeis(im, c, cx, cy, k):
    """Nuvem escura de cobranças flutuando atrás da Rafa."""
    t = c["t"]
    for i in range(9):
        a = i * .7 + math.sin(t * 1.4 + i) * .12
        x = cx + math.cos(a * 1.9) * 300 * min(1, k * 1.6) + math.sin(t * 2.1 + i) * 30
        y = cy - 250 + math.sin(a * 2.7) * 150 + math.cos(t * 2.6 + i * 2) * 34
        clay(im, [E(x, y, 125, 88), E(x + 80, y + 22, 80, 62), E(x - 80, y + 26, 84, 60)], (52, 52, 72), 36, False)
    for i, (dx, dy) in enumerate(((-330, -330), (250, -420), (-300, -60), (300, -120), (-30, -470))):
        if k < i * .12:
            continue
        x, y = cx + dx + math.sin(t * 3 + i) * 34, cy + dy + math.cos(t * 3.4 + i * 2) * 40
        g = .3 * math.sin(t * 2.6 + i * 3)
        co, s = math.cos(g), math.sin(g)

        def p(u, v):
            return (x + u * co - v * s, y + u * s + v * co)
        clay(im, [("p", [p(-66, -86), p(66, -86), p(66, 86), p(-66, 86)])], (188, 180, 190), 12)
        for j in range(4):
            clay(im, [L([p(-40, -46 + j * 30), p(40, -46 + j * 30)], 5)], (196, 66, 70) if j == 0 else (92, 86, 108), 4, False)


# ------------------------------------------------------------------ vídeo 1 (manhã)
def v1_copa(c):
    im, t = copa(), c["t"]
    perto = t > c["fim"](0) - .2
    neide(im, c, 770, 900)
    rafa(im, c, 390, 1000, susto=perto, pisca=False if perto else None)
    m.BOIL = 0
    mesa(im, 1575)
    sobe = min(1.0, t / .5)                                     # o pão para no meio do caminho
    px, py = 620, 1500 - 150 * sobe
    mao(im, px - 10, py + 40, braco=(600, 1640))
    pao(im, px - 20, py - 10)
    return im


def v1_medo(c):
    im, t = copa(), c["t"]
    k = min(1.0, t / 1.4)
    lista_papeis(im, c, 460, 1010, k)
    neide(im, c, 775, 900)
    enc = min(1.0, t / .6)
    sacode = math.sin(t * 9) * 14 if t < 1.0 else 0
    rafa(im, c, 430 + int(sacode), 1010 + int(70 * enc), triste=enc, susto=True)
    mesa(im, 1575)
    if t > c["dur"] * .55:                                      # esconde o rosto pela metade
        u = min(1.0, (t - c["dur"] * .55) / .3)
        for s in (-1, 1):
            mao(im, 430 + s * 190, int(1640 - 260 * u), braco=(430 + s * 250, 1800))
    else:
        mao(im, 640, 1500, braco=(640, 1720))
        pao(im, 630, 1450)
    return im


PORTAS = ((200, "banco"), (540, "lupa"), (880, "loja"))


def portas(im, c, abertas, y=640):
    for i, (x, icone) in enumerate(PORTAS):
        a = abertas[i]
        clay(im, [R(x - 150, y - 20, x + 150, y + 520, 30)], (120, 82, 58), 20)
        clay(im, [R(x - 122, y + 10, x + 122, y + 500, 16)], (255, 232, 170) if a else (168, 112, 74), 14)
        if not a:
            clay(im, [E(x + 80, y + 270, 18, 18)], (232, 190, 80), 9)
        else:
            larg = 122 * (1 - .75 * min(1, a))
            clay(im, [("p", [(x - 122, y + 10), (x - 122 + larg, y + 44), (x - 122 + larg, y + 476), (x - 122, y + 500)])], (168, 112, 74), 14)
        cy = y - 110
        clay(im, [E(x, cy, 88, 88)], (236, 230, 214), 24)
        if icone == "banco":
            clay(im, [("p", [(x - 56, cy - 18), (x, cy - 58), (x + 56, cy - 18)])], (70, 100, 160), 8)
            for k in (-32, 0, 32):
                clay(im, [R(x + k - 9, cy - 14, x + k + 9, cy + 34, 6)], (70, 100, 160), 7)
            clay(im, [R(x - 56, cy + 34, x + 56, cy + 54, 6)], (70, 100, 160), 7)
        elif icone == "lupa":
            clay(im, [E(x - 10, cy - 10, 42, 42)], (180, 80, 130), 12)
            clay(im, [E(x - 10, cy - 10, 24, 24)], (236, 230, 214), 6, False)
            clay(im, [L([(x + 18, cy + 18), (x + 48, cy + 48)], 11)], (180, 80, 130), 9)
        else:
            clay(im, [R(x - 48, cy - 10, x + 48, cy + 52, 8)], (60, 140, 110), 10)
            clay(im, [("p", [(x - 62, cy - 10), (x - 46, cy - 52), (x + 46, cy - 52), (x + 62, cy - 10)])], (226, 110, 80), 10)


def rafinha(im, c, cx, cy):
    """Rafa de corpo pequeno, com o celular, para as cenas das portas."""
    dx, dy = treme(c["n"], 4)
    cx, cy = cx + dx, cy + dy
    clay(im, [R(cx - 95, cy + 70, cx + 95, cy + 420, 60)], VERDE, 34)
    clay(im, [E(cx + 50, cy - 105, 44, 40), E(cx, cy - 10, 92, 108)], CABELO, 24)
    clay(im, [R(cx - 72, cy - 70, cx + 72, cy + 90, 64)], PELE_R, 30)
    clay(im, [("p", [(cx - 80, cy - 20), (cx - 60, cy - 92), (cx + 50, cy - 90), (cx + 80, cy - 30), (cx + 10, cy - 58)])], CABELO, 12)
    for s in (-1, 1):
        olho(im, cx + s * 30, cy - 2, 20, 21)
    boca(im, cx, cy + 54, 0, 22)
    aparelho(im, cx + 62, cy + 70, cx + 160, cy + 250, (150, 210, 250))
    mao(im, cx + 84, cy + 240)


def v1_portas(c):
    t, dur = c["t"], c["dur"]
    im = fixo("portas", lambda: liso((226, 196, 150)))
    clay(im, [R(-60, 1160, 1140, 1990, 20)], (150, 110, 82), 24)
    marcos = (dur * .20, dur * .52, dur * .76)
    ab = [max(0, min(1, (t - mm) / .3)) for mm in marcos]
    portas(im, c, ab)
    atual = max([i for i, a in enumerate(ab) if a > 0] or [0])
    ant = PORTAS[max(0, atual - 1)][0]
    u = m.suave((t - marcos[atual]) / .5) if ab[atual] else 0
    x = ant + (PORTAS[atual][0] - ant) * u if atual else PORTAS[0][0]
    rafinha(im, c, int(x), 1010 - int(abs(math.sin(t * 8)) * 22 * (1 if 0 < u < 1 else 0)))
    return im


def v1_portas_texto(d, c):
    t, dur = c["t"], c["dur"]
    rot = ("1. REGISTRATO (Banco Central)", "2. APP OFICIAL DO SERASA", "3. APP DE QUEM COBRA")
    for i, (frac, s) in enumerate(zip((.20, .52, .76), rot)):
        k = surge(t, dur * frac)
        if k:
            texto(d, W / 2, 180 + i * 108, s, int(48 * k))
    if t > dur * .88:
        texto(d, 870, 1240, "GRÁTIS", 56, AMARELO, larg=360)
    if t > dur * .25:
        d.text((W / 2, 1262), "Registrato: conta gov.br prata ou ouro", font=F(34, False), fill=BRANCO, anchor="mm", stroke_width=4, stroke_fill=INK)


def v1_link(c):
    t = c["t"]
    im = fixo("link", lambda: liso((86, 104, 140)))
    clay(im, [R(-60, 1330, 1140, 1990, 20)], (120, 90, 78), 24)
    fecha = m.suave((t - c["dur"] * .55) / .18)
    x0, x1, y0, y1 = 540, 900, 470, 1330
    clay(im, [R(x0 - 34, y0 - 34, x1 + 34, y1 + 10, 34)], (120, 82, 58), 22)
    clay(im, [R(x0, y0, x1, y1, 14)], (255, 232, 170), 10)
    larg = 90 + 270 * fecha
    lx = 520 - 260 + 500 * m.suave(t / (c["dur"] * .55)) - 560 * fecha * (1.6 if fecha > 0 else 0)
    ly = 900 + math.sin(t * 9) * 26
    for i in range(3):
        cx = lx - i * 130
        clay(im, [L([(cx + 74 * math.cos(a), ly + 46 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 20)], 18)], VERMELHO, 16)
    clay(im, [("p", [(x1 - larg, y0 + 30 * (1 - fecha)), (x1, y0), (x1, y1), (x1 - larg, y1 - 30 * (1 - fecha))])], (170, 112, 72), 20)
    clay(im, [E(x1 - larg + 50, 920, 22, 22)], (232, 190, 80), 10)
    rafinha(im, c, 800 if fecha < .5 else 730, 1020)
    if fecha > .9:
        for a in range(0, 360, 45):
            u = math.radians(a)
            clay(im, [L([(540 + 70 * math.cos(u), 900 + 70 * math.sin(u)), (540 + 130 * math.cos(u), 900 + 130 * math.sin(u))], 9)], AMARELO, 8, False)
    return im


def v1_link_texto(d, c):
    k = surge(c["t"], .3)
    if k:
        texto(d, W / 2, 260, "LINK DE MENSAGEM ✕", int(64 * k), VERMELHO, BRANCO)


def v1_lista(c):
    t, dur = c["t"], c["dur"]
    im = cozinha(True)
    vira = dur * .42
    if t < vira:
        rafa(im, c, 540, 800, triste=.25)
        mesa(im, 1180)
        clay(im, [R(250, 1210, 830, 1640, 18)], (246, 242, 230), 12, textura=.3)
        for i in range(3):
            larg = min(1, max(0, t / vira * 3 - i)) * 440
            if larg > 10:
                y = 1300 + i * 96
                clay(im, [E(300, y, 14, 14)], (60, 140, 110), 6, False)
                clay(im, [L([(340, y), (340 + larg * .55, y - 6), (340 + larg, y)], 7)], (70, 66, 120), 6, False)
        hx = 340 + (t / vira * 3 % 1) * 440
        mao(im, int(hx + 40), int(1330 + min(2, int(t / vira * 3)) * 96), braco=(900, 1760))
    else:
        sobe = int(120 * (1 - m.suave((t - vira) / .35)))
        x0, y0, x1, y1 = aparelho(im, 80, 250 + sobe, 1000, 1330 + sobe)
        cola(im, 8, (.07, .062, .93, .276), x0 + 6, y0 + 130, x1 - x0 - 12)
        d = ImageDraw.Draw(im)
        d.text((540, y0 + 66), "Página 8 do guia", font=F(40, False), fill=(90, 100, 110), anchor="mm")
        mao(im, 150, 1360 + sobe, braco=(60, 1800))
    return im


def v1_lista_texto(d, c):
    if c["t"] > c["dur"] * .2:
        texto(d, W / 2, 140, "Passo 1: a lista", 58, AMARELO)
    if c["t"] > c["dur"] * .55:
        texto(d, W / 2, 1150, "KIT NEGOCIE SEM GOLPE · link no perfil", 44)


def v1_gole(c):
    im = copa()
    g = max(0.0, min(1.0, (c["t"] - c["fim"](0)) / .4))
    rafa(im, c, 330, 1010, ri=c["t"] > c["fim"](0))
    neide(im, c, 735, 900, gole=g)
    mesa(im, 1575)
    return im


def cam(x0, y0, z0, z1, x1=None, y1=None):
    """Câmera que aproxima devagar durante a cena."""
    def f(c):
        u = m.suave(c["t"] / c["dur"])
        return x0 + ((x1 or x0) - x0) * u, y0 + ((y1 or y0) - y0) * u, z0 + (z1 - z0) * u
    return f


def cam_v1a(c):
    if c["t"] < c["fim"](0) - .2:
        return cam(560, 1040, 1.02, 1.1)(c)
    return 420, 1060, 1.38 + .05 * (c["t"] - c["fim"](0))


def cena(draw, falas, camera, textos=None, sfx=(), min_dur=0.0, cauda=.12, frio=False, musica=False):
    return dict(draw=draw, falas=falas, cam=camera, textos=textos, sfx=list(sfx), min=min_dur, cauda=cauda, frio=frio, musica=musica)


VIDEO1 = dict(
    id="2026-12-22-youtube-historia-rafa-consultar-cpf-manha", perigo={"deve", "medo", "nunca", "link"}, ritmo=.95,
    cenas=[
        cena(v1_copa, [("neide", "Rafa… quanto você deve, no total?", .15)], cam_v1a,
             lambda d, c: c["t"] < 3 and texto(d, W / 2, 190, "QUANTO VOCÊ DEVE?", 68, AMARELO),
             sfx=[(lambda c: c["fim"](0), "tum")], cauda=.55),
        cena(v1_medo, [("rafa", "…Sei lá. Uns mil? Dois? Tô com medo de olhar.", .05)], cam(500, 960, 1.08, 1.22),
             sfx=[(.0, "grave")], frio=True),
        cena(v1_portas, [("narrador", "Dá pra consultar dívidas no CPF de graça. No Registrato, do Banco Central: bancos e financeiras. No app oficial do Serasa: o que tá negativado. E no app de quem cobra: o valor de hoje.", .1)],
             cam(540, 900, 1.0, 1.06), v1_portas_texto,
             sfx=[(lambda c: c["dur"] * f, "plim") for f in (.20, .52, .76)]),
        cena(v1_link, [("narrador", "E nunca por link que chegou por mensagem.", .1)], cam(600, 900, 1.02, 1.14), v1_link_texto,
             sfx=[(lambda c: c["dur"] * .55 + .15, "porta")], cauda=.4, frio=True),
        cena(v1_lista, [("narrador", "A Rafa achou três dívidas. A lista que ela montou é o Passo 1 do Kit Negocie Sem Golpe.", .1)],
             cam(540, 800, 1.02, 1.14), v1_lista_texto, musica=True),
        cena(v1_gole, [("neide", "Viu? Bicho de sete cabeças tinha duas.", .15)], cam(540, 1020, 1.04, 1.16),
             sfx=[(lambda c: c["fim"](0) + .1, "plim")], cauda=.8),
    ])


# ------------------------------------------------------------------ vídeo 2 (tarde)
def v2_telefone(c):
    im = caixa_fundo()
    toca = c["t"] < .7
    ri = c["t"] > c["dur"] * .2
    rafa(im, c, 370, 930, triste=.15 if toca else 0, susto=toca)
    balcao(im)
    mao(im, 180, 1470, braco=(150, 1700))
    clay(im, [R(120, 1330, 300, 1420, 22)], (90, 90, 104), 20)               # leitor de código
    clay(im, [R(180, 1400, 244, 1520, 18)], (70, 70, 84), 16)
    dx = int(math.sin(c["t"] * 75) * 12) if ri and c["t"] < 1.4 else 0
    x0, y0, x1, y1 = aparelho(im, 640 + dx, 690, 960 + dx, 1250, (22, 34, 54))
    d = ImageDraw.Draw(im)
    d.text(((x0 + x1) / 2, y0 + 80), "Ligação:", font=F(44, False), fill=(190, 210, 230), anchor="mm")
    d.text(((x0 + x1) / 2, y0 + 150), "Central de", font=F(46), fill=BRANCO, anchor="mm")
    d.text(((x0 + x1) / 2, y0 + 205), "Acordos", font=F(46), fill=BRANCO, anchor="mm")
    clay(im, [E(x0 + 60, y1 - 60, 40, 40)], (216, 70, 70), 16)
    clay(im, [E(x1 - 60, y1 - 60, 40, 40)], (60, 170, 100), 16)
    return im


def v2_responde(c):
    im = caixa_fundo()
    rafa(im, c, 500, 930, ri=c["t"] > c["fim"](0))
    balcao(im)
    dx, _ = treme(c["n"], 5)
    clay(im, [R(668 + dx, 860, 762 + dx, 1110, 34)], (52, 56, 72), 22)
    mao(im, 715 + dx, 1090, braco=(800, 1600))
    return im


MENSAGEM = ("Olá, sou [seu nome], CPF [número]. Quero negociar o débito do contrato [número]. Podem me enviar por escrito "
            "as opções à vista e parceladas, com o valor de cada parcela, o total e o vencimento? Obrigada.")


def v2_mensagem(c):
    t = c["t"]
    im = fixo("msg", lambda: liso((232, 204, 158)))
    sobe = int(500 * (1 - m.suave(t / .35)))
    x0, y0, x1, y1 = aparelho(im, 70, 180 + sobe, 1010, 1345 + sobe)
    clay(im, [R(x0, y0, x1, y0 + 110, 24)], (70, 110, 190), 14, False, .2)
    d = ImageDraw.Draw(im)
    d.text((540, y0 + 55), "Mensagem pronta", font=F(48), fill=BRANCO, anchor="mm")
    digita = max(1.0, c["dur"] * .42)
    n = int(len(MENSAGEM) * min(1, max(0, (t - .4) / digita)))
    if n:
        f = F(55, False)
        linhas, atual = [], ""
        for p in MENSAGEM[:n].split(" "):
            if d.textlength((atual + " " + p).strip(), font=f) > x1 - x0 - 90 and atual:
                linhas.append(atual)
                atual = p
            else:
                atual = (atual + " " + p).strip()
        linhas.append(atual)
        clay(im, [R(x0 + 6, y0 + 140, x1 - 6, y0 + 170 + len(linhas) * 76 + 20, 40)], (196, 238, 208), 14, False, .2)
        d = ImageDraw.Draw(im)
        for i, ln in enumerate(linhas):
            d.text((x0 + 40, y0 + 172 + i * 76), ln, font=f, fill=INK)
    mao(im, 930, 1330 + sobe - int(abs(math.sin(t * 11)) * 26 if n < len(MENSAGEM) else 0), braco=(1060, 1760))
    return im


def v2_mensagem_texto(d, c):
    if c["t"] > 1.0:
        texto(d, W / 2, 110, "Envie só no canal oficial do credor", 46, AMARELO)


def v2_kit(c):
    t = c["t"]
    im = caixa_fundo()
    dx, dy = treme(c["n"], 6)
    neide(im, c, 760, 930)
    balcao(im)
    clay(im, [L([(640, 1560), (600, 1360)], 46)], VERDE, 30)
    clay(im, [E(600 + dx, 1310 + dy, 62, 66), L([(600 + dx, 1270 + dy), (610 + dx, 1180 + dy)], 24)], PELE_N, 24)   # joinha
    capa_kit(im, 110 + int(600 * -(1 - m.suave((t - .3) / .35))), 480, 380)
    return im


def v2_kit_texto(d, c):
    texto(d, W / 2, 180, "1 de 10 mensagens prontas", 56, AMARELO)
    if c["t"] > c["dur"] * .55:
        texto(d, W / 2, 300, "link no perfil", 52)
    texto(d, 300, 1120, "enviada ✓", 48)


def v2_neide(c):
    im = caixa_fundo()
    neide(im, c, 520, 900)
    balcao(im)
    x = 160 + int((c["t"] * 420) % 760)
    clay(im, [R(x, 1420, x + 150, 1540, 26)], (226, 110, 80), 24)
    mao(im, x + 60, 1530, braco=(300, 1760), pele=PELE_N)
    return im


VIDEO2 = dict(
    id="2026-12-22-youtube-historia-rafa-pede-por-escrito-tarde", perigo={"agora", "pressão", "mentira"},
    cenas=[
        cena(v2_telefone, [("atendente", "Fecha agora que eu consigo essa condição só pra você!", .15)], cam(540, 1100, 1.0, 1.1),
             lambda d, c: texto(d, W / 2, 190, "FECHA AGORA?", 74, VERMELHO, BRANCO),
             sfx=[(0, "toque"), (.45, "toque"), (lambda c: c["fim"](0) - .1, "bipe")], frio=True),
        cena(v2_responde, [("rafa", "Me manda por escrito que eu analiso.", .1)], cam(520, 960, 1.18, 1.3), cauda=.25),
        cena(v2_mensagem, [("narrador", "Como negociar dívida sem cair em pressão: peça a proposta por escrito. Copia essa.", .1)],
             cam(540, 860, 1.0, 1.04), v2_mensagem_texto, sfx=[(.4 + i * .28, "tecla") for i in range(14)], cauda=2.4, musica=True),
        cena(v2_kit, [("narrador", "Essa é uma das dez mensagens prontas do Kit Negocie Sem Golpe. Link no perfil.", .2)],
             cam(540, 960, 1.0, 1.06), v2_kit_texto, sfx=[(.05, "enviado")], musica=True),
        cena(v2_neide, [("neide", "Por escrito, ninguém inventa desconto de mentira.", .1)], cam(520, 1040, 1.08, 1.18),
             lambda d, c: texto(d, W / 2, 190, "Printa a mensagem", 56), sfx=[(lambda c: c["fim"](0), "bipe")], cauda=.5),
    ])


# ------------------------------------------------------------------ vídeo 3 (noite)
def quarto():
    def f():
        im = liso((54, 74, 112))
        clay(im, [R(90, 300, 420, 760, 24)], (110, 84, 70), 16)
        clay(im, [R(116, 326, 394, 734, 12)], (30, 40, 76), 10, False)
        clay(im, [E(320, 420, 46, 46)], (232, 232, 206), 16)
        clay(im, [R(680, 560, 1060, 1500, 40)], (96, 70, 66), 24)                 # porta
        return im
    return fixo("quarto", f)


def cama(im):
    clay(im, [R(-60, 1470, 1140, 1990, 70)], (112, 96, 150), 44)
    clay(im, [E(180, 1500, 260, 90)], (214, 214, 228), 40)


def banco_tela(im, x0, y0, x1, y1):
    d = ImageDraw.Draw(im)
    d.text(((x0 + x1) / 2, y0 + 50), "Meu banco", font=F(36, False), fill=(90, 100, 120), anchor="mm")
    d.text(((x0 + x1) / 2, y0 + 140), "Saldo", font=F(40, False), fill=(90, 100, 120), anchor="mm")
    for i in range(4):
        clay(im, [E(x0 + 70 + i * 62, y0 + 220, 24, 20)], (150, 156, 172), 8, False)


def v3_abre(c):
    t = c["t"]
    im = quarto()
    dia18 = t > c["dur"] * .42
    rafa(im, c, 420, 900, triste=.35 if dia18 else 0, susto=dia18)
    cama(im)
    dx = int(math.sin(t * 70) * 12) if t < .8 else 0
    x0, y0, x1, y1 = aparelho(im, 600 + dx, 1020, 920 + dx, 1620)
    banco_tela(im, x0, y0, x1, y1)
    mao(im, 640 + dx, 1560, braco=(520, 1800))
    return im


def v3_abre_texto(d, c):
    if c["t"] <= c["dur"] * .42:
        texto(d, W / 2, 190, "DIA 5: R$ 2.000", 68, (190, 240, 200))
    else:
        texto(d, W / 2, 190, "DIA 18: CADÊ?", int(72 * surge(c["t"], c["dur"] * .42)), VERMELHO, BRANCO)


def v3_dedos(c):
    t, dur = c["t"], c["dur"]
    im = quarto()
    for i, (s, frac, x, y) in enumerate((("aluguel ✓", .28, 200, 560), ("mercado ✓", .46, 800, 640), ("luz ✓", .62, 260, 800))):
        if t > dur * frac:
            y2 = y + int(math.sin(t * 2.4 + i * 2) * 30)
            clay(im, [R(x - 150, y2 - 60, x + 150, y2 + 60, 30)], (240, 236, 222), 18)
            d = ImageDraw.Draw(im)
            d.text((x - 28, y2), s[:-2], font=F(54), fill=INK, anchor="mm")
            marca(d, x + 112, y2, "✓", 44, (20, 130, 70))
    rafa(im, c, 520, 1050, triste=.2 + .5 * m.suave((t - dur * .7) / .5))
    cama(im)
    k = min(3, int(max(0, t - dur * .28) / (dur * .17)))
    mao(im, 800, 1480, braco=(720, 1780))
    for i in range(k):
        clay(im, [L([(778 + i * 30, 1460), (770 + i * 36, 1372)], 13)], PELE_R, 12)
    return im


def v3_dedos_texto(d, c):
    texto(d, W / 2, 190, "SALÁRIO: R$ 2.000 → ???", 54)


def v3_davi(c):
    t = c["t"]
    im = quarto()
    sai = m.suave((t - c["fim"](1) - .1) / .8)
    clay(im, [R(700, 580, 1040, 1500, 16)], (240, 214, 150), 10)                   # vão da porta aberta
    menino(im, c, 850 + int(230 * sai), 920, bilhete=True, sorri=sai < .3)
    rafa(im, c, 320, 1060, triste=.6 * sai, ri=sai < .1 and t > c["fim"](0))
    cama(im)
    return im


def v3_pensa(c):
    im = fixo("pensa", lambda: liso((30, 46, 86), .6))
    clay(im, [E(540, 1000, 420, 520)], (44, 68, 118), 120, False, .4)
    rafa(im, c, 540, 880, quem="pensa", triste=.4, susto=True, pisca=c["n"] % 17 == 3)
    aparelho(im, 390, 1640, 690, 1990, (150, 200, 250))
    return im


def v3_vaza(c):
    t = c["t"]
    im = cozinha(False)
    clay(im, [L([(160, 620), (160, 520), (480, 520), (520, 590)], 40)], (170, 176, 190), 34)
    clay(im, [R(250, 440, 330, 500, 20)], (196, 82, 74), 18)
    for i in range(3):
        u = (t * .9 + i / 3) % 1
        y = 660 + 640 * u * u
        clay(im, [E(520, y, 56, 56)], (240, 196, 64), 22)
        ImageDraw.Draw(im).text((520, y), "R$", font=F(40), fill=(120, 80, 20), anchor="mm")
    clay(im, [R(330, 1380, 720, 1560, 80)], (150, 156, 170), 34)
    for i, x in enumerate((420, 500, 580, 640)):
        if t > .5 + i * .5:
            clay(im, [E(x, 1390, 46, 22)], (240, 196, 64), 12)
    mesa(im, 1540)
    return im


def v3_vaza_texto(d, c):
    if c["t"] > .4:
        texto(d, W / 2, 190, "O DINHEIRO NÃO SOME.", 62)
    if c["t"] > c["dur"] * .5:
        texto(d, W / 2, 310, "ELE VAZA.", int(78 * surge(c["t"], c["dur"] * .5)), VERMELHO, BRANCO)


# planilha: redesenhada com os valores e as cores do arquivo entregue (não é captura de tela)
LANC = [("05/12", "Salário", "Renda", "2.000", (221, 246, 234)), ("05/12", "Aluguel", "Moradia", "700", (214, 228, 240)),
        ("06/12", "Mercado do mês", "Mercado", "380", (252, 227, 200)), ("08/12", "Conta de luz", "Contas de casa", "160", (227, 218, 242)),
        ("10/12", "Lanche no app", "Delivery e lanches", "58", (255, 217, 184)), ("12/12", "Recarga do ônibus", "Transporte", "120", (217, 238, 247)),
        ("13/12", "Pizza de sexta", "Delivery e lanches", "45", (255, 217, 184)), ("15/12", "Streaming", "Assinaturas", "40", (232, 226, 214)),
        ("20/12", "Hambúrguer no app", "Delivery e lanches", "62", (255, 217, 184))]


def notebook(im):
    clay(im, [R(40, 300, 1040, 1290, 36)], (80, 86, 102), 24)
    clay(im, [R(70, 330, 1010, 1260, 14)], (250, 250, 250), 5, False, .1)
    clay(im, [("p", [(0, 1290), (1080, 1290), (1040, 1350), (40, 1350)])], (110, 116, 132), 16)


def cabecalho(d, s):
    d.rectangle((70, 330, 1010, 430), fill=(20, 74, 70))
    d.text((540, 380), s, font=F(48), fill=BRANCO, anchor="mm")


def v3_lanca(c):
    t = c["t"]
    im = cozinha(True)
    notebook(im)
    d = ImageDraw.Draw(im)
    cabecalho(d, "Lançamentos")
    zoom_cores = c["idx"] == 6
    for i, (data, desc, cat, val, cor) in enumerate(LANC):
        if not zoom_cores and t < .3 + i * (c["dur"] * .75 / len(LANC)):
            continue
        y = 450 + i * 88
        d.rectangle((80, y, 1000, y + 82), fill=cor)
        d.text((96, y + 41), data, font=F(30, False), fill=INK, anchor="lm")
        d.text((210, y + 41), desc, font=F(30, False), fill=INK, anchor="lm")
        d.text((560, y + 41), cat, font=F(30), fill=INK, anchor="lm")
        d.text((985, y + 41), "R$ " + val, font=F(32), fill=(20, 130, 70) if cat == "Renda" else (200, 40, 40), anchor="rm")
    mesa(im, 1540)
    mao(im, 300, 1530 - int(abs(math.sin(t * 9)) * 20), braco=(200, 1800))
    mao(im, 760, 1530 - int(abs(math.cos(t * 9)) * 20), braco=(880, 1800))
    return im


def resumo(im, c, sobrou, delivery, destaque):
    notebook(im)
    d = ImageDraw.Draw(im, "RGBA")
    cabecalho(d, "Resumo do mês")
    d.text((110, 490), "Entrou  R$ 2.000", font=F(44), fill=INK, anchor="lm")
    d.text((110, 560), f"Saiu  R$ {2000 - sobrou:,}".replace(",", "."), font=F(44), fill=INK, anchor="lm")
    d.text((110, 630), f"Sobrou  R$ {sobrou}", font=F(52), fill=(20, 130, 70), anchor="lm")
    itens = [("Moradia", 700), ("Mercado", 380), ("Delivery e lanches", delivery), ("Contas de casa", 160),
             ("Dívidas e acordos", 150), ("Transporte", 120)]
    cresce = m.suave(c["t"] / .8)
    for i, (nome, v) in enumerate(itens):
        y = 700 + i * 90
        d.text((110, y + 34), nome, font=F(32), fill=INK, anchor="lm")
        d.rectangle((470, y + 8, 470 + 400 * v / 700 * cresce, y + 62), fill=(46, 140, 110))
        d.text((990, y + 34), f"R$ {v}", font=F(34), fill=INK, anchor="rm")
        if nome.startswith("Delivery") and destaque and int(c["t"] * 4) % 2 == 0:
            d.rounded_rectangle((90, y - 4, 1005, y + 76), radius=18, outline=(220, 40, 40), width=10)


def v3_resumo(c):
    im = cozinha(True)
    if c["t"] < c["dur"] * .7:
        resumo(im, c, 220, 165, c["t"] > c["dur"] * .35)
        mesa(im, 1540)
    else:                                          # corte: ela cobre a boca, entre o susto e o riso
        rafa(im, c, 540, 850, susto=True)
        mao(im, 560, 1010, braco=(820, 1500))
        mesa(im, 1540)
    return im


def v3_resumo_texto(d, c):
    if c["t"] > c["dur"] * .55:
        texto(d, W / 2, 190, "DELIVERY R$ 165 > LUZ R$ 160", 54, AMARELO)


def v3_pizza(c):
    t, dur = c["t"], c["dur"]
    im = cozinha(True)
    if t < dur * .68:
        rafa(im, c, 320, 850, ri=True)
        menino(im, c, 790, 950)
        mesa(im, 1360)
        r = 150 + 60 * abs(math.sin(t * 3))
        clay(im, [E(540, 1520, r * 1.4, r * .55)], (238, 206, 144), 40)
        for i in range(7):
            u = (t * 1.3 + i / 7) % 1
            clay(im, [E(200 + i * 115, 1380 - 130 * math.sin(u * math.pi), 14, 14)], (248, 246, 240), 8, False)
        for s in (-1, 1):
            mao(im, int(540 + s * (r + 90)), 1520 + int(math.sin(t * 6 + s) * 34), braco=(540 + s * 420, 1850))
    else:
        resumo(im, c, 385, 0, False)
        mesa(im, 1540)
    return im


def v3_pizza_texto(d, c):
    if c["t"] > c["dur"] * .68:
        texto(d, W / 2, 190, "SOBROU: R$ 385 ✓", int(68 * surge(c["t"], c["dur"] * .68)), (190, 240, 200))


def v3_mostra(c):
    im = caixa_fundo()
    neide(im, c, 790, 900)
    rafa(im, c, 250, 1030, ri=c["t"] > c["fim"](0))
    balcao(im)
    sobe = int(200 * (1 - m.suave((c["t"] - c["fim"](0)) / .4)))
    x0, y0, x1, y1 = aparelho(im, 360, 760 + sobe, 700, 1340 + sobe)
    cola(im, 1, (0, 0, 1, 1), x0, y0 + 8, x1 - x0)
    mao(im, 390, 1330 + sobe, braco=(230, 1800))
    return im


def v3_mostra_texto(d, c):
    if c["t"] > c["fim"](0):
        texto(d, W / 2, 190, "KIT NEGOCIE SEM GOLPE · PDF + PLANILHA", 44, AMARELO)


def v3_fim(c):
    im = copa()
    vira = c["t"] > c["dur"] * .72
    if not vira:
        rafa(im, c, 500, 950, ri=True)
    else:
        menino(im, c, 450, 900, moeda=True)
    mesa(im, 1575)
    return im


def v3_fim_texto(d, c):
    texto(d, W / 2, 190, "Pra onde vai o seu salário?", 58, AMARELO)
    if c["t"] > c["dur"] * .35:
        texto(d, W / 2, 310, "link no perfil", 52)


VIDEO3 = dict(
    id="2026-12-22-youtube-historia-rafa-vazamento-165-noite", perigo={"cadê", "vaza", "nada"}, ritmo=.86,
    cenas=[
        cena(v3_abre, [("narrador", "Dia cinco, o salário cai. Dia dezoito… você abre o app do banco e pensa: cadê?", .12)],
             cam(540, 1060, 1.0, 1.14), v3_abre_texto, sfx=[(0, "toque")], cauda=.5, frio=True),
        cena(v3_dedos, [("narrador", "A Rafa conhece essa sensação. Aluguel pago, mercado feito, luz paga… e mesmo assim, não sobrou nada.", .05)],
             cam(540, 960, 1.0, 1.1), v3_dedos_texto, sfx=[(i * .9, "tecla") for i in range(1, 6)], frio=True),
        cena(v3_davi, [("davi", "Mãe, posso levar dez reais pra festinha da escola?", .2), ("rafa", "…Amanhã a gente vê, filho.", .35)],
             cam(580, 1000, 1.02, 1.12), sfx=[(lambda c: c["fim"](1) + .85, "porta")], cauda=1.05, frio=True),
        cena(v3_pensa, [("pensa", "Eu não comprei nada. Eu juro que não comprei nada.", .5)], cam(540, 940, 1.08, 1.45),
             sfx=[(i * .8 + .1, "coracao") for i in range(6)], cauda=.4, frio=True),
        cena(v3_vaza, [("narrador", "Mas o dinheiro não some. Ele vaza. Em pedacinho.", .1)], cam(540, 960, 1.0, 1.1), v3_vaza_texto,
             sfx=[(i * .37 + .5, "pingo") for i in range(8)], cauda=.3, frio=True),
        cena(v3_lanca, [("narrador", "No domingo, a Rafa anotou tudo na planilha. Cada gasto, com data e valor.", .1)],
             cam(540, 940, 1.0, 1.07), lambda d, c: texto(d, W / 2, 190, "Planilha Contas em Dia", 56, AMARELO),
             sfx=[(.3 + i * .32, "tecla") for i in range(9)], musica=True),
        cena(v3_resumo, [("narrador", "Até que o resumo do mês mostrou: três lanches no app. Cento e sessenta e cinco reais. Mais que a conta de luz.", .1)],
             cam(540, 960, 1.0, 1.08), v3_resumo_texto, sfx=[(lambda c: c["dur"] * .55, "tum")]) ,
        cena(v3_lanca, [("narrador", "E as cores começaram a contar a história. Cada categoria de um jeito. Saída em vermelho.", .1)],
             cam(540, 900, 1.02, 1.13), sfx=[(.4 + i * .7, "plim") for i in range(5)], musica=True),
        cena(v3_pizza, [("narrador", "No mês seguinte, o lanche de sexta virou pizza feita em casa com o Davi. E sobrou dinheiro.", .15)],
             cam(540, 1000, 1.0, 1.08), v3_pizza_texto, sfx=[(lambda c: c["dur"] * .68, "enviado")], musica=True),
        cena(v3_mostra, [("neide", "Como você descobriu isso?", .15), ("rafa", "Tá tudo aqui, ó.", .15)],
             cam(540, 1100, 1.0, 1.1), v3_mostra_texto, sfx=[(0, "bipe")], cauda=.4, musica=True),
        cena(v3_fim, [("narrador", "A planilha da Rafa vem no Kit Negocie Sem Golpe. Link no perfil. E você… já sabe pra onde vai o seu?", .15)],
             cam(510, 980, 1.0, 1.16), v3_fim_texto, cauda=1.0, musica=True),
    ])
# a cena das cores (zoom na planilha) vem antes do resumo, como no roteiro
_c = VIDEO3["cenas"]
_c[6], _c[7] = _c[7], _c[6]
VIDEOS = {"1": VIDEO1, "2": VIDEO2, "3": VIDEO3}


# ------------------------------------------------------------------ tempo, legenda, som
def montar(v):
    ini = 0.0
    for i, s in enumerate(v["cenas"]):
        cur, s["clips"] = 0.0, []
        for quem, fala, pausa in s["falas"]:
            a = voz(quem, fala, v.get("ritmo", 1.0))
            cur += pausa
            s["clips"].append(dict(quem=quem, texto=fala, a=a, ini=cur, fim=cur + len(a) / SR))
            cur += len(a) / SR
        s["ini"], s["dur"], s["idx"] = ini, round(max(s["min"], cur + s["cauda"]) * 30) / 30, i
        ini += s["dur"]
    return ini


def contexto(s, t):
    def ab(quem):
        for cl in s["clips"]:
            if cl["quem"] == quem and cl["ini"] <= t < cl["fim"]:          # só quem fala mexe a boca
                return m.abertura(cl["a"], cl["ini"], t)
        return 0.0
    return dict(t=t, dur=s["dur"], n=int((s["ini"] + t) * 12), idx=s["idx"], ab=ab,
                ini=lambda i: s["clips"][i]["ini"], fim=lambda i: s["clips"][i]["fim"])


def legenda(d, s, t, perigo):
    for cl in s["clips"]:
        if not cl["ini"] <= t < cl["fim"] + .12:
            continue
        ps = cl["texto"].split()
        pesos = [len(p) + 2 + (5 if p[-1] in ".?!:…" else 0) for p in ps]
        ac = np.cumsum([0] + pesos) / sum(pesos) * (cl["fim"] - cl["ini"]) + cl["ini"]
        atual = min(len(ps) - 1, max(0, int(np.searchsorted(ac, t, "right")) - 1))
        grupos, g = [], []
        for i, p in enumerate(ps):
            g.append((i, p))
            if len(g) == 4 or p[-1] in ".?!:":
                grupos.append(g)
                g = []
        if g:
            grupos.append(g)
        grupo = next(g for g in grupos if any(i == atual for i, _ in g))
        f = F(76)
        while sum(d.textlength(p + " ", font=f) for _, p in grupo) > 930:
            f = F(f.size - 4)
        larg = sum(d.textlength(p + " ", font=f) for _, p in grupo) - d.textlength(" ", font=f)
        d.rounded_rectangle((W / 2 - larg / 2 - 34, 1390, W / 2 + larg / 2 + 34, 1520), radius=30, fill=(8, 10, 18, 222))
        x = W / 2 - larg / 2
        for i, p in grupo:
            cor = (255, 92, 84) if re.sub(r"[^\wà-ú]", "", p.lower()) in perigo else AMARELO if i == atual else BRANCO
            d.text((x, 1488), p, font=f, fill=cor, anchor="ls", stroke_width=5, stroke_fill=INK)
            x += d.textlength(p + " ", font=f)


def quadro(v, q):
    tg = q / 30
    s = next((s for s in v["cenas"] if s["ini"] <= tg < s["ini"] + s["dur"]), v["cenas"][-1])
    t = min(tg - s["ini"], s["dur"] - 1 / 30)
    n = int(tg * 12)
    chave = (v["id"], s["idx"], n)
    if _cache.get("pose_chave") != chave:                      # personagens a 12 quadros/s
        c = contexto(s, max(0.0, n / 12 - s["ini"]))
        m.BOIL = n % 3 * 7
        _cache["pose"] = s["draw"](c)
        _cache["pose_chave"] = chave
        m.BOIL = 0
    c = contexto(s, t)
    cx, cy, z = s["cam"](c)
    w, h = W / z, H / z
    x0, y0 = min(max(cx - w / 2, 0), W - w), min(max(cy - h / 2, 0), H - h)
    im = _cache["pose"].resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + w, y0 + h))
    if s["frio"]:
        im = Image.fromarray(np.clip(np.asarray(im, np.float32) * np.array((.84, .92, 1.06), np.float32), 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im, "RGBA")
    if s["textos"]:
        s["textos"](d, c)
    legenda(d, s, t, v["perigo"])
    d.text((W / 2, 1356), "História fictícia · material educativo", font=F(30, False), fill=(246, 246, 252), anchor="mm",
           stroke_width=4, stroke_fill=(12, 10, 16))
    return im


def efeito(nome):
    def x(s):
        return np.arange(int(SR * s)) / SR

    def tom(f, s, vol, queda):
        a = x(s)
        return vol * np.sin(2 * np.pi * f * a) * np.exp(-a * queda) * np.minimum(1, a / .004)

    def junta(*partes):
        n = max(int(SR * t0) + len(a) for t0, a in partes)
        o = np.zeros(n)
        for t0, a in partes:
            o[int(SR * t0):int(SR * t0) + len(a)] += a
        return o
    if nome == "tum":
        return tom(68, .5, .7, 9)
    if nome == "porta":
        return junta((0, tom(90, .3, .8, 16)), (0, tom(180, .12, .3, 40)))
    if nome == "plim":
        return junta((0, tom(1318, .5, .18, 8)), (.04, tom(1976, .45, .12, 9)))
    if nome == "bipe":
        return tom(1850, .09, .25, 14)
    if nome == "toque":
        return junta((0, tom(880, .18, .2, 5)), (.2, tom(988, .18, .2, 5)))
    if nome == "tecla":
        return tom(1500, .035, .14, 90)
    if nome == "enviado":
        return junta((0, tom(660, .12, .2, 18)), (.09, tom(990, .2, .2, 14)))
    if nome == "pingo":
        a = x(.11)
        return .22 * np.sin(2 * np.pi * (900 - 2600 * a) * a) * np.exp(-a * 30)
    if nome == "coracao":
        return junta((0, tom(62, .14, .45, 22)), (.19, tom(55, .14, .3, 22)))
    if nome == "grave":
        a = x(1.8)
        return .08 * np.sin(2 * np.pi * 55 * a) * np.minimum(1, a / .4) * np.minimum(1, (1.8 - a) / .5)
    raise ValueError(nome)


def audio(v, total, destino):
    mix = np.zeros(int(total * SR) + SR, np.float32)

    def soma(t0, a, vol=1.0):
        i = max(0, int(t0 * SR))
        a = a[:max(0, len(mix) - i)]
        mix[i:i + len(a)] += (a * vol).astype(np.float32)
    for s in v["cenas"]:
        for cl in s["clips"]:
            pico = np.max(np.abs(cl["a"])) or 1
            soma(s["ini"] + cl["ini"], cl["a"], .8 / pico)
        c = contexto(s, 0)
        for quando, nome in s["sfx"]:
            tt = quando(c) if callable(quando) else quando
            if tt < s["dur"]:
                soma(s["ini"] + tt, efeito(nome), .8)
        if s["musica"]:                                             # piano sintetizado, bem abaixo da voz
            k = 0
            while k * .5 < s["dur"] - .3:
                soma(s["ini"] + k * .5, nota((261.6, 329.6, 392.0, 329.6)[k % 4], .9, .06))
                k += 1
    mix = np.clip(mix[:int(total * SR)], -1, 1)
    cru = destino.with_suffix(".cru.wav")
    with wave.open(str(cru), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())

    def lufs(arq):
        r = subprocess.run([nv.FF, "-hide_banner", "-i", str(arq), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True)
        return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)[-1])
    ganho = -14 - lufs(cru)
    for _ in range(3):
        nv.run(["-i", str(cru), "-af", f"volume={ganho:.2f}dB,alimiter=limit=0.82:level=false", "-ar", "48000", "-ac", "2", str(destino)])
        medido = lufs(destino)
        if abs(medido + 14) < .4:
            break
        ganho += -14 - medido
    return medido


def main():
    v = VIDEOS[sys.argv[1]]
    total = montar(v)
    OUT.mkdir(parents=True, exist_ok=True)
    nv.TMP.mkdir(parents=True, exist_ok=True)
    print(f"{v['id']}: {total:.1f}s", [round(s["dur"], 1) for s in v["cenas"]], flush=True)
    if "--quadros" in sys.argv:
        ts = [s["ini"] + s["dur"] * f for s in v["cenas"] for f in (.3, .85)]
        cols = 6
        folha = Image.new("RGB", (360 * cols, 640 * ((len(ts) + cols - 1) // cols)))
        for i, t in enumerate(ts):
            folha.paste(quadro(v, int(t * 30)).resize((360, 640), Image.LANCZOS), ((i % cols) * 360, (i // cols) * 640))
        folha.save(OUT / f"{v['id']}-quadros.png")
        return
    wav, mudo, final = nv.TMP / f"{v['id']}.wav", nv.TMP / f"{v['id']}-mudo.mp4", OUT / f"{v['id']}.mp4"
    medido = audio(v, total, wav)
    p = subprocess.Popen([nv.FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30",
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-pix_fmt", "yuv420p", str(mudo)],
                         stdin=subprocess.PIPE)
    for q in range(int(round(total * 30))):
        p.stdin.write(quadro(v, q).tobytes())
    p.stdin.close()
    p.wait()
    nv.run(["-i", str(mudo), "-i", str(wav), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(final)])
    print(json.dumps({"arquivo": str(final), "duracao": round(total, 2), "lufs": medido,
                      "MB": round(final.stat().st_size / 1e6, 1)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
