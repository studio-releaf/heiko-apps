"""versions.json denetimi. Push'tan önce çalıştır:  python kontrol.py

AppHub eksik ya da hatalı bir kaydı sessizce atlar; hata burada yakalanmalı.
"""
import datetime
import json
import os
import sys

hatalar = []
yol = os.path.join(os.path.dirname(os.path.abspath(__file__)), "versions.json")
with open(yol, encoding="utf-8") as f:
    veri = json.load(f)

if veri.get("format") != 1:
    hatalar.append("format 1 olmalı")
try:
    datetime.date.fromisoformat(veri["updated"])
except (KeyError, TypeError, ValueError):
    hatalar.append("updated YYYY-AA-GG olmalı")
if not str(veri.get("downloadFolder", "")).startswith("https://"):
    hatalar.append("downloadFolder https:// ile başlamalı")

goruldu = set()
for app in veri.get("apps", []):
    ad = app.get("name") or app
    for alan in ("package", "name", "versionName", "description"):
        if not isinstance(app.get(alan), str) or not app[alan]:
            hatalar.append(f"{ad}: {alan} eksik")
    kod = app.get("versionCode")
    if type(kod) is not int or kod <= 0:
        hatalar.append(f"{ad}: versionCode pozitif tam sayı olmalı")
    if app.get("source") not in ("drive", "play"):
        hatalar.append(f"{ad}: source drive ya da play olmalı")
    paket = app.get("package")
    if not str(paket).startswith("com.ataseversoftware."):
        hatalar.append(f"{ad}: paket adı com.ataseversoftware. ile başlamalı")
    if paket in goruldu:
        hatalar.append(f"{ad}: paket iki kez var")
    goruldu.add(paket)
if not goruldu:
    hatalar.append("apps boş")

if hatalar:
    sys.exit("HATA:\n  " + "\n  ".join(hatalar))
print(f"Tamam: {len(goruldu)} uygulama, updated {veri['updated']}")
