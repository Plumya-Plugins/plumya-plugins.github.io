"""Plumya Wiki: sunucu seçme sayfası (kök anasayfa)."""
from lib import esc

DESC = "Plumya Wiki: Skyblock ya da Cevher Baronu rehberini seç."

SERVERS = [
    {"id": "skyblock", "title": "Skyblock", "path": "skyblock/", "img": "assets/wiki-island.webp",
     "desc": "Kendi adanı kur, çiftçilik ve madencilikle büyüt, zindanlara in, ekonomide ticaret yap.",
     "topics": ["Ada ve yükseltmeler", "Meslekler ve günlük görevler", "Zindanlar, demirci, büyüler", "Piyasa, mağaza, mezat", "Etkinlikler ve loncalar"]},
    {"id": "baron", "title": "Cevher Baronu", "path": "baron/", "img": "assets/wiki-baron.webp",
     "desc": "Dev kayaya vur, damarlar aç, madencilerin senin için kazsın. Deprem yap, güçlenerek yeniden başla.",
     "topics": ["Kaya, damar ve yükseltmeler", "Galeriler ve Oto Kırıcı", "Deprem (prestij)", "Kasalar ve kozmetikler", "Emote ve animasyonlar"]},
]


def render(settings):
    cards = ""
    for s in SERVERS:
        bg = f'<img src="{s["img"]}" alt="" width="1600" height="900" loading="lazy">' if s["img"] else '<span class="srv-art" aria-hidden="true"></span>'
        topics = "".join(f"<li>{esc(t)}</li>" for t in s["topics"])
        cards += (f'<a class="srv-card {s["id"]}" href="{s["path"]}">{bg}<div class="srv-body"><h2>{esc(s["title"])}</h2>'
                  f'<p>{esc(s["desc"])}</p><ul>{topics}</ul><span class="srv-go">Rehberi aç <span aria-hidden="true">→</span></span></div></a>')
    return f'''<div class="srv-pick">
<header class="srv-head"><img src="assets/plumya-wordmark.png" width="256" height="62" alt="Plumya"><h1>Wiki</h1>
<p>Hangi sunucunun rehberine bakmak istiyorsun? Seçimini hatırlarız; menüden istediğin zaman değiştirebilirsin.</p></header>
<div class="srv-grid">{cards}</div>
</div>'''
