"""Prison wiki anasayfası."""
from lib import esc, cards
from changelog import CHANGELOG

DESC = "Prison rehberi: madenler, rütbeler, kazma büyüleri, küreler, kasalar ve petler."

GUIDES = [
    ("prison-madenler", "Madenler ve rütbeler", "Fiyatlar, Tahliye, VIP madenleri ve özel maden.", "prison/maden.webp"),
    ("prison-surprizler", "Kazarken çıkanlar", "Küreler, mor damar, ışın ve büyü küpü.", "prison/kup.webp"),
    ("prison-kasalar", "Kasalar ve petler", "Üç kasa, altı pet ve kozmetikler.", "prison/kasalar.webp"),
]

JOURNEY = [("prison", "Madene in"), ("prison-madenler", "Rütbe atla"), ("prison-kazma", "Büyü al"), ("prison-surprizler", "Küreleri topla"), ("prison-kasalar", "Kasa aç"), ("prison-madenler", "Tahliye ol")]

COMMANDS = [("/maden", "En yüksek madenine git."), ("/prison", "Ana menü."), ("/kasa", "Kasalar ve anahtarlar."), ("/pet", "Petlerin."), ("/ozelmaden", "Kendi madenin."), ("/kozmetik", "Kozmetiklerin."), ("/spawn", "Spawn'a dön.")]


def render(settings, prefix=""):
    guides = "".join(
        f'<article class="wiki-feature"><img src="{prefix}assets/{image}" alt="" width="1920" height="1032" loading="lazy">'
        f'<div><h2>{esc(title)}</h2><p>{esc(desc)}</p><a href="{prefix}{slug}/" aria-label="{esc(title)} rehberini aç">Rehberi aç <span aria-hidden="true">→</span></a></div></article>'
        for slug, title, desc, image in GUIDES
    )
    journey = "".join(f'<li><a href="{prefix}{slug}/">{esc(title)} <span aria-hidden="true">→</span></a></li>' for slug, title in JOURNEY)
    commands = "".join(f'<li><code class="cmd" title="Kopyalamak için tıkla">{esc(c)}</code><span>{esc(d)}</span></li>' for c, d in COMMANDS)
    updates = "".join(f'<li><a href="{prefix}{esc(i["href"])}">{esc(i["title"])}</a><small>{esc(i["date"])} · {esc(i["desc"])}</small></li>'
                      for i in [c for c in CHANGELOG if c["href"].startswith("prison")][:5])
    return f'''<div class="wiki-home">
<section class="wiki-hero" aria-labelledby="wiki-title">
  <img class="wiki-hero-scene" src="{prefix}assets/prison/spawn-ust.webp" alt="Prison spawn adası" width="1920" height="1032" fetchpriority="high">
  <div class="wiki-hero-copy">
    <h1 id="wiki-title"><img src="{prefix}assets/plumya-wordmark.png" width="256" height="62" alt="Plumya"> <span>Prison Wiki</span></h1>
    <p>Kaz, kazan, rütbe atla. Sunucu şu an test aşamasında.</p>
    <div class="wiki-hero-actions">
      <a class="btn primary" href="{prefix}prison/">Nasıl oynanır <span aria-hidden="true">→</span></a>
      <a class="btn secondary" href="{prefix}prison-madenler/">Madenler</a>
    </div>
  </div>
</section>
<section class="wiki-features" aria-label="Prison rehberleri">{guides}</section>
<section class="wiki-journey" aria-labelledby="wiki-journey">
  <h2 id="wiki-journey">Oyuncu yolculuğu</h2>
  <ul>{journey}</ul>
</section>
<aside class="wiki-home-aside" aria-label="Hızlı bilgiler">
  <section class="wiki-panel">
    <h2>Sunucu bilgileri</h2>
    <dl><div><dt>Oyun</dt><dd>Kazı ve ilerleme</dd></div><div><dt>Sürüm</dt><dd>{esc(settings.SERVER_VERSION)}</dd></div>
    <div><dt>Son güncelleme</dt><dd>{esc(settings.LAST_UPDATE)}</dd></div></dl>
  </section>
  <section class="wiki-panel">
    <h2>Sık kullanılan komutlar</h2>
    <ul class="wiki-commands">{commands}</ul>
    <a href="{prefix}prison/#komutlar">Tüm komutlar <span aria-hidden="true">→</span></a>
  </section>
  <section class="wiki-panel">
    <h2>Son değişiklikler</h2>
    <ul class="wiki-updates">{updates}</ul>
  </section>
</aside>
</div>'''
