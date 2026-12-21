"""BoxPvP wiki anasayfası."""
from lib import esc, cards
from changelog import CHANGELOG

DESC = "BoxPvP rehberi: madenler, 20 seviyeli ekipman, savaş kuralları, rütbeler, bölge savaşları ve kasalar."

# TODO açılışta oyun içi BoxPvP görüntüleriyle değiştir (assets/boxpvp/)
GUIDES = [
    ("boxpvp-madenler", "Madenler ve hazine", "20 madenin jeton kurları, hazine bloğu ve akşam 2 kat para.", "wiki-spawn.webp"),
    ("boxpvp-savas", "Savaş kuralları", "Ölüm, Kelle Avı, hafta sonu zincirleme av ve düello.", "wiki-spawn.webp"),
    ("boxpvp-kasalar", "Kasalar", "Günlük Kasa, beş anahtarlı kasa ve bütün şanslar.", "wiki-spawn.webp"),
]

JOURNEY = [("boxpvp", "Bal Madeni'ni kaz"), ("boxpvp-ekipman", "Ekipmanını yükselt"), ("boxpvp-madenler", "Değerli madenlere git"), ("boxpvp-rutbeler", "Rütbe atla"), ("boxpvp-lonca", "Bölge savaşı"), ("boxpvp-market", "Market ve depolar"), ("boxpvp-gorevler", "Günlük görevler")]

COMMANDS = [("/bolge", "Madenlere ışınlan."), ("/demirci", "Ekipmanını yükselt."), ("/gunluk", "Günlük kasanı aç."), ("/kasa", "Kasalar ve anahtarlar."), ("/kelle", "Hedefi ve ödülü gör."), ("/stats", "İstatistiklerine bak."), ("/rutbe", "Savaş rütben.")]


def render(settings, prefix=""):
    guides = "".join(
        f'<article class="wiki-feature"><img src="{prefix}assets/{image}" alt="" width="1600" height="900" loading="lazy">'
        f'<div><h2>{esc(title)}</h2><p>{esc(desc)}</p><a href="{prefix}{slug}/" aria-label="{esc(title)} rehberini aç">Rehberi aç <span aria-hidden="true">→</span></a></div></article>'
        for slug, title, desc, image in GUIDES
    )
    journey = "".join(f'<li><a href="{prefix}{slug}/">{esc(title)} <span aria-hidden="true">→</span></a></li>' for slug, title in JOURNEY)
    commands = "".join(f'<li><code class="cmd" title="Kopyalamak için tıkla">{esc(c)}</code><span>{esc(d)}</span></li>' for c, d in COMMANDS)
    updates = "".join(f'<li><a href="{prefix}{esc(i["href"])}">{esc(i["title"])}</a><small>{esc(i["date"])} · {esc(i["desc"])}</small></li>'
                      for i in [c for c in CHANGELOG if c["href"].startswith("boxpvp")][:5])
    return f'''<div class="wiki-home">
<section class="wiki-hero" aria-labelledby="wiki-title">
  <img class="wiki-hero-scene" src="{prefix}assets/wiki-spawn.webp" alt="" width="1600" height="900" fetchpriority="high">
  <div class="wiki-hero-copy">
    <h1 id="wiki-title"><img src="{prefix}assets/plumya-wordmark.png" width="256" height="62" alt="Plumya"> <span>BoxPvP Wiki</span></h1>
    <p>Blok kaz, jetona çevir, ekipmanını yükselt. Güvenli bölgenin dışında herkes rakibin.</p>
    <div class="wiki-hero-actions">
      <a class="btn primary" href="{prefix}boxpvp/">Nasıl oynanır <span aria-hidden="true">→</span></a>
      <a class="btn secondary" href="{prefix}boxpvp-savas/">Savaş kuralları</a>
    </div>
  </div>
</section>
<section class="wiki-features" aria-label="BoxPvP rehberleri">{guides}</section>
<section class="wiki-journey" aria-labelledby="wiki-journey">
  <h2 id="wiki-journey">Oyuncu yolculuğu</h2>
  <ul>{journey}</ul>
</section>
<aside class="wiki-home-aside" aria-label="Hızlı bilgiler">
  <section class="wiki-panel">
    <h2>Sunucu bilgileri</h2>
    <dl><div><dt>Oyun</dt><dd>Kazı ve PvP</dd></div><div><dt>Sürüm</dt><dd>{esc(settings.SERVER_VERSION)}</dd></div>
    <div><dt>Son güncelleme</dt><dd>{esc(settings.LAST_UPDATE)}</dd></div></dl>
  </section>
  <section class="wiki-panel">
    <h2>Sık kullanılan komutlar</h2>
    <ul class="wiki-commands">{commands}</ul>
    <a href="{prefix}boxpvp/#komutlar">Tüm komutlar <span aria-hidden="true">→</span></a>
  </section>
  <section class="wiki-panel">
    <h2>Son değişiklikler</h2>
    <ul class="wiki-updates">{updates}</ul>
  </section>
</aside>
</div>'''
