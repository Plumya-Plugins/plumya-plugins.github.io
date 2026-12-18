from lib import *

PAGES = []


def page(slug, title, desc):
    def deco(fn):
        PAGES.append({"slug": slug, "title": title, "desc": desc, "body": fn()})
        return fn
    return deco


@page("para-birimleri", "Para Birimleri",
      "Shard, Kırmızı Shard, ruh küpü, Ay Jetonu, farm coinleri ve kredi: her birinin nereden kazanıldığı ve nereye harcandığı.")
def _():
    b = lead("Sunucuda altı değer vardır. Karıştırmamak için hepsini tek tabloda topladık. Ana para birimi **Shard**'dır; **Kırmızı Shard** ondan ayrı, ikinci bir para birimidir.")
    b += table(["Birim", "Ne için", "Nereden gelir"], [
        ["**Shard**", "Ada, üreteç, büyü ve reklam", "Görevler, meslekler, mağazaya satış, meteor"],
        ["**Kırmızı Shard**", "Demirhane", "Günlük görev, Skyblock Pass, ejderha etkinliği, madencilik şansı"],
        ["**Ruh küpü**", "Minion, spawner, büyü, silah", "Yaratık öldürmek"],
        ["**Ay Jetonu**", "[AFK Marketi](../afk/#afk-marketi)", "AFK sunucusunda beklemek (dakikada 1)"],
        ["**Farm coinleri**", "[Farm Marketi](../cift-bolgesi/#farm-marketi)", "Çiftlik bölgesinde ekin kırmak (şansa bağlı, eşya olarak)"],
        ["**Kredi**", "Mağaza sitesi alışverişi", "Siteden yüklenir"],
    ])
    b += sec("Shard", p("Sunucunun ana para birimidir; **Shard Sıralaması**, **Shard Mağazası** ve **Ada Bankası** bu birimle çalışır. `/menu` üstünde bakiyeni görürsün.") + table(["Kazanç", "Harcama"], [
        ["[Günlük görevler](../gunluk-gorevler/) (1.000 / 2.500 / 7.500)", "[Ada yükseltmeleri](../ada-yukseltmeleri/)"],
        ["[Meslekler](../meslekler/)", "[Cevher üreteci](../cevher-ureteci/)"],
        ["[Mağazalara](../magazalar/) eşya satmak ([dinamik fiyat](../piyasa/))", "[Büyü kutuları](../buyuler/) (500, 1.000, 1.500)"],
        ["[Çiftçi](../ciftci/) ürünlerini satmak", "[Ejderha etkinliği](../ejderha/) girişi (1.000)"],
        ["[Meteor](../meteor/) ve [ejderha](../ejderha/) ödülleri", "[Ada reklamı](../ada-reklamlari/), mağazadan alım, [açık artırma](../acik-artirma-takas/)"],
        ["Ada bankası faizi (günde %10)", ""],
        ["[AFK Marketi](../afk/#afk-marketi) ve [Farm Marketi](../cift-bolgesi/#farm-marketi)", ""],
    ]))
    b += sec("Shard nereye harcanır", cards([
        ("Haftalık Piyango", "Bilet al, Pazar 21:00'de havuzun %80'ini kazanma şansı.", "../piyango/", "Şans"),
        ("Kapalı Kutu Mezatı", "İçi bilinmeyen kutuları açık artırmada kap.", "../mezat/", "Şans"),
        ("Altın Tavşan Avı", "Av araçlarını al, tavşanı yakala.", "../altin-tavsan/", "Etkinlik"),
        ("Para Ağacı", "Fidan al, her gün sula, altın meyve hasat et.", "../para-agaci/", "Yatırım"),
        ("Kayrak Taşı", "Spawn'daki dev kayaya vur, ilk 3'e gir.", "../kayrak-tasi/", "Etkinlik"),
    ], cols=2))
    b += sec("Kırmızı Shard", p("**Shard**'tan ayrı, ikinci bir para birimidir. Skor tablonda ve **Kırmızı Shard Sıralaması**'nda görünür. Demirhanede çekirdeklerle birlikte harcanır. Oyuncular arasında transfer edilmez.") + table(["Kaynak", "Miktar"], [
        ["Kolay / orta / zor günlük görev", "2 / 5 / 7"],
        ["Skyblock Pass adımları (ücretsiz + premium)", "10 – 2.000"],
        ["[Ejderha etkinliği](../ejderha/) sıralaması", "2 – 15"],
        ["Madencilik şansı", "+1 (şansa bağlı)"],
    ], num=(1,)) + p("Harcama: [Demirci](../demirci/) tariflerinde **500 – 2.000** Kırmızı Shard."))
    b += sec("Ruh küpü", p("Yaratık öldürünce düşer. Rütbene göre çarpılır. Ayrıntı: [Ruh Küpü](../ruh-kupu/)."))
    b += sec("Kredi", p("Mağaza sitesinden yüklediğin bakiyedir. `/credit` ile bakarsın. Site alışverişinde kullanılır; oyun içi harcama için bu sayfada ayrı bir mağaza yoktur."))
    # ZENGIN:para-birimleri
    b += sec("Hangisini nerede harcarım", table(["İhtiyacın", "Birim"], [
        ["Ada yükseltmesi, üreteç, büyü kutusu 1-3", "Shard"], ["Silah dövdürmek", "Kırmızı Shard"], ["Minion, spawner, büyü kutusu 4-8", "Ruh Küpü"],
        ["AFK Marketi", "Ay Jetonu"], ["Farm Marketi", "Farm coinleri"], ["Uçuş efektleri", "Kredi"],
    ]))
    b += sec("Sık sorulanlar", details("Kırmızı Shard'ı başkasına verebilir miyim?", p("Hayır. Oyuncular arasında transfer edilmez.")) +
             details("Kredi nereden gelir?", p("Siteden yüklenir; ayrıca hile inceleme oylarıyla da kazanılır.")))
    return b


