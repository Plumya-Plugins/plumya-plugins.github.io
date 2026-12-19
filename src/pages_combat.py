from lib import *

PAGES = []


def page(slug, title, desc):
    def deco(fn):
        PAGES.append({"slug": slug, "title": title, "desc": desc, "body": fn()})
        return fn
    return deco


@page("zindanlar", "Zindanlar",
      "Sonu olmayan üç zindan kulesi: anahtarla giriş, her 10 seviyede dev patron, kişiye özel sandıklar ve sıralama.")
def _():
    b = lead("Zindan, partinle ya da tek başına çıktığın **sonu olmayan bir kuledir**. Her seviye bir kattır; katı temizleyince merdivenle yukarı çıkarsın. **Her 10 seviyede bir dev patron** seni bekler. Ne kadar yükselirsen sıralamada o kadar üstte olursun.")
    b += stats([("∞", "Seviye"), ("10", "Patron aralığı"), ("1–4", "Parti boyutu"), ("3", "Can")])
    b += sec("Giriş", steps([
        ("Anahtarı al", "Girmek için envanterinde **1 Zindan Anahtarı** olmalı. Anahtar kasalardan, Skyblock Pass'ten ve zindan ödüllerinden gelir."),
        ("Menüyü aç", "`/dungeon` (ya da `/warp` menüsündeki zindan düğmesi) zindan menüsünü açar."),
        ("Parti kur (isteğe bağlı)", "Menüden parti menüsüne geçebilir ya da **Lonca ile Gir** düğmesiyle çevrimiçi lonca üyelerini partine davet edebilirsin. Bkz. [Parti](../parti/)."),
        ("Zindana Katıl", "**Zindana Katıl**'a tıkla. Anahtar **parti liderinden** düşer; partideki herkes birlikte ışınlanır. Zindan açılamazsa anahtar geri verilir."),
    ]))
    b += callout("warn", "Sadece lider", "Partideysen zindanı yalnızca **parti lideri** başlatabilir. Anahtar da yalnızca liderde gerekir.")
    b += sec("Zindan menüsü", table(["Düğme", "Ne yapar"], [
        ["Zindana Katıl", "1 anahtar harcayıp zindanı başlatır. Envanterindeki anahtar sayısını ve en iyi seviyeni gösterir."],
        ["Parti", "Parti menüsünü açar."],
        ["Lonca ile Gir", "Çevrimiçi lonca üyelerini partine davet eder."],
        ["Zindan Ödülleri", "Neler kazanabileceğini sohbette listeler."],
        ["Zindan Sıralaması", "İlk 5'i gösterir; tıklayınca ilk 10 açılır."],
    ]))
    b += sec("Kule nasıl ilerler", kv([
        ("Seviye", "Her kat bir seviyedir. Kattaki bütün yaratıkları öldürünce **demir parmaklıklı kapı açılır** ve merdivenle bir üst kata çıkarsın. Işınlanma yoktur."),
        ("Yaratıklar", "Yaratıklar katın her yerinde dalgalar hâlinde doğar. Sağ üstteki çubuk kalan yaratık sayısını gösterir."),
        ("Patron", "10, 20, 30… seviyelerde o zindanın **dev patronu** çıkar. Önce kısa bir **giriş sahnesi** izlersin, sonra savaş başlar. Patron arada yardımcı yaratıklar da çağırır."),
        ("Yukarı devam", "Patron ölünce sandığını al ve **merdivenle yürüyerek** 11. kata çık. Mola, geri sayım ya da ışınlanma yoktur. Girdiğin zindan sonuna kadar **aynı zindan** olarak sürer."),
        ("Zorluk", "Her 10 seviyede yaratıklar güçlenir ve öldürmen gereken yaratık sayısı artar (en çok **60**, aynı anda sahada en çok **20**). Yaratıklar her seviyede biraz hızlanır. Patronun canı **%60**, hasarı **%20** artar. Üst sınır yoktur."),
        ("Parti büyüklüğü", "Kalabalık partide yaratık sayısı (kişi başı **%30**) ve patron canı (kişi başı **%75**) artar."),
    ]))
    b += sec("Kurallar", kv([
        ("Can", "Herkesin **3 canı** vardır, her patrondan sonra **+1 can** gelir. Canların biterse zindandan çıkarsın."),
        ("Süre", "Bir seviye **15 dakika** içinde temizlenmezse zindan biter."),
        ("Bitiş", "Herkes çıkınca ya da canlar bitince zindan kapanır. Açmadığın sandıklar envanterine eklenir ve ulaştığın seviye sıralamaya yazılır."),
        ("Bloklar", "Blok **kıramaz** ve **yerleştiremezsin**."),
        ("Yasaklar", "Ender incisi, chorus meyvesi ve ışınlanma kapalı."),
        ("Komutlar", "Yalnızca `/dungeon`, `/party`, `/msg`, `/tell`, `/w`, `/r` ve `/help` çalışır."),
        ("Çıkış", "`/dungeon leave`."),
    ]))
    b += sec("Zindanlar ve patronlar", p("Her girişte üç zindandan biri rastgele seçilir. Her birinin kendine ait katları ve patronu vardır. 11–20. katlar aynı zindanın ikinci planıdır; 1–10 ile dönüşümlü gelir.") + table(["Zindan", "Patron", "Katlar (1–9)"], [
        ["**Buz Kulesi**", "**Buz Ejderhası**", "Kristal Salonu, Donmuş Nehir, Koru, Harabe, Arşiv, Mezarlık, Teras, Hücreler, Maden"],
        ["**Antik Kale**", "**Kadim Hidra**", "Kale Avlusu, Yemekhane, Cephanelik, Şapel, Hendekli İç Kale, Sarnıç, Satranç Salonu, Surlar, Hazine Dairesi"],
        ["**Nether Kalesi**", "**Cehennem Ejderi**", "Lav Kanalları, Dökümhane, Mantar Ormanı, Asılı Kafesler, Bazalt Deltası, Kaburga Yolu, Portal Meydanı, Dev Kafatası, Ayin Odası"],
    ]) + p("10. kat her zindanda patron salonudur."))
    b += sec("Zindan yaratıkları", p("Yaratıkların hepsi **özel modellerle** görünür. Derine indikçe daha güçlü yaratıklar karışır.") + table(["Yaratık", "Zindandaki adı", "Hangi katlarda"], [
        ["Zombi", "**Çürümüş Zindan Bekçisi**", "1–4"],
        ["İskelet", "**İskelet Okçu**", "1–5"],
        ["Vindicator", "**Zindan Muhafızı**", "3–6"],
        ["Wither İskeleti", "**Kara Şövalye**", "5–9"],
        ["Hoglin", "**Yaban Canavarı**", "6–9"],
        ["Piglin Brute", "**Altın Gladyatör**", "7–9"],
        ["Ravager", "Zindanın **dev patronu**", "10, 20, 30…"],
    ]) + p("Kat numaraları her 10 seviyede baştan sayılır: 11. seviye 1. kat gibidir ama yaratıklar daha güçlüdür."))
    b += sec("Ödüller", p("Her katı temizleyince katta bir **ender sandığı** belirir. Sandık **herkese ayrıdır**: her oyuncu kendi ödülünü alır.") + table(["Ödül", "Ne zaman"], [
        ["Shard, altın elma, XP", "Her kat (miktar kat ilerledikçe artar)"],
        ["Ruh Küpü, Kırmızı Shard, demir ve altın külçesi", "Her kat, şansa bağlı"],
        ["Elmas, zümrüt", "3. kattan itibaren"],
        ["Lapis, ender incisi", "4. kattan itibaren"],
        ["Netherite parçası, yankı kırığı", "6. kattan itibaren"],
        ["Büyülü altın elma, netherite külçesi", "8. kattan itibaren"],
        ["**Alev Çekirdeği**", "2. kattan itibaren, şans kat ilerledikçe artar"],
        ["**Yeşil Çekirdek**", "4. kattan itibaren"],
        ["**Karanlık Çekirdek**", "6. kattan itibaren"],
        ["Tomurcuk / Çiçek / Meyve PlumKasa anahtarı", "Tomurcuk her kat, Çiçek 5., Meyve 8. kattan itibaren"],
    ]) + callout("tip", "Patron ödülü", "Patronu yenince **üç çekirdek de garantidir** (Karanlık Çekirdek iki tane) ve büyük Shard ödülü gelir. Her 10 seviyede para ödülü **%80** büyür."))
    b += sec("Sıralama", p("Zindanda ulaştığın **en yüksek seviye** kaydedilir. `/dungeon top` ilk 10'u, kendi en iyi seviyeni ve sıranı gösterir. Sıralama zindan menüsünde de var.") + table(["Komut", "Ne yapar"], [
        ["`/dungeon`", "Zindan menüsü"],
        ["`/dungeon start`", "Menüsüz zindan başlatır (anahtar gerekir)"],
        ["`/dungeon top`", "Sıralama (ilk 10)"],
        ["`/dungeon info`", "Zindan listesi; zindandaysan seviyen ve kalan canın"],
        ["`/dungeon guild`", "Lonca üyelerini partine davet eder"],
        ["`/dungeon leave`", "Zindandan çıkar"],
    ]))
    b += p("Çekirdeklerle ne dövebileceğini [Demirci](../demirci/) sayfasında gör.")
    # ZENGIN:zindanlar
    b += sec("İlk zindanın", steps([
        ("Anahtar al", "Kasalardan, Skyblock Pass'ten ya da zindan ödüllerinden Zindan Anahtarı edin."),
        ("Menüyü aç", "`/dungeon` yaz."),
        ("Katıl", "Zindana Katıl'a tıkla; 1 anahtar harcanır, parti varsa herkes birlikte ışınlanır."),
        ("Temizle", "Kattaki bütün yaratıkları öldür; kapı açılınca merdivenle yukarı çık."),
    ]))
    b += sec("Sık sorulanlar", details("Zindan açılamazsa anahtarım ne olur?", p("Anahtar geri verilir.")) +
             details("Zindanı kim başlatır?", p("Partideysen yalnızca parti lideri; anahtar da yalnızca onda gerekir.")) +
             details("Patron ne zaman çıkar?", p("Her 10 seviyede bir (10, 20, 30…).")))
    return b


