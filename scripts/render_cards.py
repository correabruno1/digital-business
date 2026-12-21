"""Gera identidade visual e vídeos de cartões (texto na tela) da Vitrin3 Inteligente.

Uso:
  python scripts/render_cards.py brand                      -> workspace/brand/*.png
  python scripts/render_cards.py video <spec.json> <saida>  -> um .mp4 por vídeo do spec

Requer: Pillow e ffmpeg. Narração automática opcional: se um cartão tiver "fala",
a voz é gerada com Piper (pt_BR-faber-medium, gratuito/offline) e a duração do cartão
passa a ser max(dur, duração da fala + 0,5 s). Sem "fala", o cartão fica em silêncio.
Modelo de voz: assets/voices/pt_BR-faber-medium.onnx no repositório (ou PIPER_VOICE).
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

BG, MINT, CREAM, GOLD = "#0F3D3E", "#3DDC97", "#F7F3E9", "#FFC857"
FONT_DIRS = ["/usr/share/fonts/opentype/inter", "C:/Windows/Fonts"]


def font(name, size):
    for d in FONT_DIRS:
        p = os.path.join(d, name)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.truetype("arial.ttf", size)


def wrap(draw, text, f, width):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split():
            t = (cur + " " + w).strip()
            if draw.textlength(t, font=f) <= width:
                cur = t
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def wordmark(draw, x, y, size, center=True):
    """Escreve 'Vitrin3 Inteligente' com o '3' em verde-menta."""
    f = font("InterDisplay-Black.otf", size)
    parts = [("Vitrin", CREAM), ("3", MINT), (" Inteligente", CREAM)]
    total = sum(draw.textlength(t, font=f) for t, _ in parts)
    cx = x - total / 2 if center else x
    for t, c in parts:
        draw.text((cx, y), t, font=f, fill=c)
        cx += draw.textlength(t, font=f)


def brand(out):
    os.makedirs(out, exist_ok=True)
    # Avatar (corte circular no TikTok/YouTube): monograma V3
    im = Image.new("RGB", (1024, 1024), BG)
    d = ImageDraw.Draw(im)
    d.ellipse((112, 112, 912, 912), outline=MINT, width=18)
    f = font("InterDisplay-Black.otf", 400)
    wv, w3 = d.textlength("V", font=f), d.textlength("3", font=f)
    x = 512 - (wv + w3) / 2
    d.text((x, 512), "V", font=f, fill=CREAM, anchor="lm")
    d.text((x + wv, 512), "3", font=f, fill=MINT, anchor="lm")
    im.save(os.path.join(out, "avatar-1024.png"))
    im.resize((200, 200), Image.LANCZOS).save(os.path.join(out, "avatar-200.png"))

    # Banner do YouTube 2560x1440 (área segura central 1546x423)
    im = Image.new("RGB", (2560, 1440), BG)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 1380, 2560, 1440), fill=MINT)
    wordmark(d, 1280, 600, 120)
    d.text((1280, 790), "Dinheiro organizado, um passo de cada vez", font=font("Inter-SemiBold.otf", 52), fill=MINT, anchor="mm")
    im.save(os.path.join(out, "youtube-banner-2560x1440.png"))

    # Wordmark horizontal (thumbnails, link na bio)
    im = Image.new("RGB", (1600, 400), BG)
    d = ImageDraw.Draw(im)
    wordmark(d, 800, 130, 120)
    d.text((800, 300), "Dinheiro organizado, um passo de cada vez", font=font("Inter-SemiBold.otf", 44), fill=MINT, anchor="mm")
    im.save(os.path.join(out, "wordmark-1600x400.png"))


def card(path, c):
    W, H = 1080, 1920
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    wordmark(d, W / 2, 170, 54)
    y = 520
    if c.get("badge"):
        d.rounded_rectangle((W / 2 - 70, y, W / 2 + 70, y + 140), radius=36, fill=MINT)
        d.text((W / 2, y + 70), c["badge"], font=font("InterDisplay-Black.otf", 90), fill=BG, anchor="mm")
        y += 200
    f = font("InterDisplay-Black.otf", c.get("size", 88))
    color = GOLD if c.get("style") == "aviso" else CREAM
    for line in wrap(d, c["title"], f, 900):
        d.text((W / 2, y), line, font=f, fill=color, anchor="ma")
        y += int(f.size * 1.18)
    if c.get("sub"):
        y += 40
        fs = font("Inter-SemiBold.otf", 52)
        for line in wrap(d, c["sub"], fs, 880):
            d.text((W / 2, y), line, font=fs, fill=MINT, anchor="ma")
            y += 66
    if c.get("note"):
        fn = font("Inter-SemiBold.otf", 38)
        ny = 1380
        for line in wrap(d, c["note"], fn, 880):
            d.text((W / 2, ny), line, font=fn, fill=GOLD, anchor="ma")
            ny += 50
    d.text((W / 2, 1520), "@vitrin3inteligente", font=font("Inter-SemiBold.otf", 40), fill=CREAM, anchor="ma")
    im.save(path)


_REPO_VOICE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "voices", "pt_BR-faber-medium.onnx")
VOICE = os.environ.get("PIPER_VOICE") or (_REPO_VOICE if os.path.exists(_REPO_VOICE) else os.path.expanduser("~/.local/share/piper/pt_BR-faber-medium.onnx"))


def speak(text, wav):
    subprocess.run([sys.executable, "-m", "piper", "-m", VOICE, "-f", wav], input=text.encode("utf-8"),
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", wav],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def video(spec_path, out):
    os.makedirs(out, exist_ok=True)
    specs = json.load(open(spec_path, encoding="utf-8"))
    for v in specs:
        with tempfile.TemporaryDirectory() as tmp:
            lst, alst, narrated = [], [], any(c.get("fala") for c in v["cards"])
            for i, c in enumerate(v["cards"]):
                p = os.path.join(tmp, f"{i:02d}.png")
                card(p, c)
                if narrated:
                    raw, pad = os.path.join(tmp, f"{i:02d}.wav"), os.path.join(tmp, f"{i:02d}p.wav")
                    if c.get("fala"):
                        c["dur"] = round(max(c["dur"], speak(c["fala"], raw) + 0.5), 2)
                        src = ["-i", raw]
                    else:
                        src = ["-f", "lavfi", "-i", "anullsrc=r=22050:cl=mono"]
                    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *src, "-af", f"apad,atrim=0:{c['dur']}",
                                    "-ar", "44100", "-ac", "2", pad], check=True)
                    alst.append(f"file '{pad}'")
                lst.append(f"file '{p}'\nduration {c['dur']}")
            lst.append(f"file '{p}'")  # concat exige repetir o último quadro
            open(os.path.join(tmp, "list.txt"), "w").write("\n".join(lst))
            dst = os.path.join(out, v["id"] + ".mp4")
            total = round(sum(c["dur"] for c in v["cards"]), 2)
            if narrated:
                open(os.path.join(tmp, "alist.txt"), "w").write("\n".join(alst))
                audio = ["-f", "concat", "-safe", "0", "-i", os.path.join(tmp, "alist.txt")]
            else:
                audio = ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(tmp, "list.txt"),
                            *audio, "-t", str(total),
                            "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "23",
                            "-c:a", "aac", "-shortest", "-movflags", "+faststart", dst], check=True)
            card(os.path.join(out, v["id"] + "-capa.png"), v["cards"][0])
            print(dst, f"{total}s")


if __name__ == "__main__":
    if sys.argv[1] == "brand":
        brand(sys.argv[2] if len(sys.argv) > 2 else "workspace/brand")
    else:
        video(sys.argv[2], sys.argv[3])
