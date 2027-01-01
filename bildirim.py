"""ntfy üzerinden telefona her gün sabah 07:00 bildirimi gönderir.

Meal metnini anlam kaybı olmaması için kesinlikle kesmeden tam olarak gönderir.
UYGULAMA_URL tanımlıysa bildirime dokununca PWA doğrudan açılır.
"""
import json
import os
import urllib.request
from datetime import datetime

from ortak import TR, bugunun_kaydi

k = bugunun_kaydi()
if k["kaynak"] == "Yedek":
    raise SystemExit("veri.json okunamadı, bildirim gönderilmedi.")

mesaj = "\n\n".join(x for x in (k["meal"], k.get("tefsir", "")) if x)
veri = {
    "topic": os.environ["NTFY_KONU"],
    "title": k["kaynak"],
    "message": mesaj,
}

uygulama_url = os.environ.get("UYGULAMA_URL", "").strip()
if uygulama_url:
    veri["click"] = uygulama_url

simdi = datetime.now(TR)
yedi = simdi.replace(hour=7, minute=0, second=0, microsecond=0)
if (yedi - simdi).total_seconds() > 30:
    veri["delay"] = str(int(yedi.timestamp()))  # ntfy 07:00'ye kadar bekletir

govde = json.dumps(veri, ensure_ascii=False).encode("utf-8")
istek = urllib.request.Request(
    "https://ntfy.sh/",
    data=govde,
    headers={"Content-Type": "application/json; charset=utf-8"},
)
urllib.request.urlopen(istek, timeout=20)
print("gönderildi:", k["kaynak"])
