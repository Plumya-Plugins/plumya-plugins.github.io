"""Plumya Skyblock Wiki homepage."""
from lib import esc
from changelog import CHANGELOG

DESC = "Plumya Skyblock rehberi: ada sistemi, gelişim, ekonomi, zindanlar, etkinlikler ve komutlar."

GUIDES = [
    ("ada", "Adanı geliştir", "Kendi adanı kur, üyelerini yönet ve yeni yükseltmelerin kilidini aç.", "wiki-island.webp"),
    ("para-birimleri", "Ekonomiyi keşfet", "Bahçende ekin yetiştir, kaynaklarını değerlendir ve Plumya’nın para birimlerini öğren.", "wiki-farm.webp"),
    ("zindanlar", "Zindanlara in", "Ekipmanını hazırla, zindan katlarını geç ve boss savaşlarına katıl.", "wiki-dungeon.webp"),
]

JOURNEY = [
    ("baslangic", "Adanı kur"),
    ("cevher-ureteci", "Kaynak topla"),
    ("ada-yukseltmeleri", "Adanı yükselt"),
    ("magazalar", "Ticaret yap"),
    ("zindanlar", "Zindanlara gir"),
    ("gunluk-gorevler", "Günlük görevler"),
    ("meteor", "Etkinlikler"),
]

COMMANDS = [
    ("/is create", "Ada oluştur."),
    ("/menu", "Ana menüyü aç."),
    ("/kits", "Kitlerini gör."),
    ("/forge", "Demirciye git."),
]


def render(settings, prefix=""):
    store = (f'<div><dt>Mağaza</dt><dd><a href="{esc(settings.STORE_URL)}">{esc(settings.STORE_LABEL)}</a></dd></div>'
             if settings.STORE_URL else "")
    guides = "".join(
        f'<article class="wiki-feature"><img src="{prefix}assets/{image}" alt="" width="1600" height="900" loading="lazy">'
        f'<div><h2>{title}</h2><p>{desc}</p><a href="{prefix}{slug}/" aria-label="{title} rehberini aç">Rehberi aç <span aria-hidden="true">→</span></a></div></article>'
        for slug, title, desc, image in GUIDES
    )
    journey = "".join(f'<li><a href="{prefix}{slug}/">{title} <span aria-hidden="true">→</span></a></li>' for slug, title in JOURNEY)
    commands = "".join(
        f'<li><code class="cmd" title="Kopyalamak için tıkla">{command}</code><span>{desc}</span></li>'
        for command, desc in COMMANDS
    )
    updates = "".join(
        f'<li><a href="{prefix}{esc(item["href"])}">{esc(item["title"])}</a>'
        f'<small>{esc(item["date"])} · {esc(item["desc"])}</small></li>'
        for item in [c for c in CHANGELOG if not c['href'].startswith(('cevher-baronu', 'baron-'))][:5]
    )
    return f'''<div class="wiki-home">
<section class="wiki-hero" aria-labelledby="wiki-title">
  <img class="wiki-hero-scene" src="{prefix}assets/wiki-spawn.webp" alt="" width="1600" height="900" fetchpriority="high">
  <div class="wiki-hero-copy">
    <h1 id="wiki-title"><img src="{prefix}assets/plumya-wordmark.png" width="256" height="62" alt="Plumya"> <span>Skyblock Wiki</span></h1>
    <p>Ada sistemi, ekonomi, zindanlar ve oyun içi komutlar için Plumya rehberi.</p>
    <div class="wiki-hero-actions">
      <a class="btn primary" href="{prefix}baslangic/">Başlangıç rehberi <span aria-hidden="true">→</span></a>
      <a class="btn secondary" href="{prefix}komutlar/">Komutları gör</a>
    </div>
  </div>
</section>
<section class="wiki-features" aria-label="Skyblock rehberleri">{guides}</section>
<section class="wiki-journey" aria-labelledby="wiki-journey">
  <h2 id="wiki-journey">Oyuncu yolculuğu</h2>
  <ul>{journey}</ul>
</section>
<aside class="wiki-home-aside" aria-label="Hızlı bilgiler">
  <section class="wiki-panel">
    <h2>Sunucu bilgileri</h2>
    <dl><div><dt>Sürüm</dt><dd>{esc(settings.SERVER_VERSION)}</dd></div>
    <div><dt>Son güncelleme</dt><dd>{esc(settings.LAST_UPDATE)}</dd></div>{store}</dl>
  </section>
  <section class="wiki-panel">
    <h2>Sık kullanılan komutlar</h2>
    <ul class="wiki-commands">{commands}</ul>
    <a href="{prefix}komutlar/">Tüm komutlar <span aria-hidden="true">→</span></a>
  </section>
  <section class="wiki-panel">
    <h2>Son değişiklikler</h2>
    <ul class="wiki-updates">{updates}</ul>
  </section>
</aside>
</div>'''
