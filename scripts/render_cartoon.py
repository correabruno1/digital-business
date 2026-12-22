"""Vídeos narrados com fundo cartoon animado (stickman, caixas e objetos sendo destruídos).

Tudo é desenhado em código (Pillow) — nenhum clipe de terceiros. Para cada vídeo do spec:
  1. sintetiza a fala de cada segmento (reaproveita narrar_videos.py),
  2. cada cartão dura max(dur do spec, fala + 0.5s),
  3. renderiza o fundo animado com o texto do cartão por cima,
  4. muxa vídeo + áudio em workspace/media/cartoon/<id>.mp4.

Uso:
  python scripts/render_cartoon.py <spec.json> <pasta_pecas_md> [--voz windows|eleven] [--so <id>] [--fps 30]
  ex.: python scripts/render_cartoon.py workspace/scripts/videos-lote4.json publishing/drafts --so l4-01-manha-folha-dividas

Nome da peça .md: qualquer arquivo em <pasta_pecas_md> que termine com "<id>.md".
"""
import json, math, os, random, subprocess, sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "workspace" / "scripts"))
import narrar_videos as nv  # noqa: E402  (TTS, segmentos, duração)

W, H = 1080, 1920
OUT = ROOT / "workspace" / "media" / "cartoon"
GROUND = 1330          # linha do chão
INK = (25, 25, 35)
CREAM, GOLD, MINT = (247, 243, 233), (255, 200, 87), (61, 220, 151)
PALETAS = [  # (céu topo, céu base, colinas, chão)
    ((90, 170, 255), (190, 230, 255), (120, 200, 140), (88, 160, 96)),
    ((255, 150, 110), (255, 220, 150), (200, 120, 130), (150, 90, 100)),
    ((60, 70, 150), (140, 120, 200), (90, 90, 160), (60, 60, 120)),
    ((110, 210, 200), (220, 250, 230), (90, 180, 150), (60, 140, 110)),
    ((250, 190, 90), (255, 240, 190), (230, 160, 90), (180, 120, 70)),
]
CORES_CAIXA = [(255, 107, 107), (255, 200, 87), (61, 220, 151), (90, 160, 255), (190, 120, 255)]


