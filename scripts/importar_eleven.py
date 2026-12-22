"""Coloca no cache de voz (workspace/media/narrado/_cache_eleven/) um MP3 gerado na interface do ElevenLabs.

Uso: python scripts/importar_eleven.py <spec.json> <indice_da_cena> <arquivo.mp3>
O render_historia.py --voz eleven então usa o MP3 do cache em vez de chamar a API.
"""
import hashlib, json, os, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "workspace" / "scripts"))
import narrar_videos as nv  # noqa: E402

spec = json.load(open(sys.argv[1], encoding="utf-8"))
texto = spec["cenas"][int(sys.argv[2])]["fala"]
voz = os.environ.get("ELEVEN_VOICE_ID", nv.VOICE_ID_PADRAO)
modelo = os.environ.get("ELEVEN_MODEL", "eleven_multilingual_v2")
h = hashlib.sha1(f"{voz}|{modelo}|{texto}".encode()).hexdigest()[:16]
nv.CACHE.mkdir(parents=True, exist_ok=True)
shutil.copyfile(sys.argv[3], nv.CACHE / f"{h}.mp3")
print("ok:", nv.CACHE / f"{h}.mp3", "<-", texto[:40])
