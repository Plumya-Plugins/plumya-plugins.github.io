"""Cevher Baronu wiki anasayfası."""
from lib import esc, cards
from changelog import CHANGELOG

DESC = "Cevher Baronu rehberi: kaya, damarlar, galeriler, deprem, kasalar, kozmetikler ve etkinlikler."

GUIDES = [
    ("cevher-baronu", "Kayaya vur, damar aç", "Dev kayaya vur, damarları sırayla aç; madenciler senin yerine kazsın.", "baron/madenciler.webp"),
    ("baron-prestij", "Deprem ve başarımlar", "Her şeyi bitir, depremle yeniden başla, kalıcı çarpanı büyüt.", "baron/damarlar.webp"),
    ("baron-kasalar", "Kasalar ve kozmetikler", "Günlük, Baron ve Gardırop kasalarını aç; 100'den fazla görünüş topla.", "baron/kasalar.webp"),
]

JOURNEY = [
    ("cevher-baronu", "Kayaya vur"),
    ("cevher-baronu", "Damar aç"),
    ("cevher-baronu", "Oto Kırıcı ve ambar"),
    ("baron-prestij", "Deprem yap"),
    ("baron-basarimlar", "Başarımlar"),
    ("baron-kasalar", "Kasalar"),
    ("baron-etkinlikler", "Etkinlikler"),
]

COMMANDS = [
    ("/maden", "Maden menüsünü aç ya da madene dön."),
    ("/visit <oyuncu>", "Başkasının madenini gez."),
    ("/gardirop", "Kozmetik koleksiyonun."),
    ("/gunluk", "Günlük kasayı aç."),
    ("/begen", "Gezdiğin madeni beğen."),
]


def render(settings, prefix=""):
    guides = "".join(
        f'<article class="wiki-feature"><img src="{prefix}assets/{image}" alt="" width="1600" height="900" loading="lazy">'
        f'<div><h2>{esc(title)}</h2><p>{esc(desc)}</p><a href="{prefix}{slug}/" aria-label="{esc(title)} rehberini aç">Rehberi aç <span aria-hidden="true">→</span></a></div></article>'
        for slug, title, desc, image in GUIDES
    )
    journey = "".join(f'<li><a href="{prefix}{slug}/">{esc(title)} <span aria-hidden="true">→</span></a></li>' for slug, title in JOURNEY)
    commands = "".join(f'<li><code class="cmd" title="Kopyalamak için tıkla">{esc(c)}</code><span>{esc(d)}</span></li>' for c, d in COMMANDS)
    updates = "".join(f'<li><a href="{prefix}{esc(i["href"])}">{esc(i["title"])}</a><small>{esc(i["date"])} · {esc(i["desc"])}</small></li>'
                      for i in [c for c in CHANGELOG if c["href"].startswith(("cevher-baronu", "baron-"))][:5])
    return f'''<div class="wiki-home">
<section class="wiki-hero" aria-labelledby="wiki-title">
  <img class="wiki-hero-scene" src="{prefix}assets/baron/spawn.webp" alt="" width="1600" height="900" fetchpriority="high">
  <div class="wiki-hero-copy">
    <h1 id="wiki-title"><img src="{prefix}assets/plumya-wordmark.png" width="256" height="62" alt="Plumya"> <span>Cevher Baronu Wiki</span></h1>
    <p>Dev kayaya vur, damarlar aç, madencilerin senin için kazsın. Deprem yap, daha güçlü başla.</p>
    <div class="wiki-hero-actions">
      <a class="btn primary" href="{prefix}cevher-baronu/">Nasıl oynanır <span aria-hidden="true">→</span></a>
      <a class="btn secondary" href="{prefix}baron-kozmetikler/">Kozmetikler</a>
    </div>
  </div>
</section>
<section class="wiki-features" aria-label="Cevher Baronu rehberleri">{guides}</section>
<section class="wiki-journey" aria-labelledby="wiki-journey">
  <h2 id="wiki-journey">Oyuncu yolculuğu</h2>
  <ul>{journey}</ul>
</section>
<aside class="wiki-home-aside" aria-label="Hızlı bilgiler">
  <section class="wiki-panel">
    <h2>Sunucu bilgileri</h2>
    <dl><div><dt>Oyun</dt><dd>Maden tycoon</dd></div><div><dt>Sürüm</dt><dd>{esc(settings.SERVER_VERSION)}</dd></div>
    <div><dt>Son güncelleme</dt><dd>{esc(settings.LAST_UPDATE)}</dd></div></dl>
  </section>
  <section class="wiki-panel">
    <h2>Sık kullanılan komutlar</h2>
    <ul class="wiki-commands">{commands}</ul>
    <a href="{prefix}cevher-baronu/#komutlar">Tüm komutlar <span aria-hidden="true">→</span></a>
  </section>
  <section class="wiki-panel">
    <h2>Son değişiklikler</h2>
    <ul class="wiki-updates">{updates}</ul>
  </section>
</aside>
</div>'''