@page("ruh-kupu", "Ruh Küpü",
      "Yaratık öldürerek kazanılan özel para birimi: kazanma oranları, rütbe çarpanı ve harcama yerleri.")
def _():
    b = lead("Ruh küpü, yaratık öldürünce şansa bağlı olarak düşen özel bir para birimidir. Düştüğünde sohbette ve sesle haber verilir. Bakiyene `/soul amount` ile bakarsın.")
    b += sec("Kazanma", table(["Yaratık", "Şans", "Miktar"], [
        ["Zombi köylü", "%100", "2"],
        ["Piglin", "%100", "1"],
        ["Zombi, Husk, Creeper, İskelet, Örümcek, Mağara örümceği, Ghast, Zombi piglin, Magma küpü", "%20", "1"],
        ["Enderman, Blaze", "%20", "2"],
        ["Wither iskeleti", "%20", "3"],
        ["Slime", "%10", "1"],
        ["Cadı", "%50", "2"],
        ["Mooshroom", "%50", "1"],
        ["Domuz, koyun, inek, tavuk, kalamar", "%20", "1"],
        ["Ejderha", "%100", "50"],
        ["Wither", "%100", "70"],
        ["Warden", "%100", "150"],
    ], num=(1, 2)))
    b += sec("Rütbe çarpanı", table(["Rütbe", "Çarpan"], [
        ["Tutorial (başlangıç)", "x1"],
        [badge("VIP", "elite"), "x2"],
        [badge("MVIP", "legend"), "x3"],
        [badge("PVIP", "lethal"), "x4"],
    ]) + p("Çarpan, düşen ruh küpü miktarına uygulanır. Ölünce ruh küpü **kaybetmezsin**."))
    b += sec("Komutlar", table(["Komut", "Ne yapar"], [
        ["`/soul amount [oyuncu]`", "Bakiyeni ya da başka oyuncunun bakiyesini gösterir."],
        ["`/soul send <oyuncu> <miktar>`", "Başka bir oyuncuya ruh küpü gönderir. Kendine gönderemezsin."],
        ["`/soul top`", "En çok ruh küpü olan 10 oyuncuyu listeler."],
    ]))
    b += sec("Nereye harcanır", table(["Yer", "Ne alırsın", "Bedel"], [
        ["[Ruh Küpü Mağazası](../magazalar/#ruh-kupu-magazasi)", "Minionlar", "3.000"],
        ["[Ruh Küpü Mağazası](../magazalar/#ruh-kupu-magazasi)", "Zombi, İskelet spawner", "5.000"],
        ["[Ruh Küpü Mağazası](../magazalar/#ruh-kupu-magazasi)", "Blaze, Enderman spawner", "7.000"],
        ["[Büyü kutuları](../buyuler/)", "Rastgele büyü kitabı", "100 – 500"],
        ["[Demirci](../demirci/)", "Ruh Yayı / Kral Yayı tarifi", "5.000"],
    ], num=(2,)))
    # ZENGIN:ruh-kupu
    b += sec("Ruh küpü kazanmanın yolları", ul([
        "**En hızlı:** Warden (150), Wither (70) ve Ejderha (50) %100 şansla düşer; ama güçlü yaratıklardır.",
        "**Düzenli:** Zombi köylü (%100, 2 adet) ve Piglin (%100, 1 adet) her öldürdüğünde garanti verir.",
        "**Yan gelir:** Cadı %50 ihtimalle 2 adet verir; sıradan yaratıklar %20 ihtimalle 1 adet düşürür.",
    ]))
    b += sec("Örnek hesap", p("MVIP'sen çarpanın x3'tür. Bir Wither öldürürsen 70 × 3 = **210 ruh küpü** alırsın. Aynı Wither'ı rütbesiz öldürürsen 70 alırsın."))
    b += sec("Sık sorulanlar", details("Ölünce ruh küpü kaybeder miyim?", p("Hayır. Ölünce ruh küpü kaybetmezsin.")) +
             details("Başkasına gönderebilir miyim?", p("Evet: `/soul send <oyuncu> <miktar>`. Kendine gönderemezsin.")) +
             details("Çarpan neye uygulanır?", p("Düşen ruh küpü miktarına. Ejderha etkinliğinde düşen 50 ruh küpü de çarpanla artar.")))
    return b


