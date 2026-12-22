"""Gera por API (ElevenLabs) os MP3 de cada fala de um spec de história v2.

Lê a chave do .env pelo mesmo mecanismo do narrar_videos.py (nunca imprime a chave).
O spec traz "vozes": {"narrador": "<voice_id>", "pensamento": ..., "notificacao": ..., "mae": ...}.
Falas cujo MP3 já existe são puladas (não gasta crédito duas vezes). Voz com id "PENDENTE" é pulada.

Uso: python scripts/gerar_vozes_historia.py <spec.json> [--so c00-f0.mp3]
"""
import json, os, sys
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "workspace" / "scripts"))
import narrar_videos as nv  # noqa: E402

AJUSTES = {  # estabilidade/similaridade/estilo por voz
    "narrador": (0.5, 0.8, 0.2), "pensamento": (0.5, 0.8, 0.2),
    "notificacao": (0.8, 0.75, 0.0), "mae": (0.6, 0.8, 0.1),
}


def main():
    args = sys.argv[1:]
    so = None
    if "--so" in args:
        i = args.index("--so")
        so = args[i + 1]
        del args[i:i + 2]
    spec = json.load(open(args[0], encoding="utf-8"))
    nv.carregar_env()
    chave = os.environ.get("ELEVENLABS_API_KEY")
    if not chave:
        raise SystemExit("ELEVENLABS_API_KEY não está definida no .env")
    pasta = nv.ROOT / "workspace" / "media" / "historia" / "_vozes" / spec["id"]
    pasta.mkdir(parents=True, exist_ok=True)
    modelo = os.environ.get("ELEVEN_MODEL", "eleven_multilingual_v2")
    gastos = 0
    for ci, sc in enumerate(spec["cenas"]):
        for fi, fala in enumerate(sc["falas"]):
            nome = f"c{ci:02d}-f{fi}.mp3"
            if so and nome != so:
                continue
            destino = pasta / nome
            vid = spec["vozes"].get(fala["voz"], "PENDENTE")
            if destino.exists():
                print(f"{nome}: já existe")
                continue
            if vid == "PENDENTE":
                print(f"{nome}: voz '{fala['voz']}' sem id (PENDENTE), pulada")
                continue
            est, sim, est_estilo = AJUSTES[fala["voz"]]
            r = requests.post(
                f"https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_128",
                headers={"xi-api-key": chave, "Content-Type": "application/json"},
                json={"text": fala["texto"], "model_id": modelo, "language_code": "pt",
                      "voice_settings": {"stability": est, "similarity_boost": sim, "style": est_estilo}},
                timeout=180)
            if r.status_code != 200:
                print(f"{nome}: ElevenLabs recusou ({r.status_code}): {r.text[:260]}")
                continue
            destino.write_bytes(r.content)
            gastos += len(fala["texto"])
            print(f"{nome}: ok ({len(fala['texto'])} caracteres)")
    print("caracteres gerados agora:", gastos)


if __name__ == "__main__":
    main()