def fonte(nome, tam):
    for p in (f"C:/Windows/Fonts/{nome}", f"/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, tam)
    return ImageFont.load_default()


F_TIT = {s: fonte("seguibl.ttf", s) for s in (64, 72, 80, 88)}
F_SUB = fonte("seguisb.ttf", 46)
F_TAG = fonte("seguisb.ttf", 36)


def ease_out(t):
    return 1 - (1 - min(max(t, 0), 1)) ** 3


def quebra(draw, texto, f, largura):
    linhas = []
    for par in texto.split("\n"):
        atual = ""
        for w in par.split():
            t = (atual + " " + w).strip()
            if draw.textlength(t, font=f) <= largura:
                atual = t
            else:
                linhas.append(atual)
                atual = w
        linhas.append(atual)
    return linhas


# ------------------------------------------------------------------ física simples
class Bloco:
    def __init__(self, x, y, s, cor, rnd):
        self.x, self.y, self.s, self.cor = x, y, s, cor
        self.vx = self.vy = 0.0
        self.a = 0.0
        self.va = 0.0
        self.solto = False
        self.rnd = rnd

    def lancar(self, vx, vy):
        self.solto = True
        self.vx, self.vy = vx, vy
        self.va = self.rnd.uniform(-9, 9)

    def passo(self, dt):
        if not self.solto:
            return
        self.vy += 2600 * dt
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.a += self.va * dt
        chao = GROUND - self.s / 2
        if self.y > chao:
            self.y = chao
            if abs(self.vy) > 220:
                self.vy *= -0.38
                self.vx *= 0.7
                self.va *= 0.6
            else:
                self.vy = 0
                self.vx *= 0.9
                self.va *= 0.8

    def desenhar(self, d):
        h = self.s / 2
        c, s = math.cos(self.a), math.sin(self.a)
        pts = [(self.x + px * c - py * s, self.y + px * s + py * c) for px, py in ((-h, -h), (h, -h), (h, h), (-h, h))]
        d.polygon(pts, fill=self.cor, outline=INK, width=6)
        d.line([pts[0], pts[2]], fill=(*INK,), width=4)


class Bola:
    """Bola de demolição que cai de cima e bate na torre."""
    def __init__(self, x, y):
        self.x, self.y, self.r = x, y, 70
        self.vx, self.vy = 0.0, 0.0


# ------------------------------------------------------------------ cenas (cada uma é um ciclo de ~4 s)
class Cena:
    """Estado de uma cena animada. t em segundos desde o começo do cartão."""
    def __init__(self, tipo, seed):
        self.tipo = tipo
        self.rnd = random.Random(seed)
        self.blocos = []
        self.bola = None
        self.fragmentos = []
        self.t = 0.0
        base = 640
        if tipo == "torre":      # stickman chuta a torre de caixas
            for i in range(4):
                for j in range(3):
                    self.blocos.append(Bloco(base + j * 110, GROUND - 55 - i * 110, 108, self.rnd.choice(CORES_CAIXA), self.rnd))
        elif tipo == "bola":     # bola de demolição
            for i in range(5):
                self.blocos.append(Bloco(700 + (i % 2) * 6, GROUND - 55 - i * 110, 108, self.rnd.choice(CORES_CAIXA), self.rnd))
            self.bola = Bola(260, 560)
        elif tipo == "pulo":     # stickman corre e pula obstáculos que explodem
            for i in range(3):
                self.blocos.append(Bloco(560 + i * 230, GROUND - 55, 108, self.rnd.choice(CORES_CAIXA), self.rnd))
        elif tipo == "dominó":   # fila de dominós de caixas altas
            for i in range(7):
                self.blocos.append(Bloco(300 + i * 110, GROUND - 90, 150, self.rnd.choice(CORES_CAIXA), self.rnd))
        self.boneco_x = 120.0

    def explodir(self, bl):
        for _ in range(7):
            self.fragmentos.append([bl.x, bl.y, self.rnd.uniform(-520, 520), self.rnd.uniform(-1100, -200), self.rnd.uniform(10, 24), bl.cor, 0.0])

    def passo(self, dt):
        self.t += dt
        t = self.t
        if self.tipo == "torre":
            self.boneco_x = min(520, 120 + t * 330) if t < 1.7 else 520 - min(1, (t - 1.7) * 2) * 40
            if 1.5 < t < 1.55 or (t >= 1.55 and not any(b.solto for b in self.blocos)):
                for b in self.blocos:
                    b.lancar(self.rnd.uniform(250, 900) * (1 + (GROUND - b.y) / 1500), -self.rnd.uniform(500, 1500))
        elif self.tipo == "bola":
            bo = self.bola
            if t < 1.0:
                bo.x = 260 + 0 * t
                bo.y = 560 + 40 * math.sin(t * 6)
            else:
                # primeiro cai até o chão; só depois rola e bate na torre
                bo.vy += 2600 * dt
                bo.y = min(GROUND - bo.r, bo.y + bo.vy * dt)
                if bo.y >= GROUND - bo.r:
                    bo.vx = 1500 if bo.x < 640 else bo.vx * 0.96
                    bo.x = min(bo.x + bo.vx * dt, 900)
            for b in self.blocos:
                if not b.solto and abs(bo.x - b.x) < bo.r + 55 and abs(bo.y - b.y) < bo.r + 55:
                    b.lancar(self.rnd.uniform(500, 1100), -self.rnd.uniform(300, 1300))
                    self.explodir(b)
        elif self.tipo == "pulo":
            self.boneco_x = 100 + t * 330
            for b in self.blocos:
                if not b.solto and self.boneco_x > b.x - 80:
                    b.lancar(self.rnd.uniform(-200, 300), -self.rnd.uniform(1200, 1700))
                    self.explodir(b)
        elif self.tipo == "dominó":
            t0 = 0.8
            for i, b in enumerate(self.blocos):
                if t > t0 + i * 0.28 and not b.solto:
                    b.lancar(0, 0)
                    b.va = 2.6
                    b.vx = 330
        for b in self.blocos:
            if b.solto and self.tipo == "dominó":
                b.vy += 2600 * dt
                b.a = min(b.a + b.va * dt, math.pi / 2 - 0.05)
                b.x += b.vx * dt * (0 if b.a >= math.pi / 2 - 0.06 else 0.35)
                b.y = min(b.y, GROUND - 75)
            else:
                b.passo(dt)
        for f in self.fragmentos:
            f[3] += 2600 * dt
            f[0] += f[2] * dt
            f[1] += f[3] * dt
            f[6] += dt
            if f[1] > GROUND - f[4]:
                f[1] = GROUND - f[4]
                f[3] *= -0.3
                f[2] *= 0.7

    def desenhar(self, d, t):
        for b in self.blocos:
            if self.tipo == "dominó":
                self._domino(d, b)
            else:
                b.desenhar(d)
        for fx, fy, _, _, s, cor, age in self.fragmentos:
            if age < 2.2:
                d.rectangle((fx - s, fy - s, fx + s, fy + s), fill=cor, outline=INK, width=3)
        if self.bola:
            bo = self.bola
            d.line((bo.x, 0, bo.x, bo.y - bo.r), fill=INK, width=8) if self.t < 1.0 else None
            d.ellipse((bo.x - bo.r, bo.y - bo.r, bo.x + bo.r, bo.y + bo.r), fill=(70, 70, 85), outline=INK, width=8)
            d.ellipse((bo.x - 40, bo.y - 40, bo.x - 12, bo.y - 12), fill=(150, 150, 170))
        if self.tipo in ("torre", "pulo"):
            stickman(d, self.boneco_x, GROUND, t, correndo=(self.t < 1.6 or self.tipo == "pulo"),
                     pulo=(self.tipo == "pulo" and any(b.solto for b in self.blocos)))
        elif self.tipo in ("bola", "dominó"):
            stickman(d, 130, GROUND, t, correndo=False, comemora=self.t > 1.2)

    @staticmethod
    def _domino(d, b):
        h = b.s / 2
        c, s = math.cos(b.a), math.sin(b.a)
        pts = [(b.x + px * c - py * s, b.y + px * s + py * c) for px, py in ((-h / 2.2, -h), (h / 2.2, -h), (h / 2.2, h), (-h / 2.2, h))]
        d.polygon(pts, fill=b.cor, outline=INK, width=6)


def stickman(d, x, y, t, correndo=False, comemora=False, pulo=False):
    """Boneco de palito animado. (x,y) = pés."""
    cor = INK
    w = 12
    ciclo = math.sin(t * 14) if correndo else math.sin(t * 3) * 0.15
    altura_pulo = abs(math.sin(t * 7)) * 90 if pulo else 0
    y = y - altura_pulo
    quadril = (x, y - 120)
    ombro = (x + (14 if correndo else 0), y - 235)
    cabeca = (ombro[0] + (10 if correndo else 0), ombro[1] - 52)
    d.ellipse((cabeca[0] - 44, cabeca[1] - 44, cabeca[0] + 44, cabeca[1] + 44), fill=(255, 255, 255), outline=cor, width=w)
    d.ellipse((cabeca[0] + 8, cabeca[1] - 10, cabeca[0] + 18, cabeca[1] + 0), fill=cor)
    d.line([ombro, quadril], fill=cor, width=w)
    for sinal in (1, -1):  # pernas
        joelho = (quadril[0] + sinal * ciclo * 52, quadril[1] + 62)
        pe = (quadril[0] + sinal * ciclo * 85, y if not pulo else quadril[1] + 112)
        d.line([quadril, joelho, pe], fill=cor, width=w, joint="curve")
    for sinal in (1, -1):  # braços
        if comemora:
            mao = (ombro[0] + sinal * 70, ombro[1] - 95 + math.sin(t * 10 + sinal) * 18)
            cot = (ombro[0] + sinal * 38, ombro[1] - 38)
        else:
            cot = (ombro[0] - sinal * ciclo * 30, ombro[1] + 52)
            mao = (ombro[0] - sinal * ciclo * 62, ombro[1] + 100)
        d.line([ombro, cot, mao], fill=cor, width=w, joint="curve")


# ------------------------------------------------------------------ fundo e texto
def fundo(d, im, pal, t):
    topo, base, colina, chao = pal
    for y in range(0, GROUND, 6):
        k = y / GROUND
        cor = tuple(int(topo[i] + (base[i] - topo[i]) * k) for i in range(3))
        d.rectangle((0, y, W, y + 6), fill=cor)
    sol_y = 860 + 12 * math.sin(t * 1.2)
    d.ellipse((800, sol_y - 80, 960, sol_y + 80), fill=(255, 236, 140), outline=INK, width=6)
    for i, (cx, cy, esc) in enumerate(((140, 880, 1.0), (620, 780, 0.8), (930, 1000, 1.2))):
        ox = (cx + t * (12 + i * 5)) % (W + 300) - 150
        for dx, dy, r in ((-50, 10, 46), (0, -20, 60), (55, 8, 48)):
            d.ellipse((ox + dx * esc - r * esc, cy + dy * esc - r * esc, ox + dx * esc + r * esc, cy + dy * esc + r * esc), fill=(255, 255, 255))
    d.polygon([(0, GROUND), (0, GROUND - 220), (260, GROUND - 320), (560, GROUND - 180), (820, GROUND - 290), (W, GROUND - 200), (W, GROUND)], fill=colina, outline=INK, width=5)
    d.rectangle((0, GROUND, W, H), fill=chao)
    d.line((0, GROUND, W, GROUND), fill=INK, width=8)
    for x in range(-int(t * 120) % 120 - 120, W, 120):
        d.line((x, GROUND + 70, x + 60, GROUND + 70), fill=INK, width=5)


def texto(d, c, t_card, w_marca):
    """Título + subtítulo em painel com contorno, com entrada animada no começo do cartão."""
    e = ease_out(t_card / 0.35)
    off = int((1 - e) * 60)
    f = F_TIT[c.get("size", 80) if c.get("size", 80) in F_TIT else 80]
    cor = GOLD if c.get("style") == "aviso" else CREAM
    linhas = quebra(d, c["title"], f, 900)
    sub = quebra(d, c["sub"], F_SUB, 880) if c.get("sub") else []
    alt = len(linhas) * int(f.size * 1.2) + (len(sub) * 58 + 36 if sub else 0) + 60
    y0 = 300 + off
    caixa = (60, y0, W - 60, y0 + alt)
    d.rounded_rectangle(caixa, radius=44, fill=(20, 28, 48), outline=INK, width=8)
    y = y0 + 30
    for ln in linhas:
        d.text((W / 2, y), ln, font=f, fill=cor, anchor="ma", stroke_width=4, stroke_fill=INK)
        y += int(f.size * 1.2)
    if sub:
        y += 14
        for ln in sub:
            d.text((W / 2, y), ln, font=F_SUB, fill=MINT, anchor="ma")
            y += 58
    d.text((W / 2, 110), w_marca, font=F_TAG, fill=(255, 255, 255), anchor="ma", stroke_width=4, stroke_fill=INK)
    if c.get("note"):
        d.text((W / 2, 1520), c["note"], font=F_TAG, fill=GOLD, anchor="ma", stroke_width=3, stroke_fill=INK)


TIPOS = ["torre", "bola", "pulo", "dominó"]


def renderizar(v, durs, saida_mudo, fps, marca="Vitrin3 Inteligente"):
    seed = sum(map(ord, v["id"]))
    pal = PALETAS[seed % len(PALETAS)]
    cmd = [nv.FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", str(saida_mudo)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    ordem = TIPOS[seed % len(TIPOS):] + TIPOS[:seed % len(TIPOS)]
    tempo_global = 0.0
    for i, (c, dur) in enumerate(zip(v["cards"], durs)):
        cena = Cena(ordem[i % len(ordem)], seed + i)
        n = int(round(dur * fps))
        for k in range(n):
            t = k / fps
            cena.passo(1 / fps)
            im = Image.new("RGB", (W, H))
            d = ImageDraw.Draw(im, "RGBA")
            fundo(d, im, pal, tempo_global + t)
            cena.desenhar(d, tempo_global + t)
            texto(d, c, t, marca)
            p.stdin.write(im.tobytes())
        tempo_global += dur
    p.stdin.close()
    p.wait()


def main():
    args = sys.argv[1:]

    def opt(nome, padrao=None):
        if nome in args:
            i = args.index(nome)
            val = args[i + 1]
            del args[i:i + 2]
            return val
        return padrao

    voz = opt("--voz", "windows")
    so = opt("--so")
    fps = int(opt("--fps", "30"))
    spec_path, pasta_md = Path(args[0]), Path(args[1])
    specs = json.load(open(spec_path, encoding="utf-8"))
    if so:
        specs = [v for v in specs if v["id"] == so]
    nv.carregar_env()
    OUT.mkdir(parents=True, exist_ok=True)
    nv.OUT_DIR.mkdir(parents=True, exist_ok=True)
    nv.TMP.mkdir(exist_ok=True)
    eleven = voz == "eleven"
    if eleven:
        nv.TEMPO = nv.TEMPO_ELEVEN
    else:
        import pyttsx3
        eng = pyttsx3.init()
        eng.setProperty("voice", next(x for x in eng.getProperty("voices") if "PT-BR" in x.id.upper()).id)
        eng.setProperty("rate", 200)

    todos = {}
    for v in specs:
        md = next(pasta_md.glob(f"*{v['id']}.md")).read_text(encoding="utf-8")
        segs = nv.segmentos(md)
        assert len(segs) == len(v["cards"]), f"{v['id']}: {len(segs)} falas x {len(v['cards'])} cartões"
        wavs = []
        for i, (ini, fim, tx) in enumerate(segs):
            w = nv.TMP / f"cartoon-{v['id']}-{i}.wav"
            (nv.eleven_tts(tx, w) if eleven else eng.save_to_file(tx, str(w)))
            wavs.append((fim - ini, w))
        todos[v["id"]] = wavs
    if not eleven:
        eng.runAndWait()

    for v in specs:
        wavs = todos[v["id"]]
        durs, partes = [], []
        for i, (dspec, w) in enumerate(wavs):
            fala = nv.duracao(w) / nv.TEMPO
            dur = max(dspec, fala + 0.5)
            durs.append(dur)
            seg = nv.TMP / f"cartoon-{v['id']}-a{i}.wav"
            nv.run(["-i", str(w), "-af", f"aresample=44100,atempo={nv.TEMPO},adelay=150:all=1,apad,volume=1.4",
                    "-t", f"{dur:.3f}", "-ac", "1", str(seg)])
            partes.append(seg)
        lista = nv.TMP / f"cartoon-{v['id']}-lista.txt"
        lista.write_text("".join(f"file '{x.as_posix()}'\n" for x in partes), encoding="utf-8")
        audio = nv.TMP / f"cartoon-{v['id']}-audio.wav"
        nv.run(["-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy", str(audio)])
        mudo = nv.TMP / f"cartoon-{v['id']}-mudo.mp4"
        print(f"{v['id']}: renderizando {sum(durs):.1f}s ...", flush=True)
        renderizar(v, durs, mudo, fps)
        final = OUT / f"{v['id']}.mp4"
        nv.run(["-i", str(mudo), "-i", str(audio), "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest",
                "-movflags", "+faststart", str(final)])
        print("ok:", final)


if __name__ == "__main__":
    main()