@page("demirci", "Demirci",
      "14 özel silah ve alet: tarifler, ihtiyaç duyulan çekirdekler ve bedeller.")
def _():
    b = lead("`/forge` demirci menüsünü açar. Her tarif; **çekirdek**, ham madde (elmas, zümrüt, netherite) ve **Kırmızı Shard** ister. Karanlık, Yeşil ve Alev çekirdekleri [zindanlardan](../zindanlar/) düşer.")
    b += chips(["Karanlık Çekirdek", "Yeşil Çekirdek", "Alev Çekirdeği"])
    b += sec("Kılıçlar", recipes([
        recipe("Mitik Kılıç", "Hasar 9 · Hız 1.8", [("2×", "Karanlık Çekirdek"), ("3×", "Netherite külçesi"), ("48×", "Elmas"), ("1.500", "Kırmızı Shard")]),
        recipe("Alev Kılıcı", "Hasar 9 · Hız 1.9 · Yanma 3 sn", [("2×", "Alev Çekirdeği"), ("5×", "Netherite külçesi"), ("48×", "Elmas"), ("1.500", "Kırmızı Shard")]),
        recipe("Kral Kılıcı", "Hasar 8 · Hız 1.9", [("2×", "Alev Çekirdeği"), ("48×", "Zümrüt"), ("48×", "Elmas"), ("1.500", "Kırmızı Shard")]),
        recipe("Zindan Kılıcı", "Hasar 7 · Hız 2.2", [("1×", "Yeşil Çekirdek"), ("1×", "Netherite külçesi"), ("48×", "Zümrüt"), ("48×", "Elmas"), ("500", "Kırmızı Shard")]),
    ]))
    b += sec("Baltalar ve tırpanlar", recipes([
        recipe("Alev Baltası", "Hasar 11 · Hız 1.2 · Yanma 2 sn", [("2×", "Alev Çekirdeği"), ("5×", "Netherite külçesi"), ("48×", "Elmas"), ("1.500", "Kırmızı Shard")]),
        recipe("Demonit Baltası", "Hasar 11 · Hız 1.4", [("2×", "Karanlık Çekirdek"), ("5×", "Netherite külçesi"), ("48×", "Elmas"), ("1.500", "Kırmızı Shard")]),
        recipe("Mithril Baltası", "Hasar 11 · Hız 1.2", [("2×", "Yeşil Çekirdek"), ("128×", "Zümrüt"), ("1.500", "Kırmızı Shard")]),
        recipe("İblis Tırpanı", "Hasar 13 · Hız 0.7", [("1×", "Karanlık Çekirdek"), ("1×", "Alev Çekirdeği"), ("5×", "Netherite külçesi"), ("1.500", "Kırmızı Shard")]),
        recipe("Siber Tırpan", "Hasar 14 · Hız 0.4", [("1×", "Karanlık Çekirdek"), ("1×", "Yeşil Çekirdek"), ("128×", "Elmas"), ("1.500", "Kırmızı Shard")]),
    ]))
    b += sec("Yaylar", recipes([
        recipe("Karanlık Yayı", "Zırh +3", [("3×", "Karanlık Çekirdek"), ("3×", "Netherite külçesi"), ("1.500", "Kırmızı Shard")]),
        recipe("Kral Yayı", "Maks. can +1 · Zırh +2", [("4×", "Alev Çekirdeği"), ("1.500", "Kırmızı Shard")]),
        recipe("Ruh Yayı", "Maks. can +2", [("1×", "Karanlık Çekirdek"), ("1×", "Yeşil Çekirdek"), ("128×", "Elmas"), ("5.000", "Ruh küpü")]),
    ]))
    b += sec("Kazmalar", recipes([
        recipe("Enerji Kazması", "Kazma verimi +8", [("1×", "Yeşil Çekirdek"), ("1×", "Alev Çekirdeği"), ("2×", "Netherite külçesi"), ("1.000", "Kırmızı Shard")]),
        recipe("Tanrı Kazması", "Kazma verimi +10", [("1×", "Karanlık Çekirdek"), ("1×", "Yeşil Çekirdek"), ("1×", "Alev Çekirdeği"), ("4×", "Netherite külçesi"), ("2.000", "Kırmızı Shard")]),
    ]))
    b += callout("note", "Hasar ve hız", "Hasar ve hız değerleri, eşyayı elinde tutarken ana el değeridir. Hız yükseldikçe saldırı daha sık yapılır; tırpanlar yavaş ama çok vurur.")
    b += p("Eşyaların tüm özellikleri için: [Özel Eşyalar](../ozel-esyalar/).")
    # ZENGIN:demirci
    b += sec("Hangi silah için ne toplanır", ul([
        "**En ucuz:** Zindan Kılıcı: 1 Yeşil Çekirdek, 1 Netherite, 48 Zümrüt, 48 Elmas ve 500 Kırmızı Shard.",
        "**Kazma:** Enerji Kazması 1.000, Tanrı Kazması 2.000 Kırmızı Shard.",
        "**Yay:** Karanlık ve Kral Yayı 1.500 Kırmızı Shard; Ruh Yayı ise 5.000 ruh küpü ister.",
        "Çoğu silah 1.500 Kırmızı Shard'dır; günlük görevlerin tamamı günde 14 Kırmızı Shard verir, o yüzden ejderha ve Pass ödüllerini de biriktir.",
    ]))
    b += sec("Sık sorulanlar", details("Çekirdekler nereden gelir?", p("Zindanlardan düşer.")) +
             details("Demirciye gitmek için warp gerekir mi?", p("Hayır, `/forge` yeter.")) +
             details("Hız değeri ne demek?", p("Hız yükseldikçe saldırı daha sık yapılır; tırpanlar yavaş ama çok vurur.")))
    return b


