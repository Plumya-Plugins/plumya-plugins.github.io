#!/usr/bin/env python3
"""Wikideki yeni 'Son Değişiklikler' kayıtlarını Discord'a webhook ile gönderir.

Kayıtlara isteğe bağlı "ekle": [...] (yeşil + satırlar) ve "cikar": [...] (kırmızı - satırlar) yazılabilir.

Kullanım:
  python3 duyur.py            # henüz duyurulmamış kayıtları gönderir
  python3 duyur.py --dry      # göndermeden ne gideceğini gösterir
  python3 duyur.py --ilk      # sadece en üstteki kaydı gönderir (ilk kurulumda)
  python3 duyur.py --onceki <commit>   # GitHub Actions: o commit'ten beri eklenenleri gönderir

Webhook adresi DEPOYA KONMAZ (depo herkese açık). Şuradan okunur:
  1) WIKI_WEBHOOK ortam değişkeni
  2) ~/.plumya-wiki-webhook dosyası (tek satır, chmod 600)
Hangi kayıtların duyurulduğu ~/.plumya-wiki-duyuru.json dosyasında tutulur.
"""
import json, os, sys, urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))
from changelog import CHANGELOG  # noqa: E402

SITE = "https://plumya-plugins.github.io/"
URL_FILE = Path.home() / ".plumya-wiki-webhook"
STATE = Path.home() / ".plumya-wiki-duyuru.json"
RENK = 0xFF6B8F


def anahtar(k):
    return f'{k["date"]}|{k["title"]}'


def webhook():
    u = os.environ.get("WIKI_WEBHOOK") or (URL_FILE.read_text().strip() if URL_FILE.exists() else "")
    return u


def gonder(url, kayitlar):
    emb = []
    for k in kayitlar[:10]:
        satirlar = [f"+ {x}" for x in k.get("ekle", [])] + [f"- {x}" for x in k.get("cikar", [])]
        aciklama = k["desc"]
        if satirlar:
            aciklama += "\n```diff\n" + "\n".join(satirlar) + "\n```"
        emb.append({
            "title": k["title"],
            "description": aciklama,
            "url": SITE + k.get("href", ""),
            "color": RENK,
            "footer": {"text": k["date"]},
        })
    govde = {"username": "Plumya Wiki", "content": "**Yeni güncelleme**", "embeds": emb}
    req = urllib.request.Request(url, json.dumps(govde).encode(), {"Content-Type": "application/json", "User-Agent": "plumya-wiki"})
    urllib.request.urlopen(req, timeout=15).read()


def onceki_kayitlar(ref):
    """Verilen commit'teki changelog anahtarları (yoksa None)."""
    import subprocess, types
    try:
        kod = subprocess.check_output(["git", "show", f"{ref}:src/changelog.py"], text=True, stderr=subprocess.DEVNULL)
    except Exception:
        return None
    m = types.ModuleType("eski")
    exec(kod, m.__dict__)
    return {anahtar(k) for k in m.CHANGELOG}


def main():
    dry = "--dry" in sys.argv
    if "--onceki" in sys.argv:
        ref = sys.argv[sys.argv.index("--onceki") + 1]
        eski = onceki_kayitlar(ref)
        if eski is None:
            print("Önceki sürüm okunamadı (ilk push?), duyuru yok.")
            return
        yeni = [k for k in CHANGELOG if anahtar(k) not in eski]
        if not yeni:
            print("Yeni kayıt yok.")
            return
        for k in reversed(yeni):
            print("-", k["date"], k["title"])
        if dry:
            return
        url = webhook()
        if not url:
            print("WIKI_WEBHOOK tanımlı değil, duyuru atlandı.")
            return
        gonder(url, yeni)
        print(f"{len(yeni)} kayıt gönderildi.")
        return
    gorulen = set(json.loads(STATE.read_text())) if STATE.exists() else None
    if "--ilk" in sys.argv or gorulen is None:
        yeni = CHANGELOG[:1] if "--ilk" in sys.argv else []
        if gorulen is None and "--ilk" not in sys.argv:
            # ilk çalıştırma: eski kayıtları 'duyuruldu' say, hiçbir şey gönderme
            if not dry:
                STATE.write_text(json.dumps([anahtar(k) for k in CHANGELOG]))
            print("İlk çalıştırma: mevcut kayıtlar işaretlendi, bir şey gönderilmedi.")
            return
    else:
        yeni = [k for k in CHANGELOG if anahtar(k) not in gorulen]
    if not yeni:
        print("Duyurulacak yeni kayıt yok.")
        return
    for k in reversed(yeni):
        print("-", k["date"], k["title"])
    if dry:
        return
    url = webhook()
    if not url:
        sys.exit("Webhook adresi yok (WIKI_WEBHOOK veya ~/.plumya-wiki-webhook).")
    gonder(url, yeni)
    tum = set(gorulen or []) | {anahtar(k) for k in yeni}
    STATE.write_text(json.dumps(sorted(tum)))
    print(f"{len(yeni)} kayıt gönderildi.")


main()
