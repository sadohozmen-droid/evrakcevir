"""Sitelerin ayakta olup olmadığını, SSL ve hizmet bitiş tarihlerini kontrol eder.

GitHub Actions (site-izleme.yml) her sabah çalıştırır. Sorun varsa sorunlar.md
dosyasını yazar ve 1 ile çıkar; iş akışı bu dosyayla GitHub issue açar.
Bitiş tarihleri panellerden (Natro, Beranet) elle okunur: yenilemeden sonra
bitisler.txt güncellenmeli.
"""
import datetime as dt
import os
import socket
import ssl
import sys
import time
import urllib.request

UYARI_GUN = 30
SSL_UYARI_GUN = 14
BURADA = os.path.dirname(os.path.abspath(__file__))

SITELER = [
    "https://www.aymati.com.tr/",
    "https://evrakcevir.com/",
    "https://www.evrakcevir.com/",
    "https://www.teknikisg.com/",
    "https://teknikisg.com.tr/",
]


def site_kontrol(url, deneme=3):
    """Geçici DNS/ağ hatalarında 30 sn arayla yeniden dener."""
    for i in range(deneme):
        hata = _site_kontrol(url)
        if not hata:
            return None
        if i < deneme - 1:
            time.sleep(30)
    return hata


def _site_kontrol(url):
    req = urllib.request.Request(url, headers={"User-Agent": "site-izleme/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            if r.status >= 400:
                return f"HTTP {r.status}"
    except Exception as e:  # noqa: BLE001
        return str(e)[:200]
    return None


def ssl_kalan_gun(host):
    ctx = ssl.create_default_context()
    with socket.create_connection((host, 443), timeout=20) as s:
        with ctx.wrap_socket(s, server_hostname=host) as ss:
            bitis = ss.getpeercert()["notAfter"]
    t = dt.datetime.strptime(bitis, "%b %d %H:%M:%S %Y %Z")
    return (t - dt.datetime.now(dt.timezone.utc).replace(tzinfo=None)).days


def bitisler():
    for satir in open(os.path.join(BURADA, "bitisler.txt"), encoding="utf-8"):
        satir = satir.strip()
        if not satir or satir.startswith("#"):
            continue
        tarih, ad = [p.strip() for p in satir.split("|", 1)]
        yield dt.date.fromisoformat(tarih), ad


def main():
    bugun = dt.date.today()
    sorunlar, rapor = [], []
    for url in SITELER:
        hata = site_kontrol(url)
        host = url.split("/")[2]
        if hata:
            sorunlar.append(f"- **{host} açılmıyor:** {hata}")
            rapor.append(f"{host}: HATA {hata}")
            continue
        try:
            gun = ssl_kalan_gun(host)
            rapor.append(f"{host}: açık, SSL {gun} gün")
            if gun < SSL_UYARI_GUN:
                sorunlar.append(f"- **{host} SSL sertifikası {gun} gün içinde bitiyor.**")
        except Exception as e:  # noqa: BLE001
            sorunlar.append(f"- **{host} SSL okunamadı:** {str(e)[:200]}")
    for tarih, ad in bitisler():
        kalan = (tarih - bugun).days
        rapor.append(f"{ad}: {tarih.isoformat()} ({kalan} gün)")
        if kalan <= UYARI_GUN:
            sorunlar.append(f"- **{ad}** {tarih.strftime('%d.%m.%Y')} tarihinde bitiyor ({kalan} gün kaldı).")
    print("\n".join(rapor))
    if sorunlar:
        with open("sorunlar.md", "w", encoding="utf-8") as f:
            f.write(f"Site izleme {bugun.strftime('%d.%m.%Y')}:\n\n" + "\n".join(sorunlar) + "\n")
        print("\nSORUNLAR:\n" + "\n".join(sorunlar))
        sys.exit(1)


if __name__ == "__main__":
    main()