@page("magazalar", "Mağazalar",
      "Eşya mağazası, Ruh Küpü Mağazası, AFK Marketi ve Farm Marketi. Neyi nereden alıp satacağın.")
def _():
    b = lead("`/menu` içindeki **Mağaza** ya da `/shop` üç mağazayı listeler: **Shard Mağazası** (eşya mağazası), **Ruh Küpü Mağazası** ve **AFK Marketi**. **Farm Marketi** ayrıdır, `/farm` ile açılır.")
    b += sec("Eşya mağazası", p("Sekiz kategoriden oluşur. Fiyatlar **Shard** iledir. Tabloda her kategoride kaç ürünün **alınabildiği** ve kaç ürünün **satılabildiği** yazar.") + table(["Kategori", "Ürün", "Alınabilir", "Satılabilir"], [
        ["Bloklar", "32", "32", "3"],
        ["Bloklar 2", "13", "13", "—"],
        ["Çiftçilik", "30", "26", "16"],
        ["Çiçekler", "25", "25", "—"],
        ["Madenler", "25", "10", "25"],
        ["Yaratık düşürmeleri", "32", "—", "32"],
        ["Müzik", "16", "16", "—"],
        ["Diğer", "35", "35", "—"],
    ], num=(1, 2, 3)))
    b += callout("info", "Fiyatlar sabit değil", "Satılabilen ürünlerin fiyatları arz ve talebe göre değişir. Ürün açıklamasında fiyatın yanında **▲ / ▼** ok ve yüzde değişim görünür. Ayrıntı: [Piyasa](../piyasa/).")
    b += callout("tip", "Shard kazanmanın kolay yolu", "Madenlerden kazdığını ve yaratık düşürmelerini **Madenler** ve **Yaratık düşürmeleri** kategorilerine satarak Shard kazanırsın.")
    b += sec("Ruh Küpü Mağazası", p("Ruh küpüyle harcama yapılan mağazadır. Minionlar ve spawnerlar burada satılır.") + table(["Ürün", "Ne yapar", "Bedel"], [
        ["Collector Minion", "Çevresindeki bütün eşyaları toplar", "3.000"],
        ["Farmer Minion", "Yakındaki ekinleri hasat eder ve yeniden eker", "3.000"],
        ["Fisher Minion", "Balık tutar", "3.000"],
        ["Lumberjack Minion", "Ağaçları hızlıca keser", "3.000"],
        ["Miner Minion", "Yakındaki blokları kazar", "3.000"],
        ["Slayer Minion", "Çevresindeki yaratıkları öldürür", "3.000"],
        ["Zombie Spawner", "", "5.000"],
        ["Skeleton Spawner", "", "5.000"],
        ["Blaze Spawner", "", "7.000"],
        ["Enderman Spawner", "", "7.000"],
    ], num=(2,), caption="Ruh küpü ile"), anchor="ruh-kupu-magazasi")
    b += p("Minionlar ve spawnerlar hakkında: [Minionlar ve Spawnerlar](../minionlar-spawnerlar/).")
    b += sec("AFK Marketi", p("AFK sunucusunda kazandığın **Ay Jetonu** ile alışveriş yapılır. `/afkmarket` ya da `/shop` ile açılır. Ürünler ve fiyatlar: [AFK Sistemi](../afk/#afk-marketi)."), anchor="afk-marketi")
    b += sec("Farm Marketi", p("Çiftlik bölgesinde düşen **farm coinleriyle** çiftlik ürünleri ve ödüller alınır. `/farm` ile açılır; Çiftlik ve Ödüller olmak üzere iki sekmesi vardır. Ürünler ve fiyatlar: [Çiftlik Bölgesi](../cift-bolgesi/#farm-marketi)."), anchor="farm-marketi")
    # ZENGIN:magazalar
    b += sec("Hangi mağaza", table(["Amacın", "Mağaza", "Komut"], [
        ["Eşya almak, maden ve düşürme satmak", "Shard Mağazası", "/shop"],
        ["Minion ve spawner", "Ruh Küpü Mağazası", "/shop"],
        ["AFK ile kazandığını harcamak", "AFK Marketi", "/afkmarket"],
        ["Çiftlik ürünleri", "Farm Marketi", "/farm"],
    ]))
    b += sec("Sık sorulanlar", details("Alış neden satıştan pahalı?", p("Alış fiyatı her zaman satış fiyatının biraz üstündedir; al-sat ile Shard kazanılmaz.")) +
             details("Fiyatlar neden değişiyor?", p("Satılabilen ürünlerin fiyatı arz ve talebe göre oynar; bkz. Piyasa sayfası.")))
    return b