@page("ozel-esyalar", "Özel Eşyalar",
      "Sunucuya özel silahlar, aletler, anahtarlar ve çekirdekler.")
def _():
    b = lead("Sunucudaki özel eşyaların hepsi tek bir kaynaktan gelir. Hepsini komutla değil oyun içinden kazanırsın.")
    b += sec("Silahlar ve aletler", table(["Eşya", "Tür", "Hasar", "Hız", "Diğer"], [
        ["Mitik Kılıç", "Kılıç", "9", "1.8", ""],
        ["Alev Kılıcı", "Kılıç", "9", "1.9", "Yanma süresi +3"],
        ["Kral Kılıcı", "Kılıç", "8", "1.9", ""],
        ["Zindan Kılıcı", "Kılıç", "7", "2.2", ""],
        ["Alev Baltası", "Balta", "11", "1.2", "Yanma süresi +2"],
        ["Demonit Baltası", "Balta", "11", "1.4", ""],
        ["Mithril Baltası", "Balta", "11", "1.2", ""],
        ["İblis Tırpanı", "Tırpan (balta)", "13", "0.7", ""],
        ["Siber Tırpan", "Tırpan (balta)", "14", "0.4", ""],
        ["Karanlık Yayı", "Yay", "—", "—", "Zırh +3"],
        ["Kral Yayı", "Yay", "—", "—", "Maks. can +1, Zırh +2"],
        ["Ruh Yayı", "Yay", "—", "—", "Maks. can +2"],
        ["Enerji Kazması", "Kazma", "—", "—", "Kazma verimi +8"],
        ["Tanrı Kazması", "Kazma", "—", "—", "Kazma verimi +10"],
    ], num=(2, 3)))
    b += p("Hepsinin tarifi: [Demirci](../demirci/).")
    b += sec("Anahtarlar", table(["Anahtar", "Ne açar", "Nerede"], [
        ["Zindan Anahtarı", "Zindana giriş (1 anahtar, parti lideri harcar)", "`/dungeon`"],
        ["AFK Sandık Anahtarı", "AFK kasası", "`/warp crates`"],
        ["Tomurcuk PlumKasa Anahtarı", "Tomurcuk PlumKasa", "`/warp crates`"],
        ["Çiçek PlumKasa Anahtarı", "Çiçek PlumKasa", "`/warp crates`"],
        ["Meyve PlumKasa Anahtarı", "Meyve PlumKasa", "`/warp crates`"],
    ]))
    b += sec("Çekirdekler", table(["Çekirdek", "Kullanım"], [
        ["Karanlık Çekirdek", "Eşya dövmek, `/forge`"],
        ["Yeşil Çekirdek", "Eşya dövmek, `/forge`"],
        ["Alev Çekirdeği", "Eşya dövmek, `/forge`"],
    ]))
    # ZENGIN:ozel-esyalar
    b += sec("Eşya nasıl edinilir", steps([
        ("Çekirdekleri topla", "Karanlık, Yeşil ve Alev çekirdeği eşya dövmek için kullanılır; oyun içinden kazanırsın."),
        ("Demirciye git", "`/forge` ile tarife bak ve eşyayı dövdür ([Demirci](../demirci/))."),
        ("Anahtarları kullan", "Zindan Anahtarı `/dungeon`'da, kasa anahtarları `/warp crates`'ta kullanılır."),
    ]))
    b += sec("Hangi silah kime", ul([
        "**Hızlı vuruş isteyenler:** Zindan Kılıcı (hız 2,2) ve Alev Kılıcı (hız 1,9).",
        "**Ağır vuruş isteyenler:** İblis Tırpanı (hasar 13) ve Siber Tırpan (hasar 14), ama çok yavaştırlar (0,7 ve 0,4).",
        "**Uzaktan savaşanlar:** Karanlık Yayı, Kral Yayı (maks. can +1, zırh +2) ve Ruh Yayı (maks. can +2).",
        "**Madenciler:** Enerji Kazması (verim +8) ve Tanrı Kazması (verim +10).",
    ]))
    b += sec("Sık sorulanlar", details("Bu eşyaları komutla alabilir miyim?", p("Hayır. Hepsini oyun içinden kazanırsın.")) +
             details("Zindan Anahtarı kimde harcanır?", p("Zindana giriş için 1 anahtar gerekir ve parti lideri harcar.")))
    return b


