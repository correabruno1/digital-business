"""Publica no YouTube o próximo vídeo da fila (API oficial YouTube Data v3).

Roda no GitHub Actions (.github/workflows/youtube-publish.yml), 1 vídeo por execução.
Fila: publishing/queue-youtube.csv  (status: pendente -> publicado | erro)

Variáveis de ambiente (GitHub Secrets, nunca no repositório):
  YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN
Opcional: YT_PRIVACY = public | unlisted | private (padrão: public)

Só usa a biblioteca padrão + requests.
"""
import csv, datetime, json, os, sys
import requests

QUEUE = "publishing/queue-youtube.csv"
FIELDS = ["video", "titulo", "descricao", "tags", "status", "youtube_id", "privacidade_resultado", "publicado_em", "erro"]


def token():
    r = requests.post("https://oauth2.googleapis.com/token", data={
        "client_id": os.environ["YT_CLIENT_ID"], "client_secret": os.environ["YT_CLIENT_SECRET"],
        "refresh_token": os.environ["YT_REFRESH_TOKEN"], "grant_type": "refresh_token"}, timeout=30)
    r.raise_for_status()
    return r.json()["access_token"]


def upload(tok, row):
    meta = {
        "snippet": {"title": row["titulo"][:100], "description": row["descricao"][:4900],
                    "tags": [t.strip() for t in row["tags"].split("|") if t.strip()], "categoryId": "27",
                    "defaultLanguage": "pt-BR", "defaultAudioLanguage": "pt-BR"},
        "status": {"privacyStatus": os.environ.get("YT_PRIVACY", "public"), "selfDeclaredMadeForKids": False,
                   "containsSyntheticMedia": True},
    }
    size = os.path.getsize(row["video"])
    init = requests.post("https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
                         headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json; charset=UTF-8",
                                  "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)},
                         data=json.dumps(meta), timeout=60)
    init.raise_for_status()
    with open(row["video"], "rb") as f:
        r = requests.put(init.headers["Location"], headers={"Authorization": f"Bearer {tok}", "Content-Type": "video/mp4"},
                         data=f, timeout=600)
    r.raise_for_status()
    return r.json()


def main():
    rows = list(csv.DictReader(open(QUEUE, encoding="utf-8")))
    nxt = next((r for r in rows if r["status"] == "pendente"), None)
    if not nxt:
        print("Fila vazia: nada a publicar.")
        return 0
    try:
        res = upload(token(), nxt)
        nxt.update(status="publicado", youtube_id=res["id"], privacidade_resultado=res["status"]["privacyStatus"],
                   publicado_em=datetime.datetime.utcnow().isoformat(timespec="seconds") + "Z", erro="")
        print(f"Publicado: https://youtube.com/shorts/{res['id']} ({res['status']['privacyStatus']})")
        code = 0
    except Exception as e:  # registra e segue; o workflow comita o erro para o orquestrador ver
        msg = getattr(getattr(e, "response", None), "text", "") or str(e)
        nxt.update(status="erro", erro=msg[:300].replace("\n", " "))
        print("ERRO:", msg[:500])
        code = 1
    with open(QUEUE, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    return code


if __name__ == "__main__":
    sys.exit(main())