@page("piyasa", "Piyasa ve Dinamik Fiyatlar",
      "Mağaza fiyatları arz ve talebe göre değişir: nasıl çalıştığı ve /piyasa menüsü.")
def _():
    b = lead("Satılabilen ürünlerin fiyatı sabit değildir. Bir ürün çok satılırsa fiyatı **düşer**, çok satın alınırsa **yükselir**. Anlık fiyatları `/piyasa` menüsünden görürsün.")
    b += sec("Nasıl çalışır", ul([
        "Her ürünün bir **taban fiyatı** vardır. Anlık fiyat taban fiyatın **%50'si ile %150'si** arasında oynar.",
        "Oyuncular bir ürünü **mağazaya** ya da **çiftçilerinden** sattıkça fiyatı düşer; mağazadan aldıkça yükselir. Ucuz ürünler daha büyük hacimde işlem gördüğü için tek satışla az oynar.",
        "İşlem olmazsa fiyat zamanla taban fiyatına geri döner (yaklaşık **6 saatte** farkın yarısı kapanır).",
        "Alış fiyatı her zaman satış fiyatının biraz üstündedir; al-sat ile bedava Shard kazanılamaz.",
        "`/sell` ya da `/sat` ile açılan **satış menüsü** de aynı anlık fiyatları kullanır: eşyalarını menüye koyup menüyü kapatınca satılırlar ve fiyatı etkilerler.",
        "**Spawnerlarda** biriken eşyaların satışı da piyasaya bağlıdır: spawner fiyatları, ürünün anlık piyasa durumuna göre **%50 ile %150** arasında oynar ve spawnerdan satış yapmak ürünün fiyatını düşürür.",
        "[Mağazalar](../magazalar/) ve [Çiftçi](../ciftci/) aynı anlık fiyatları kullanır. Çiftçide tek ürün satışı, otomatik satış ve **hepsini sat** da fiyatı etkiler.",
    ]))
    b += sec("/piyasa menüsü", p("`/piyasa` (kısa adı `/fiyatlar`) bütün ürünleri anlık fiyatlarıyla listeler. Menü açıkken fiyatlar **kendiliğinden yenilenir**.") + table(["Bölüm", "Ne yapar"], [
        ["Ürün", "Satış ve alış fiyatı, ▲ / ▼ değişim yüzdesi ve taban fiyat."],
        ["A-Z sekmesi", "Ürünleri ada göre sıralar."],
        ["▲ sekmesi", "En çok yükselenleri başa alır."],
        ["▼ sekmesi", "En çok düşenleri başa alır."],
        ["? sekmesi", "Piyasanın nasıl çalıştığını özetler."],
        ["Oklar", "Sayfalar arasında gezinir."],
    ]))
    b += callout("tip", "Ne zaman satmalı?", "Fiyatı **▲** olan ürünü sat, **▼** olanı bekle. Düşmüş bir ürün birkaç saat içinde kendiliğinden taban fiyatına toparlanır. Tek seferde çok büyük miktarı satmak fiyatı bir anda taban fiyatın yarısına kadar indirebilir.")
    # ZENGIN:piyasa
    b += sec("Örnek", p("Taban fiyatı 100 Shard olan bir ürün 50 ile 150 Shard arasında oynar. Çok satarsan 70'e düşebilir; fiyat zamanla (yaklaşık 6 saatte farkın yarısı) tabana döner. Bu yüzden büyük bir stoku bir seferde değil, parça parça satmak daha iyi sonuç verir."))
    b += sec("Sık sorulanlar", details("Al-sat yaparak Shard kazanabilir miyim?", p("Hayır. Alış fiyatı her zaman satış fiyatının biraz üstündedir.")) +
             details("Fiyatları nereden görürüm?", p("`/piyasa` ya da `/fiyatlar`; menü açıkken fiyatlar kendiliğinden yenilenir.")) +
             details("Çiftçi satışı fiyatı etkiler mi?", p("Evet. Mağazalar ve Çiftçi aynı anlık fiyatları kullanır.")))
    return b