_POOLS = [
    ("500", "Shard", ["Otomatik Sarma", "Nether Belası", "Kırılma Laneti", "Ölüm Laneti", "Boğulmuş Laneti", "Kırılganlık Laneti"]),
    ("1.000", "Shard", ["Patlamalı Madencilik", "Körlük", "Soğuk Çelik", "Şaşırtan Oklar", "Şaşkınlık", "Şifa", "Süzülme"]),
    ("1.500", "Shard", ["Ateş Kalkanı", "Alev Yürüyücü", "Meşale", "Ghast", "Cam Kırıcı", "Sertleşmiş", "Hız", "Gece Görüşü", "Kalıcı"]),
    ("100", "ruh küpü", ["Buz Görünümü", "Buz Kalkanı", "Cehennem Ateşi", "Zıplama", "Kamikaze", "Şanslı Madenci", "Çevik"]),
    ("250", "ruh küpü", ["Felç", "Zehirli Oklar", "Öfke", "Sekme", "Yenilenme", "Yeniden Ekici", "Onarma", "Ruh Bağı"]),
    ("350", "ruh küpü", ["Roket", "Doygunluk", "Usta Balıkçı", "İpek Sandık", "İpek Spawner", "Eritici"]),
    ("400", "ruh küpü", ["Keskin Nişancı", "Hayatta Kalıcı", "Telekinezi", "Öfke Nöbeti", "Tutumlu", "Vampir Okları", "Damar Madencisi", "Zehir", "Köy Savunucusu", "Bilgelik"]),
    ("500", "ruh küpü", ["Sürat", "Yıldırım", "Ağaç Devirici", "Tünel", "Solgun", "Solgun Oklar", "Vampir", "Aşırıcı"]),
]


