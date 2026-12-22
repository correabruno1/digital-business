"""Gera versões narradas dos vídeos (ElevenLabs via API, ou voz pt-BR do Windows).

Voz: se ELEVENLABS_API_KEY estiver no ambiente ou no .env da raiz, usa a voz
ElevenLabs ELEVEN_VOICE_ID (padrão YU8EsJtXFMyKMxYtheDk, "Mario", pt-BR).
Os áudios ficam em cache (workspace/media/narrado/_cache_eleven/) para não
gastar créditos duas vezes no mesmo texto. Sem chave, cai na voz do Windows.
Forçar: --voz windows | --voz eleven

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

import hashlib
import os

import imageio_ffmpeg

ROOT = Path(__file__).resolve().parents[2]
VIDEO_DIR = ROOT / "publishing" / "approved" / "video"
OUT_DIR = ROOT / "workspace" / "media" / "narrado"
TMP = OUT_DIR / "_tmp"
FF = imageio_ffmpeg.get_ffmpeg_exe()
TEMPO = 1.15  # aceleração leve da voz (Windows)
TEMPO_ELEVEN = 1.05  # a voz ElevenLabs já tem ritmo natural
CACHE = OUT_DIR / "_cache_eleven"
VOICE_ID_PADRAO = "YU8EsJtXFMyKMxYtheDk"


def carregar_env():
    """Lê .env da raiz (KEY=valor) sem imprimir nada; não sobrescreve o ambiente."""
    env = ROOT / ".env"
    if not env.exists():
        return
    for linha in env.read_text(encoding="utf-8").splitlines():
        linha = linha.strip()
        if linha and not linha.startswith("#") and "=" in linha:
            k, v = linha.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def eleven_tts(texto: str, wav: Path):
    """Sintetiza com ElevenLabs e grava WAV (com cache por texto+voz)."""
    import requests
    voz = os.environ.get("ELEVEN_VOICE_ID", VOICE_ID_PADRAO)
    modelo = os.environ.get("ELEVEN_MODEL", "eleven_multilingual_v2")
    CACHE.mkdir(parents=True, exist_ok=True)
    h = hashlib.sha1(f"{voz}|{modelo}|{texto}".encode()).hexdigest()[:16]
    mp3 = CACHE / f"{h}.mp3"
    if not mp3.exists():
        r = requests.post(
            f"https://api.elevenlabs.io/v1/text-to-speech/{voz}?output_format=mp3_44100_128",
            headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"},
            json={"text": texto, "model_id": modelo, "language_code": "pt",
                  "voice_settings": {"stability": 0.5, "similarity_boost": 0.8, "style": 0.2}},
            timeout=120)
        if r.status_code != 200:
            raise SystemExit(f"ElevenLabs recusou ({r.status_code}): {r.text[:300]}\n"
                             "Se a voz não estiver liberada na API do seu plano, gere pela interface "
                             f"e salve os MP3 em {CACHE} (ver README da pasta).")
        mp3.write_bytes(r.content)
    run(["-i", str(mp3), "-ar", "44100", "-ac", "1", str(wav)])

PECAS = {
    "02-tiktok-3-ideias-me-poupe": "publishing/approved/2026-12-16-tiktok-me-poupe-02.md",
    "04-shorts-contas-atrasadas": "publishing/published/2026-12-16-youtube-shorts-sem-oferta-04.md",
    "05-tiktok-dinheiro-a-dois-casais": "publishing/approved/2026-12-16-tiktok-casais-05.md",
}


def segmentos(md: str):
    gancho = re.search(r'^Falado:\s*"(.+?)"\s*$', md, re.M).group(1)
    bloco = md.split("## Roteiro falado", 1)[1].split("\n## ", 1)[0]
    segs = []
    # Formato A (lotes 1–2): fala entre aspas na própria linha do segmento.
    # Formato B (lote 3+): linha seguinte "Falado: "..."".
    for ini, fim, resto, falado in re.findall(
            r'\*\*(\d+)[–-](\d+)s\*\*\s*—\s*(.+)(?:\nFalado:\s*"(.+?)"\s*$)?', bloco, re.M):
        if falado:
            segs.append((int(ini), int(fim), falado))
            continue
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
    args = sys.argv[1:]
    forcar = None
    if "--voz" in args:
        i = args.index("--voz")
        forcar = args[i + 1]
        del args[i:i + 2]
    carregar_env()
    eleven = forcar == "eleven" or (forcar is None and bool(os.environ.get("ELEVENLABS_API_KEY")))
    if len(args) > 1:
        VIDEO_DIR = Path(args[0]).resolve()
        PECAS = dict(a.split("=", 1) for a in args[1:])
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    TMP.mkdir(exist_ok=True)
    global TEMPO
    if eleven:
        TEMPO = TEMPO_ELEVEN
        print("voz: ElevenLabs", os.environ.get("ELEVEN_VOICE_ID", VOICE_ID_PADRAO))
    else:
        import pyttsx3
        eng = pyttsx3.init()
        voz = next(v for v in eng.getProperty("voices") if "PT-BR" in v.id.upper())
        eng.setProperty("voice", voz.id)
        eng.setProperty("rate", 200)
        print("voz: Windows", voz.id)

    # pyttsx3 trava num segundo runAndWait no Windows: sintetiza tudo numa só rodada.
    todos = {}
    for vid, md_path in PECAS.items():
        segs = segmentos((ROOT / md_path).read_text(encoding="utf-8"))
        todos[vid] = []
        for i, (ini, fim, texto) in enumerate(segs):
            w = TMP / f"{vid}-{i}.wav"
            if eleven:
                eleven_tts(texto, w)
            else:
                eng.save_to_file(texto, str(w))
            todos[vid].append((ini, fim, w))
    if not eleven:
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