@page("acik-artirma-takas", "Açık Artırma ve Takas",
      "Eşyalarını oyunculara sat (açık artırma) ya da bir oyuncuyla doğrudan takas et.")
def _():
    b = lead("İki yol var: herkese açık **açık artırma** ya da karşılıklı güvenli **takas**.")
    b += sec("Açık artırma", p("`/ah` (takma adlar: `/pa`, `/auctionhouse`, `/pauction`) ile açık artırma menüsünü açarsın.") + table(["Komut", "Ne yapar"], [
        ["`/ah`", "Menüyü açar, ilanlara göz atarsın."],
        ["`/ah sell <fiyat> [para birimi] [adet]`", "Elindeki eşyayı satışa koyar."],
        ["`/ah bid <fiyat> [adet]`", "Teklif verir."],
        ["`/ah search <arama>`", "İlanlarda arar."],
    ]) + callout("note", "Slot sınırı", "Aynı anda koyabileceğin ilan sayısı rütbene bağlıdır: rütbesiz **2**, VIP **4**, MVIP **6**, PVIP **8**. [Liman rütbesi](../liman/) Elmas I ve üstü **5** ilan verir (hangisi büyükse o geçerli). Ayrıntı: [Rütbeler](../rutbeler/)."))
    b += sec("Takas", p("`/trade <oyuncu>` ya da karşı oyuncuya **Shift + sağ tık** ile takas isteği gönderirsin.") + kv([
        ("İstek süresi", "**60 saniye** içinde kabul edilmezse düşer."),
        ("Mesafe", "İki oyuncu en fazla **10 blok** uzakta olmalı."),
        ("Onay", "Onaya bastıktan sonra **5 saniye** beklenir; takas bu süreden sonra tamamlanır."),
        ("Envanter", "Envanteri dolu olan oyuncu takasa daha fazla eşya ekleyemez."),
        ("Para birimleri", "Takasa **Shard** ve **Kırmızı Shard** da ekleyebilirsin."),
    ]))
    # ZENGIN:acik-artirma-takas
    b += sec("Açık artırmada ilk ilanın", steps([
        ("Eşyayı ele al", "Satmak istediğin eşyayı elinde tut."),
        ("İlanı ver", "`/ah sell <fiyat>` yaz. İstersen para birimini ve adedi de ekle: `/ah sell <fiyat> [para birimi] [adet]`."),
        ("Bekle", "Başka oyuncular `/ah` ile ilanını görür ve teklif verir."),
        ("Slot sınırını bil", "Aynı anda koyabileceğin ilan sayısı rütbene bağlıdır: rütbesiz 2, VIP 4, MVIP 6, PVIP 8."),
    ]))
    b += sec("Takas nasıl yapılır", steps([
        ("İstek gönder", "`/trade <oyuncu>` yaz ya da karşındakine Shift + sağ tık yap."),
        ("Kabul et", "Karşı oyuncu 60 saniye içinde kabul etmezse istek düşer."),
        ("Eşyaları ekle", "Yakında olmalısınız (en fazla 10 blok). Shard ve Kırmızı Shard da ekleyebilirsin."),
        ("Onayla", "İki taraf onaylayınca 5 saniye beklenir; sonra takas tamamlanır."),
    ]))
    b += sec("Hangisini seç", table(["", "Açık artırma", "Takas"], [
        ["Kiminle", "Herkese açık", "Seçtiğin tek oyuncu"], ["Fiyat", "Sen belirlersin, teklif gelir", "Karşılıklı eşya ve para"],
        ["Ne zaman", "Alıcı sonra gelebilir", "İki oyuncu da aynı anda yanda olmalı"],
    ]))
    b += sec("Sık sorulanlar", details("Takas güvenli mi?", p("Evet. İki taraf da onay verince tamamlanır; onaydan sonra 5 saniyelik bekleme vardır.")) +
             details("İlan slotum doluysa?", p("Mevcut ilanlarından biri bitmeden yenisini koyamazsın. Liman rütben Elmas I ve üstüyse 5 ilan verebilirsin, hangisi büyükse o geçerli.")) +
             details("Hangi komutlar aynı işi yapar?", p("`/ah` yerine `/pa`, `/auctionhouse` ya da `/pauction` yazabilirsin.")))
    return b