@page("buyuler", "Büyüler",
      "Özel büyü kitapları: Rastgele Gizem Kutusu'nun 8 seviyesi, fiyatları ve çıkabilecek büyüler.")
def _():
    b = lead("Sunucuda vanilla büyülerin yanında **80'den fazla** özel büyü var. Bunlara **Rastgele Gizem Kutusu** ile ulaşırsın: kutuyu alınca havuzdaki büyülerden biri **rastgele** kitap olarak gelir. `/menu` içindeki **Özel Büyüler** ya da `/warp enchant` ile alırsın.")
    b += callout("info", "Kutu çeşitleri", "İlk üç kutu **Shard**, diğer beş kutu **ruh küpü** ile alınır. Ruh küpü kutularında madencilik, ekim ve savaş büyüleri bulunur (Ağaç Devirici, Damar Madencisi, Eritici, Telekinezi…).")
    b += sec("Kutular ve havuzları", p("Sekiz kutu vardır; her kutunun kendi büyü havuzu ve bedeli var."))
    for i, (price, cur, names) in enumerate(_POOLS, 1):
        b += sec(f"Kutu {i} — {price} {cur}", chips(names), level=3)
    b += p("Havuzdaki büyülerden **biri** gelir; hangisinin geleceğini seçemezsin.")
    # ZENGIN:buyuler
    b += sec("Hangi kutu", ul([
        "**Başlangıç (Shard):** Kutu 1-3 (500 / 1.000 / 1.500 Shard). Otomatik Sarma, Patlamalı Madencilik, Alev Yürüyücü gibi büyüler çıkar.",
        "**Madenci:** Kutu 6 (Eritici, İpek Spawner) ve Kutu 7 (Damar Madencisi, Telekinezi) 350-400 ruh küpüdür.",
        "**Odun ve hız:** Kutu 8 (500 ruh küpü) Ağaç Devirici, Tünel ve Sürat verir.",
    ]))
    b += sec("Sık sorulanlar", details("İstediğim büyüyü seçebilir miyim?", p("Hayır. Havuzdaki büyülerden biri rastgele gelir.")) +
             details("Nereden alırım?", p("`/menu` içindeki Özel Büyüler ya da `/warp enchant`.")) +
             details("Ruh küpü nasıl kazanılır?", p("Yaratık öldürerek; ayrıntı Ruh Küpü sayfasında.")))
    return b


