#!/usr/bin/env python3
"""Yayından sonra içeriği bugün değişen sayfaları IndexNow ile bildirir (Yandex, Bing vb.).
Google IndexNow'u desteklemez; Google için Search Console kullanılır.
Anahtar dosyası static/<anahtar>.txt olarak sitede yayınlanır.
Kullanım: python ops/scripts/indexnow.py [--all]   (--all: site haritasındaki tüm URL'ler)"""
import glob, json, os, re, sys, datetime, urllib.request

HOST = "evrakcevir.com"
keys = [os.path.basename(p)[:-4] for p in glob.glob("static/*.txt") if re.fullmatch(r"[0-9a-f]{32}", os.path.basename(p)[:-4])]
if not keys:
    sys.exit("IndexNow anahtar dosyası yok (static/<32 hex>.txt)")
key = keys[0]
sm = open("site/sitemap.xml", encoding="utf-8").read()
pairs = re.findall(r"<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>", sm)
today = datetime.date.today().isoformat()
urls = [u for u, d in pairs if "--all" in sys.argv or d == today]
if not urls:
    print("IndexNow: bugün değişen sayfa yok, bildirim gönderilmedi.")
    sys.exit(0)
body = json.dumps({"host": HOST, "key": key, "keyLocation": f"https://{HOST}/{key}.txt", "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                             headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        print(f"IndexNow: HTTP {r.status}, {len(urls)} URL bildirildi"); print(*urls, sep="\n")
except urllib.error.HTTPError as e:
    print("IndexNow hata:", e.code, e.read()[:300])
    sys.exit(1)
