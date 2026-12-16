"""Gera versões narradas (voz sintética pt-BR do Windows) dos vídeos do lote 1.

Lê o "Roteiro falado" de cada peça .md, sintetiza cada trecho, estica cada
cartão do vídeo até a fala terminar e grava um novo .mp4
em workspace/media/narrado/. Os vídeos originais não são alterados.

Uso:
  python workspace/scripts/narrar_videos.py                      (lote 1: peças 02, 04, 05)
  python workspace/scripts/narrar_videos.py <pasta_videos> <id>=<peca.md> ...
"""
import re
import sys
import subprocess
import wave
from pathlib import Path

import imageio_ffmpeg
import pyttsx3

ROOT = Path(__file__).resolve().parents[2]
VIDEO_DIR = ROOT / "publishing" / "approved" / "video"
OUT_DIR = ROOT / "workspace" / "media" / "narrado"
TMP = OUT_DIR / "_tmp"
FF = imageio_ffmpeg.get_ffmpeg_exe()
TEMPO = 1.15  # aceleração leve da voz

PECAS = {
    "02-tiktok-3-ideias-me-poupe": "publishing/approved/2026-12-16-tiktok-me-poupe-02.md",
    "04-shorts-contas-atrasadas": "publishing/published/2026-12-16-youtube-shorts-sem-oferta-04.md",
    "05-tiktok-dinheiro-a-dois-casais": "publishing/approved/2026-12-16-tiktok-casais-05.md",
}


def segmentos(md: str):
    gancho = re.search(r'^Falado:\s*"(.+?)"\s*$', md, re.M).group(1)
    bloco = md.split("## Roteiro falado", 1)[1].split("\n## ", 1)[0]
    segs = []
    for ini, fim, resto in re.findall(r"\*\*(\d+)[–-](\d+)s\*\*\s*—\s*(.+)", bloco):
        m = re.search(r'"(.+)"', resto)
        texto = gancho if "Gancho" in resto and not m else m.group(1)
        segs.append((int(ini), int(fim), texto))
    return segs


def duracao(wav: Path) -> float:
    with wave.open(str(wav)) as w:
        return w.getnframes() / w.getframerate()


def run(args):
    subprocess.run([FF, "-hide_banner", "-loglevel", "error", "-y", *args], check=True)


def main():
    global VIDEO_DIR, PECAS
    if len(sys.argv) > 2:
        VIDEO_DIR = Path(sys.argv[1]).resolve()
        PECAS = dict(a.split("=", 1) for a in sys.argv[2:])
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    TMP.mkdir(exist_ok=True)
    eng = pyttsx3.init()
    voz = next(v for v in eng.getProperty("voices") if "PT-BR" in v.id.upper())
    eng.setProperty("voice", voz.id)
    eng.setProperty("rate", 200)

    # pyttsx3 trava num segundo runAndWait no Windows: sintetiza tudo numa só rodada.
    todos = {}
    for vid, md_path in PECAS.items():
        segs = segmentos((ROOT / md_path).read_text(encoding="utf-8"))
        todos[vid] = []
        for i, (ini, fim, texto) in enumerate(segs):
            w = TMP / f"{vid}-{i}.wav"
            eng.save_to_file(texto, str(w))
            todos[vid].append((ini, fim, w))
    eng.runAndWait()

    for vid, wavs in todos.items():
        partes = []
        for i, (ini, fim, w) in enumerate(wavs):
            fala = duracao(w) / TEMPO
            dur = max(fim - ini, fala + 0.5)
            extra = dur - (fim - ini)
            seg = TMP / f"{vid}-seg{i}.mp4"
            run(["-ss", str(ini), "-to", str(fim), "-i", str(VIDEO_DIR / f"{vid}.mp4"), "-i", str(w),
                 "-filter_complex",
                 f"[0:v]tpad=stop_mode=clone:stop_duration={extra:.3f}[v];"
                 f"[1:a]aresample=44100,atempo={TEMPO},adelay=150:all=1,apad,volume=1.4[a]",
                 "-map", "[v]", "-map", "[a]", "-t", f"{dur:.3f}",
                 "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-r", "30", "-pix_fmt", "yuv420p",
                 "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-ac", "2", str(seg)])
            partes.append(seg)
            print(f"{vid} seg {i}: cartao {fim - ini}s -> {dur:.1f}s")
        lista = TMP / f"{vid}-lista.txt"
        lista.write_text("".join(f"file '{x.as_posix()}'\n" for x in partes), encoding="utf-8")
        run(["-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy",
             "-movflags", "+faststart", str(OUT_DIR / f"{vid}-narrado.mp4")])
        print("ok:", OUT_DIR / f"{vid}-narrado.mp4")


if __name__ == "__main__":
    main()