@page("kasalar", "Kasalar ve Anahtarlar",
      "4 PlumKasa: Tomurcuk, Çiçek, Meyve ve AFK. Hangi anahtar hangi kasayı açar.")
def _():
    b = lead("Kasalar `/warp crates` alanında durur. Ödüllerini `/cratesui` ya da `/menu` → **Kasa Listesi** ile önizlersin. Kasayı, kasanın **anahtarı** ile açarsın.")
    b += table(["Kasa", "Anahtar", "Ödül sayısı"], [
        [f"Tomurcuk PlumKasa {badge('Tomurcuk', 'elite')}", "Tomurcuk PlumKasa Anahtarı", "19"],
        [f"Çiçek PlumKasa {badge('Çiçek', 'legend')}", "Çiçek PlumKasa Anahtarı", "17"],
        [f"Meyve PlumKasa {badge('Meyve', 'lethal')}", "Meyve PlumKasa Anahtarı", "7"],
        ["AFK Kasası", "AFK Sandık Anahtarı", "31"],
    ], num=(2,))
    b += callout("note", None, "Kasaların içinden başka kasa anahtarları ve **Zindan Anahtarı** da çıkabilir; yani bir kasa seni bir üstünü açmaya taşıyabilir.")
    b += sec("Anahtar nereden gelir", ul([
        "[Skyblock Pass](../skyblock-pass/) adımlarından ve premium bonuslarından (AFK, Tomurcuk, Çiçek, Meyve PlumKasa anahtarları)",
        "[Ejderha etkinliği](../ejderha/) sıralamasından (Tomurcuk, Çiçek, Meyve PlumKasa anahtarları)",
        "Diğer kasalardan (bir kasa başka bir kasanın anahtarını verebilir)",
    ]))
    b += sec("AFK Kasası", p("**AFK Sandık Anahtarı** ile açılır. 31 ödüllü en geniş kasadır: elmas, altın, demir, obsidyen ve anahtarlar çıkar. AFK anahtarı [Skyblock Pass](../skyblock-pass/) premium bonuslarından da çıkar."))
    # ZENGIN:kasalar
    b += sec("Kasa nasıl açılır", steps([
        ("Kasa alanına git", "`/warp crates` ile kasaların durduğu alana gel."),
        ("Anahtarı hazırla", "Her kasanın kendi anahtarı vardır: kasanın adıyla aynı anahtarı envanterinde taşımalısın."),
        ("Kasaya tıkla", "Kasaya tıkla; ödül çıkar. Ödüller önceden `/cratesui` ya da `/menu` → **Kasa Listesi** ile görülür."),
        ("Yeni anahtar çıkarsa", "Bazı kasalar başka kasanın anahtarını verir; onu da aynı alanda kullanırsın."),
    ]))
    b += sec("Hangisini ne zaman aç", table(["Kasa", "Ödül sayısı", "Not"], [
        ["Tomurcuk", "19", "PlumKasa serisinin ilki."], ["Çiçek", "17", "PlumKasa serisinin ikincisi."], ["Meyve", "7", "PlumKasa serisinin üçüncüsü; en az ödüllü kasa."], ["AFK", "31", "En geniş ödül listesi: elmas, altın, demir, obsidyen ve anahtarlar."],
    ], num=(1,)))
    b += sec("Sık sorulanlar", details("Anahtarım yoksa ne yaparım?", p("Anahtarlar [Skyblock Pass](../skyblock-pass/) adımlarından, [Ejderha](../ejderha/) sıralamasından ve diğer kasalardan gelir.")) +
             details("Ödülleri açmadan görebilir miyim?", p("Evet. `/cratesui` ya da `/menu` içindeki **Kasa Listesi** ödülleri önizler.")) +
             details("Zindan anahtarı nereden çıkar?", p("Kasaların içinden çıkabilir; bir kasa seni üst kasaya ya da zindana taşıyabilir.")))
    return b


