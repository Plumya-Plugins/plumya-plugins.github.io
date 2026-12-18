"""Cevher Baronu wiki anasayfası."""
from lib import esc, cards
from changelog import CHANGELOG

DESC = "Cevher Baronu rehberi: kaya, damarlar, galeriler, deprem, kasalar, kozmetikler ve etkinlikler."

STEPS = [
    ("1 · Kayaya vur", "Dev kayaya sol tıkla. Her vuruş para verir. Basılı tutarsan kazma kendi sallanır.", "../cevher-baronu/#nasil-oynanir"),
    ("2 · Damar aç ve yükselt", "20 damar sırayla açılır. Her damar pasif para üretir, 100 seviyeye kadar yükselir.", "../cevher-baronu/#yukseltmeler"),
    ("3 · Otomatikleştir", "Oto Kırıcı senin yerine vurur, ambar kazancı biriktirir, konveyör anında satar.", "../cevher-baronu/#yukseltmeler"),
    ("4 · Deprem yap", "Her şeyi bitirince sıfırlanırsın ama kalıcı çarpan ve kozmetikler kalır. Prestij böyle büyür.", "../baron-prestij/"),
]

GUIDES = [
    ("Rehber ve yükseltmeler", "Oyunun tamamı: spawn, menü, yükseltmeler, galeriler, komutlar.", "cevher-baronu", "Başla"),
    ("Prestij (Deprem)", "Depremin şartları, ne sıfırlanır, ne kalır, çarpan nasıl büyür.", "baron-prestij", "Gelişim"),
    ("Başarımlar", "79 başarım, ödülleri ve L ekranındaki yeri.", "baron-basarimlar", "Gelişim"),
    ("Kasalar", "Günlük, Baron ve Gardırop kasası; ödül listeleri ve şanslar.", "baron-kasalar", "Ödül"),
    ("Kozmetikler", "Kıyafet, pet, binek, efekt, ses, emote; 100'den fazla görünüş.", "baron-kozmetikler", "Ödül"),
    ("Etkinlikler", "Altın Saat, Kaçak Köstebekler, Meteor ve Sohbet etkinliği.", "baron-etkinlikler", "Etkinlik"),
]

COMMANDS = [
    ("/maden", "Maden menüsünü aç ya da madene dön."),
    ("/visit <oyuncu>", "Başkasının madenini gez."),
    ("/gardirop", "Kozmetik koleksiyonun."),
    ("/gunluk", "Günlük kasayı aç."),
    ("/begen", "Gezdiğin madeni beğen."),
]


def render(settings, prefix=""):
    g = cards([(t, d, f"{prefix}{slug}/", tag) for t, d, slug, tag in GUIDES], cols=3)
    s = "".join(f'<li><a href="{esc(h.replace("../", prefix))}"><b>{esc(t)}</b><span>{esc(d)}</span></a></li>' for t, d, h in STEPS)
    commands = "".join(f'<li><code class="cmd" title="Kopyalamak için tıkla">{esc(c)}</code><span>{esc(d)}</span></li>' for c, d in COMMANDS)
    updates = "".join(f'<li><a href="{prefix}{esc(i["href"])}">{esc(i["title"])}</a><small>{esc(i["date"])} · {esc(i["desc"])}</small></li>'
                      for i in [c for c in CHANGELOG if c["href"].startswith(("cevher-baronu", "baron-"))][:5])
    return f'''<div class="wiki-home">
<section class="wiki-hero baron" aria-labelledby="wiki-title">
  <div class="wiki-hero-copy">
    <h1 id="wiki-title"><img src="{prefix}assets/plumya-wordmark.png" width="256" height="62" alt="Plumya"> <span>Cevher Baronu Wiki</span></h1>
    <p>Dev kayaya vur, damarlar aç, madencilerin senin için kazsın. Deprem yap, daha güçlü başla.</p>
    <div class="wiki-hero-actions">
      <a class="btn primary" href="{prefix}cevher-baronu/">Nasıl oynanır <span aria-hidden="true">→</span></a>
      <a class="btn secondary" href="{prefix}baron-kozmetikler/">Kozmetikler</a>
    </div>
  </div>
</section>
<section class="baron-steps" aria-labelledby="bs"><h2 id="bs">Dört adımda oyun</h2><ol>{s}</ol></section>
<section class="baron-guides" aria-labelledby="bg"><h2 id="bg">Rehberler</h2>{g}</section>
<aside class="wiki-home-aside" aria-label="Hızlı bilgiler">
  <section class="wiki-panel">
    <h2>Sunucu bilgileri</h2>
    <dl><div><dt>Oyun</dt><dd>Maden tycoon</dd></div><div><dt>Sürüm</dt><dd>{esc(settings.SERVER_VERSION)}</dd></div>
    <div><dt>Son güncelleme</dt><dd>{esc(settings.LAST_UPDATE)}</dd></div></dl>
  </section>
  <section class="wiki-panel">
    <h2>Sık kullanılan komutlar</h2>
    <ul class="wiki-commands">{commands}</ul>
  </section>
  <section class="wiki-panel">
    <h2>Son değişiklikler</h2>
    <ul class="wiki-updates">{updates}</ul>
  </section>
</aside>
</div>'''
