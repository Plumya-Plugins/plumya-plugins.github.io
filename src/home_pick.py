"""Plumya Wiki: sunucu seçme sayfası (kök anasayfa)."""
from lib import esc

DESC = "Plumya Wiki: Skyblock, BoxPvP, Prison ya da Cevher Baronu rehberini seç."

SERVERS = [
    {"id": "skyblock", "title": "Skyblock", "path": "skyblock/", "img": "assets/wiki-island.webp",
     "desc": "Kendi adanı kur, çiftçilik ve madencilikle büyüt, zindanlara in, ekonomide ticaret yap.",
     "topics": ["Ada ve yükseltmeler", "Meslekler ve günlük görevler", "Zindanlar, demirci, büyüler", "Piyasa, mağaza, mezat", "Etkinlikler ve loncalar"]},
    {"id": "boxpvp", "title": "BoxPvP", "path": "box/", "img": "assets/boxpvp/arena.webp",
     "desc": "Blok kaz, jetona çevir, ekipmanını 20 seviye yükselt ve güvenli bölgenin dışında savaş.",
     "topics": ["Madenler ve ekipman", "Savaş kuralları ve kelle avı", "Rütbeler ve haftalık sezon", "Bölge savaşları ve Atlantida", "Kasalar ve görevler"]},
    {"id": "prison", "title": "Prison", "path": "prison-sunucu/", "img": "assets/prison/spawn-ust.webp",
     "desc": "Madende kaz, rütbe atla, büyü al ve Tahliye ol. Test aşamasında.",
     "topics": ["Madenler ve rütbeler", "Kazma büyüleri", "Küreler, mor damar ve ışın", "Kasalar ve petler", "Özel maden"]},
    {"id": "baron", "title": "Cevher Baronu", "path": "baron/", "img": "assets/baron/spawn.webp",
     "desc": "Dev kayaya vur, damarlar aç, madencilerin senin için kazsın. Deprem yap, güçlenerek yeniden başla.",
     "topics": ["Kaya, damar ve yükseltmeler", "Galeriler ve Oto Kırıcı", "Deprem (prestij)", "Kasalar ve kozmetikler", "Emote ve animasyonlar"]},
]


def render(settings):
    cards = ""
    for sv in SERVERS:
        topics = "".join(f"<li>{esc(t)}</li>" for t in sv["topics"])
        cards += (f'<article class="wiki-feature"><img src="{sv["img"]}" alt="" width="1600" height="900" loading="lazy">'
                  f'<div><h2>{esc(sv["title"])}</h2><p>{esc(sv["desc"])}</p><ul class="wiki-topics">{topics}</ul>'
                  f'<a href="{sv["path"]}" aria-label="{esc(sv["title"])} rehberini aç">Rehberi aç <span aria-hidden="true">→</span></a></div></article>')
    return f'''<div class="wiki-home">
<section class="wiki-hero" aria-labelledby="wiki-title">
  <img class="wiki-hero-scene" src="assets/wiki-spawn.webp" alt="" width="1600" height="900" fetchpriority="high">
  <div class="wiki-hero-copy">
    <h1 id="wiki-title"><img src="assets/plumya-wordmark.png" width="256" height="62" alt="Plumya"> <span>Wiki</span></h1>
    <p>Hangi sunucunun rehberine bakmak istiyorsun? Seçimini hatırlarız; menüden istediğin zaman değiştirebilirsin.</p>
    <div class="wiki-hero-actions">
      <a class="btn primary" href="skyblock/">Skyblock <span aria-hidden="true">→</span></a>
      <a class="btn secondary" href="box/">BoxPvP</a>
      <a class="btn secondary" href="prison-sunucu/">Prison</a>
      <a class="btn secondary" href="baron/">Cevher Baronu</a>
    </div>
  </div>
</section>
<section class="wiki-features" aria-label="Sunucu rehberleri">{cards}</section>
</div>'''