@page("kitler", "Kitler",
      "Yemek, Başlangıç ve rütbe kitleri: içerikleri ve bekleme süreleri.")
def _():
    b = lead("`/kits` menüsünden kitlerini alırsın. İlk sayfada **Yemek**, **Başlangıç** ve **VIP** kitleri durur; **İleri** ile **MVIP** ve **PVIP** kitlerine geçersin. Doğrudan almak için `/kit <ad>`.")
    b += table(["Kit", "Bekleme", "İçerik"], [
        ["Yemek", "30 dakika", "16 pişmiş domuz eti, 8 ekmek"],
        ["Başlangıç (`newbie`)", "7 gün", "Taş kılıç, demir kazma, zincir zırh seti, su ve lav kovası, 8 ekmek"],
        [f"VIP (`vip`) {badge('VIP', 'elite')}", "7 gün", "Demir zırh seti (Koruma I, Kırılmazlık II), Verim III · Servet I · Kırılmazlık III demir kazma, 3 altın elma, 1 elmas"],
        [f"MVIP (`mvip`) {badge('MVIP', 'legend')}", "7 gün", "Elmas zırh seti (Koruma I, Kırılmazlık II), elmas balta, Verim II · Servet II elmas kazma, 1 netherite parçası, 3 elmas"],
        [f"PVIP (`pvip`) {badge('PVIP', 'lethal')}", "7 gün", "Elmas zırh seti (Koruma II, Kırılmazlık II), Verim IV · Servet II netherite kazma, 8 altın elma, 3 netherite parçası, 5 elmas"],
    ])
    b += callout("info", "Rütbe kiti", "VIP, MVIP ve PVIP kitleri ilgili rütbeyi gerektirir. [Rütbeler](../rutbeler/)")
    # ZENGIN:kitler
    b += sec("Kit nasıl alınır", steps([
        ("Menüyü aç", "`/kits` yaz. İlk sayfada Yemek, Başlangıç ve VIP kitleri görünür."),
        ("Sayfa değiştir", "**İleri** ile MVIP ve PVIP kitlerine geçersin."),
        ("Kiti al", "Kite tıkla ya da doğrudan `/kit <ad>` yaz. Örnek: `/kit newbie`."),
        ("Beklemeyi bil", "Aldıktan sonra kitin bekleme süresi başlar. Yemek kiti 30 dakikada, diğerleri 7 günde bir yenilenir."),
    ]))
    b += sec("Hangi kit ne işe yarar", table(["Kit", "Ne zaman kullan"], [
        ["Yemek", "Açlığın bitince. 30 dakikada bir alınabildiği için en sık kullanılan kittir."],
        ["Başlangıç", "Yeni başlayanlara. İlk ekipman: zincir zırh, demir kazma, taş kılıç, su ve lav kovası."],
        ["VIP", "İlk rütbe. Demir ekipman, Servet I demir kazma ve 3 altın elma."],
        ["MVIP", "Elmas ekipman. Servet II elmas kazma ve elmas balta."],
        ["PVIP", "En güçlü kit. Netherite kazma (Verim IV, Servet II), 8 altın elma ve 3 netherite parçası."],
    ]))
    b += sec("Sık sorulanlar", details("Rütbem yoksa VIP kitini alabilir miyim?", p("Hayır. VIP, MVIP ve PVIP kitleri ilgili rütbeyi gerektirir.")) +
             details("Kit haftada bir mi yoksa her kit ayrı mı bekliyor?", p("Her kitin kendi bekleme süresi var: Yemek 30 dakika, Başlangıç ve rütbe kitleri 7 gün.")) +
             details("Kitleri nereden görürüm?", p("`/kits` menüsünde hepsi listelenir; her kitin üstünde içeriği yazar.")))
    return b
