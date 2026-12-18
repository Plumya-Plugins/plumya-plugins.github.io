from lib import *

PAGES = []


def page(slug, title, desc):
    def deco(fn):
        PAGES.append({"slug": slug, "title": title, "desc": desc, "body": fn()})
        return fn
    return deco


@page("etkinlik-takvimi", "Etkinlik Takvimi",
      "Tüm etkinliklerin gün ve saatleri, spawn panosu, /takvim menüsü ve Ada Etkinliği.")
def _():
    b = lead("Sıradaki etkinliği ve ne kadar kaldığını **spawn'daki Etkinlik Takvimi panosundan** ya da `/takvim` komutuyla görürsün.")
    b += sec("Pano ve menü", kv([
        ("Spawn panosu", "Sıradaki etkinliği, canlı geri sayımı ve ondan sonraki etkinlikleri gösterir. Tıklayınca menü açılır."),
        ("Menü", "`/takvim` yaz. Bir etkinliğin simgesine tıklarsan komutu çalışır; alttaki sırada 7 günlük program vardır."),
    ]))
    b += sec("Program", table(["Etkinlik", "Zaman (GMT+3)", "Komut"], [
        ["[Meteor](../meteor/)", "Pazartesi ve Perşembe 21:00", "`/spawn`"],
        ["[Ejderha](../ejderha/)", "Salı ve Cuma 20:00", "`/dragon join`"],
        ["Ada Etkinliği", "Çarşamba ve Cumartesi 18:00", "`/adaetkinlik katil`"],
        ["[Mezat](../mezat/)", "Cumartesi 21:00", "`/mezat`"],
        ["[Piyango](../piyango/)", "Pazar 21:00", "`/piyango`"],
        ["[Altın Tavşan](../altin-tavsan/)", "Haftada bir, 19:00–23:00 arası sürpriz saat", "`/tavsan`"],
    ]))
    b += sec("Ada Etkinliği", p("Arenaya ışınlanır, sandıklardaki eşyalarla hayatta kalmaya çalışırsın.") + kv([
        ("Katılım", "Katılım açıkken `/adaetkinlik katil` yaz. Katılım 5 dakika açık kalır."),
        ("Kişi sayısı", "En az 2, en fazla 5 oyuncu. Sunucuda 3 kişiden az oyuncu varsa o saatteki etkinlik atlanır."),
        ("Süre", "Katılım tamamlanınca 5 dakikalık geri sayım, ardından arenada 5 dakika."),
    ]))
    b += callout("note", None, "Saatler yöneticiler tarafından değiştirilebilir; güncel program için `/takvim` yaz.")
    # ZENGIN:etkinlik-takvimi
    b += sec("Haftalık özet", table(["Gün", "Etkinlik"], [
        ["Pazartesi", "Meteor 21:00"], ["Salı", "Ejderha 20:00"], ["Çarşamba", "Ada Etkinliği 18:00"], ["Perşembe", "Meteor 21:00"],
        ["Cuma", "Ejderha 20:00"], ["Cumartesi", "Ada Etkinliği 18:00 · Mezat 21:00"], ["Pazar", "Piyango 21:00"],
    ]) + p("Altın Tavşan haftada bir, 19:00 ile 23:00 arasında sürpriz bir saatte başlar. Saatler Türkiye saatidir."))
    b += sec("Nasıl katılırsın", steps([
        ("Panoya bak", "Spawn'daki Etkinlik Takvimi panosu sıradaki etkinliği ve geri sayımı gösterir."),
        ("Menüyü aç", "`/takvim` yaz. Bir etkinliğin simgesine tıklarsan ilgili komut çalışır."),
        ("Zamanında gel", "Etkinlik başlamadan duyuru gelir. Katılım gerektirenlerde (Ada Etkinliği) komutla katıl."),
    ]))
    b += sec("Sık sorulanlar", details("Ada Etkinliği iptal olur mu?", p("Evet. Sunucuda 3 kişiden az oyuncu varsa o saatteki etkinlik atlanır.")) +
             details("Saatler değişir mi?", p("Yöneticiler saatleri değiştirebilir. Güncel program için her zaman `/takvim` yaz.")) +
             details("Ada Etkinliğine kaç kişi katılır?", p("En az 2, en fazla 5 oyuncu. Katılım 5 dakika açık kalır, ardından 5 dakikalık geri sayım ve arenada 5 dakika oynanır.")))
    return b


@page("meteor", "Meteor Yağmuru",
      "Haftada iki kez spawn bölgesine düşen meteor: saatler, uyarılar ve ödül havuzu.")
def _():
    b = lead("Haftada iki kez spawn çevresine **meteor** düşer. Meteoru bulup topla, rastgele bir ödül kazan.")
    b += stats([("Pzt + Per", "Gün"), ("21:00", "Saat (GMT+3)"), ("5 dk", "Yerde kalma")])
    b += sec("Uyarılar", p("Meteor düşmeden önce sunucuya geri sayım duyurusu gelir: **5 dakika**, **1 dakika**, **30 saniye** ve **10 saniye** kala."))
    b += sec("Nasıl işler", steps([
        ("Geri sayımı bekle", "Duyuru gelince spawn alanına git (`/spawn`)."),
        ("Meteor düşer", "Gökten alevli bir blok iner, yere çarpınca patlar ve yanar. Düştüğü yerler spawn çevresindeki sabit noktalardır."),
        ("Meteoru bul ve topla", "Meteor yaklaşık **5 dakika** sonra kaybolur. Süre dolmadan ulaşıp ödülünü al."),
    ]))
    b += sec("Ödül havuzu", p("Sekiz ödülün hepsi **eşit şansa** sahiptir:") + table(["Ödül", "Miktar"], [
        ["Shard", "1.000"],
        ["Shard", "500"],
        ["Shard", "100"],
        ["Altın elma", "—"],
        ["Yiyecek paketi", "—"],
        ["Tecrübe", "50"],
        ["Tecrübe", "150"],
        ["Tecrübe", "350"],
    ]))
    b += callout("tip", None, "Meteor günü ve saati sabit olduğu için önceden spawn'a gelip beklemek avantaj sağlar.")
    # ZENGIN:meteor
    b += sec("Zaman çizelgesi", table(["Ne zaman", "Ne olur"], [
        ["Düşmeden 5 dakika önce", "İlk geri sayım duyurusu"], ["1 dakika önce", "İkinci duyuru"], ["30 saniye önce", "Üçüncü duyuru"],
        ["10 saniye önce", "Son duyuru"], ["Meteor düşer", "Gökten iner, patlar, yanar"], ["Düştükten yaklaşık 5 dakika sonra", "Meteor kaybolur; ödül alma süresi biter"],
    ]))
    b += sec("Ortalama ödül", p("Sekiz ödülün her biri **%12,5** şansla çıkar. Yalnızca Shard ödüllerine bakarsan (1.000, 500 ve 100) bir meteordan ortalama **200 Shard** beklersin: (1.000 + 500 + 100) ÷ 8. Tecrübe ödülleri ortalama 69 XP, altın elma ve yiyecek paketi de ayrıca çıkar.") +
             table(["Ödül türü", "Çıkma şansı"], [["Shard (3 farklı miktar)", "%37,5"], ["Tecrübe (3 farklı miktar)", "%37,5"], ["Altın elma", "%12,5"], ["Yiyecek paketi", "%12,5"]], num=(1,)))
    b += sec("Sık sorulanlar", details("Meteor nereye düşer?", p("Spawn çevresindeki sabit noktalara. Geri sayım duyurusu gelince `/spawn` ile gel, düşen yeri görürsün.")) +
             details("Geç kalırsam?", p("Meteor yerde yaklaşık 5 dakika durur. Süre dolarsa ödül alamazsın.")) +
             details("Birden çok oyuncu aynı meteoru alabilir mi?", p("Sayfadaki bilgiye göre meteoru bulan ve toplayan ödül alır. Kalabalık yerde önce ulaşan avantajlıdır, bu yüzden önceden spawn'da beklemek işe yarar.")))
    return b


@page("ejderha", "Ejderha Etkinliği",
      "Haftada iki kez yapılan ejderha savaşı: saatler, katılım, sıralama ödülleri.")
def _():
    b = lead("Haftada iki kez **Ender Ejderhası** etkinliği başlar. Ejderhaya en çok hasarı verenler sıralamaya girer; etkinliğin sonunda herkes ödül alır.")
    b += stats([("Sal + Cum", "Gün"), ("20:00", "Saat"), ("15 dk", "Süre")])
    b += p("Saat **GMT+3**'e göredir. Etkinlik başlamadan önce sohbette ve ekranda duyuru yapılır.")
    b += sec("Katılım", kv([
        ("Komut", "Etkinlik sürerken `/dragon join` yaz."),
        ("Giriş ücreti", "**1.000 Shard**. Etkinlikten çıkıp tekrar girersen ücret yeniden alınır."),
        ("Ayrılma", "`/dragon leave` ile etkinlikten çıkarsın. Sunucudan çıkıp geri girersen etkinliğe otomatik dönersin ve hasar istatistiklerin korunur."),
    ]))
    b += sec("Ödüller", table(["Sonuç", "Ödül"], [
        ["1. sıra", "50.000 Shard, 15 Kırmızı Shard, 25 Ruh Küpü, 1 Meyve PlumKasa anahtarı"],
        ["2. sıra", "30.000 Shard, 10 Kırmızı Shard, 15 Ruh Küpü, 1 Çiçek PlumKasa anahtarı"],
        ["3. sıra", "20.000 Shard, 5 Kırmızı Shard, 10 Ruh Küpü, 1 Tomurcuk PlumKasa anahtarı"],
        ["Katılan diğer herkes", "5.000 Shard, 2 Kırmızı Shard"],
        ["Ejderhaya her son vuruş", "2.500 Shard"],
        ["Ejderhayı öldüren son vuruş", "10.000 Shard, 1 Tomurcuk PlumKasa anahtarı"],
    ]))
    b += callout("note", "Ruh küpü", "Ender Ejderhası öldüğünde ayrıca **50 ruh küpü** düşer (%100 şans). Rütbe çarpanın bunu artırır. [Ruh Küpü](../ruh-kupu/)")
    b += callout("tip", None, "Katılan herkes ödül aldığı için, sıralamada olmasan da etkinliğe girip hasar vermen giriş ücretinden kârlıdır.")
    # ZENGIN:ejderha
    b += sec("Etkinliğe katılma adımları", steps([
        ("Zamanı bekle", "Salı ve Cuma 20:00'de başlar. Öncesinde sohbette ve ekranda duyuru çıkar."),
        ("Katıl", "Etkinlik sürerken `/dragon join` yaz. 1.000 Shard giriş ücretin alınır."),
        ("Hasar ver", "Ejderhaya en çok hasarı verenler sıralamaya girer. Süre 15 dakikadır."),
        ("Ödülünü al", "Etkinlik bitince ödüller otomatik verilir."),
    ]))
    b += sec("Kâr hesabı", p("Giriş ücreti 1.000 Shard, katılan herkesin ödülü en az 5.000 Shard ve 2 Kırmızı Shard'dır. Yani sıralamaya girmesen bile kâr edersin."))
    b += sec("Sık sorulanlar", details("Bağlantım koparsa ne olur?", p("Sunucudan çıkıp geri girersen etkinliğe otomatik dönersin ve hasar istatistiklerin korunur.")) +
             details("Etkinlikten çıkıp tekrar girersem?", p("`/dragon leave` ile çıkarsan tekrar girişte ücret yeniden alınır.")) +
             details("Son vuruş neden önemli?", p("Ejderhayı öldüren son vuruş 10.000 Shard ve 1 Tomurcuk PlumKasa anahtarı verir. Ejderhaya yaptığın her son vuruş da 2.500 Shard kazandırır.")))
    return b


@page("piyango", "Haftalık Piyango",
      "Her Pazar 21:00'de çekilen piyango: bilet fiyatı, limit, ikramiye ve iade kuralı.")
def _():
    b = lead("Her hafta bilet alırsın, **Pazar 21:00**'de bir bilet kazanır. Kazanan, o haftaki toplam bilet gelirinin **%80'ini** alır. `/piyango` ile durumu görür, tıklanabilir düğmelerle bilet alırsın.")
    b += stats([("5.000 Shard", "Bilet fiyatı"), ("300", "Haftalık bilet sınırı"), ("%80", "Kazanana giden pay"), ("Pazar 21:00", "Çekiliş")])
    b += sec("Nasıl oynanır", steps([
        ("Durumu gör", "`/piyango` büyük ikramiyeyi, satılan bilet sayısını, kendi biletini ve şansını (%) gösterir."),
        ("Bilet al", "`/piyango al <adet>` yaz ya da sohbetteki **[1 Bilet]** / **[10 Bilet]** / **[Adet Yaz]** düğmelerini kullan."),
        ("Çekilişi bekle", "Pazar 21:00'de bir bilet çekilir. Ne kadar çok biletin olursa kazanma şansın o oranda artar."),
    ]))
    b += sec("Kurallar", kv([
        ("Bilet sınırı", "Bir hafta içinde oyuncu başı en fazla **300** bilet. Kalan hakkın alım mesajında görünür."),
        ("İkramiye", "Satılan bilet sayısı × 5.000 Shard'ın **%80'i**. Kalan pay oyundan silinir."),
        ("Yetersiz katılım", "Haftada **en az 2 farklı oyuncu** bilet almazsa çekiliş yapılmaz ve herkesin parası **iade edilir**."),
        ("Hatırlatma", "Çekilişe 1 gün, 1 saat, 10 dakika ve 1 dakika kala duyuru gelir."),
        ("Geçen hafta", "`/piyango` ekranında geçen haftanın kazananı ve aldığı ikramiye yazar."),
    ]))
    b += callout("tip", "Örnek", "Hafta boyunca toplam 1.000 bilet satıldıysa havuz **5.000.000 Shard** olur ve kazanan **4.000.000 Shard** alır.")
    # ZENGIN:piyango
    b += sec("İhtimaller ve beklenti", p("Şansın, senin biletlerinin toplam biletlere oranıdır.") + table(["Senin biletin", "Toplam bilet", "Şansın"], [
        ["1", "100", "%1"], ["10", "100", "%10"], ["50", "500", "%10"], ["300 (üst sınır)", "1.000", "%30"],
    ]) + p("Ödül, satılan bilet sayısı × 5.000 Shard'ın %80'idir. 300 bilet almak 1.500.000 Shard'a mal olur; ödülün bundan büyük olması için havuzun yeterince dolması gerekir."))
    b += sec("Sık sorulanlar", details("Çekiliş yapılmazsa param ne olur?", p("Haftada en az 2 farklı oyuncu bilet almazsa çekiliş yapılmaz ve herkesin parası iade edilir.")) +
             details("Kaç bilet alabilirim?", p("Bir hafta içinde en fazla 300. Kalan hakkın alım mesajında görünür.")) +
             details("Sonucu nasıl görürüm?", p("`/piyango` ekranında geçen haftanın kazananı ve ikramiyesi yazar.")))
    return b


@page("mezat", "Kapalı Kutu Mezatı",
      "Haftada bir, içinde ne olduğu bilinmeyen kutuların açık artırması: kurallar ve ödül sınıfları.")
def _():
    b = lead("Spawn'da haftada bir **kapalı kutular** açık artırmaya çıkar. Kutunun içinde ne olduğunu kimse bilmez, yalnızca bir **ağırlık ipucu** (Hafif, Orta, Ağır) verilir. En yüksek teklifi veren kutuyu alır ve kutu herkesin önünde açılır.")
    b += stats([("Cumartesi", "Gün"), ("21:00", "Saat"), ("3", "Kutu"), ("50.000 Shard", "Açılış teklifi")])
    b += sec("Nasıl katılırsın", steps([
        ("Duyuruyu bekle", "Mezattan 30, 5 ve 1 dakika önce sohbete duyuru gelir. Mezat için sunucuda en az 2 oyuncu çevrimiçi olmalı."),
        ("Teklif ver", "`/mezat <tutar>` yaz. Tutarı `75000`, `120k` ya da `1.5m` diye yazabilirsin. Sohbetteki **[+%10]**, **[+%25]** düğmeleri de çalışır."),
        ("Geçilirsen", "Biri seni geçerse paran **hemen iade** edilir. İstersen tekrar teklif verirsin."),
        ("Kazanırsan", "Teklifin oyundan silinir ve kutu spawn'da herkesin önünde açılır, ödülün sana verilir."),
    ]))
    b += sec("Kurallar", kv([
        ("Tur süresi", "Her kutu **60 saniye** sürer. Kutular arasında **12 saniye** ara verilir."),
        ("Son saniye teklifi", "Son **20 saniye** içinde teklif gelirse süre uzar; kimse son saniyede kazanamaz."),
        ("En düşük artış", "Her yeni teklif, mevcut tekliften en az **%5** yüksek olmalı."),
        ("Emanet", "Teklif verdiğin tutar bakiyenden hemen düşer ve geçilirsen geri gelir."),
        ("Bossbar ve hologram", "Kutunun üstündeki hologram ve ekrandaki bossbar en yüksek teklifi, teklif sahibini ve kalan süreyi gösterir."),
        ("Kutu", "Kutu spawn'da havada dönen parlak bir hediye kutusudur. Teklif gelince zıplar, son saniyelerde titrer; satılınca sallanır, kapağı fırlar ve ödül havaya yükselir."),
        ("Satılmayan kutu", "Kimse teklif vermezse kutu yine açılır ve içinden ne çıkacağı herkese gösterilir."),
    ]))
    b += sec("Ödül sınıfları", p("Kutu açılırken önce bir **sınıf** çekilir, sonra o sınıftan bir ödül düşer. İpucundaki “ağırlık” tek başına sınıfı belli etmez.") + table(["Sınıf", "Şans", "Ödüller"], [
        ["Sopa", "%40", "**Mezatın Sopası** (şaka eşya) · 64 Ekmek · 5 Kırmızı Shard · AFK Anahtarı · 32 Demir Külçesi · 2.000 XP"],
        ["Orta", "%40", "2 Tomurcuk PlumKasa Anahtarı · 15 Kırmızı Shard · Farmer Minyon · İnek Spawner · Tavuk Spawner · 16 Elmas"],
        ["İyi", "%17", "2 Çiçek PlumKasa Anahtarı · 5 Zindan Anahtarı · 40 Kırmızı Shard · 2 İnek Spawner · **Blaze Spawner**"],
        ["Efsane", "%3", "2 Meyve PlumKasa Anahtarı + 50 Kırmızı Shard · 120 Kırmızı Shard · **Enderman Spawner** · 2 Blaze Spawner"],
    ], num=(1,)))
    b += callout("warn", "Dikkat", "Ödülün değeri her zaman verdiğin Shard'a eşit olmaz. Sopa çıkabilir. Mezat bir şans oyunudur; yalnızca kaybetmeyi göze aldığın kadarını ver.")
    b += callout("note", None, "Mezatın saatleri ve kutu sayısı yöneticiler tarafından değiştirilebilir; güncel durum için `/mezat` yaz.")
    # ZENGIN:mezat
    b += sec("Teklif stratejisi", ul([
        "Her yeni teklif, mevcut tekliften en az %5 yüksek olmalı; 50.000 açılışta ilk yükseltme en az 52.500 olur.",
        "Son 20 saniyede teklif gelirse süre uzar; son saniye kapmaca yoktur.",
        "Verdiğin tutar bakiyenden hemen düşer; geçilirsen anında iade edilir.",
        "Ağırlık ipucu (Hafif, Orta, Ağır) tek başına ödül sınıfını belli etmez.",
    ]))
    b += sec("Sık sorulanlar", details("Tutarı nasıl yazarım?", p("`/mezat <tutar>`; 75000, 120k ya da 1.5m yazabilirsin. Sohbetteki [+%10] ve [+%25] düğmeleri de çalışır.")) +
             details("Kimse teklif vermezse?", p("Kutu yine açılır ve içinden çıkan herkese gösterilir.")) +
             details("Her kutu ne kadar sürer?", p("60 saniye; kutular arasında 12 saniye ara verilir.")))
    return b


@page("altin-tavsan", "Altın Tavşan Avı",
      "Haftada bir akşam saatlerinde spawn'da çıkan altın tavşan: av araçları, şanslar ve ödüller.")
def _():
    b = lead("Haftada bir, akşam saatlerinde spawn çevresinde **Altın Tavşan** belirir. Kaçar, ışınlanıp kaybolur ve ona zarar verilemez. Av araçlarını Shard ile alır, onu yakalamaya çalışırsın. İlk yakalayan ödülü alır.")
    b += stats([("Haftada bir", "Çıkış"), ("19:00–23:00", "Rastgele saat"), ("5 dk", "Av süresi"), ("50.000 Shard", "Ödül")])
    b += sec("Av araçları", p("`/tavsan` yazınca **Tavşan Avı menüsü** açılır: araca **sol tıklarsan 1**, **sağ tıklarsan 5** tane alırsın. Menünün altındaki kutu tavşanın şu an spawn'da olup olmadığını ve kalan süreyi gösterir; av sürerken tıklarsan spawn'a ışınlanırsın.") + table(["Araç", "Fiyat", "Nasıl kullanılır"], [
        ["**Tavşan Ağı**", "10.000 Shard", "Tavşana **sağ tıkla**, yakalamayı dene."],
        ["**Bal Topu** (5 adetlik paket)", "15.000 Shard", "Fırlat; tavşan yapış yapış olur ve birkaç saniye **yavaşlar**."],
        ["**Havuç Tuzağı**", "25.000 Shard", "Yere kur; tavşanı çeker ve birkaç saniye **tutar**."],
    ], num=(1,)))
    b += sec("Yakalama şansı", table(["Durum", "Şans"], [
        ["Normal", "%40"], ["Bal topuyla yavaşlamış", "%60"], ["Tuzakta", "%85"],
    ], num=(1,)) + p("Ağ boş çıkarsa tavşan başka bir noktaya ışınlanır. Av alanı spawn çevresindeki **25 blokluk** bölgedir."))
    b += sec("Ödül", p("Yakalayan oyuncu **50.000 Shard** ve aşağıdaki ödüllerden **biri**ni alır:") + ul([
        "2 Tavşan Ayağı ve 16 Altın Havuç",
        "32 Havuç ve 16 Ekmek",
        "10.000 Shard",
        "AFK Anahtarı",
        "1.500 XP",
        "25 Ruh Küpü",
        "25.000 Shard",
        "10 Kırmızı Shard",
        "Tomurcuk PlumKasa Anahtarı",
        "İnek Spawner",
    ]))
    b += sec("Kurallar", kv([
        ("Süre", "Tavşan **5 dakika** ortada kalır; kimse yakalayamazsa kaçar."),
        ("Duyuru", "Çıkıştan 5 ve 1 dakika önce sohbete bir ipucu gelir; tavşan çıkınca **[Spawn'a Git]** ve **[Av Araçları]** düğmeleri belirir. Av için sunucuda en az 2 oyuncu çevrimiçi olmalı."),
        ("Zarar verilemez", "Tavşan öldürülemez; ona vurursan ışınlanıp kaçar. Elinde havuç tutmak onu kandırmaz."),
        ("Işınlanma", "Tavşan 12–22 saniyede bir ışınlanıp başka yere geçer. Bu yüzden araçlar işe yarar."),
    ]))
    b += callout("tip", "Strateji", "Önce bal topuyla yavaşlat, sonra ağı kullan. Havuç tuzağı en pahalısı ama şansı en yükseği verir.")
    # ZENGIN:altin-tavsan
    b += sec("Av adımları", steps([
        ("Duyuruyu bekle", "Çıkıştan 5 ve 1 dakika önce sohbete ipucu gelir. Tavşan 19:00-23:00 arası rastgele çıkar."),
        ("Araçları al", "`/tavsan` yaz. Araca sol tıkla 1, sağ tıkla 5 tane alırsın."),
        ("Yavaşlat", "Önce Bal Topu fırlat; tavşanın yakalanma şansı %40'tan %60'a çıkar."),
        ("Yakala", "Tavşan 12-22 saniyede bir ışınlandığı için hızlı ol. Ağla dene ya da Havuç Tuzağı kur (%85)."),
    ]))
    b += sec("Sık sorulanlar", details("Tavşana vurabilir miyim?", p("Hayır. Ona zarar verilemez; vurursan ışınlanıp kaçar.")) +
             details("Av ne kadar sürer?", p("Tavşan 5 dakika ortada kalır; kimse yakalayamazsa kaçar.")) +
             details("Av için kaç oyuncu gerekir?", p("Sunucuda en az 2 oyuncu çevrimiçi olmalı.")))
    return b


@page("para-agaci", "Para Ağacı",
      "Shard ile fidan al, adana dik, her gün sula ve altın meyve hasat et.")
def _():
    b = lead("**Para Ağacı**, Shard ile aldığın bir fidandır. Adana dikersin, **günde bir** sularsın, her sulamada bir aşama büyür. Meyveli aşamaya gelince her sulama ertesi gün **altın meyve** olgunlaştırır ve hasadı **100.000 Shard** öder.")
    b += stats([("250.000 Shard", "Fidan"), ("3", "Ada başına ağaç"), ("100.000 Shard", "Hasat"), ("10", "En fazla hasat")])
    b += sec("Nasıl çalışır", steps([
        ("Fidanı al", "`/agac` menüsünden ya da `/agac al` ile **250.000 Shard**'a satın al."),
        ("Adana dik", "Fidanı **kendi adanda**, bir bloğun üstüne ve başka ağaçlara çok yakın olmayan bir yere dik. Ada başına en fazla **3** ağaç olabilir."),
        ("Her gün sula", "Ağaca **sağ tıkla**. Her gün bir kez sulayabilirsin; her sulama ağacı bir aşama büyütür."),
        ("Hasat et", "Meyveler olgunlaşınca dallarda **altın elmalar** belirir. Ağaca **sağ tıkla**, yaklaşık **100.000 Shard** alırsın (her hasatta ±%15 değişir). Hasat en fazla 10 kez yapılır, sonra ağaç yaşlanıp gider."),
    ]))
    b += sec("Aşamalar ve sulama bedeli", table(["Aşama", "Bu aşamada sulama bedeli"], [
        ["Fidan", "10.000 Shard"], ["Genç Ağaç", "20.000 Shard"], ["Ağaç", "30.000 Shard"], ["Çiçekli Ağaç", "40.000 Shard"], ["Meyveli Ağaç", "50.000 Shard (her sulama)"],
    ], num=(1,)) + p("Meyveli Ağaç aşamasında her sulama ertesi gün olgunlaşacak meyveleri hazırlar. Her hasat **100.000**, her sulama **50.000** Shard'dır."))
    b += sec("Susuz kalırsa", kv([
        ("Atlanan gün", "Sulamayı atlarsan ağaç bir aşama **geri gider**."),
        ("Solma", "Bir gün sulamayı atlayınca ağaç **solar** (yaprakları kurur); soluk ağaçtan hasat yapılamaz. Sulayınca yeniden yeşerir."),
        ("Çürüyen meyve", "Olgunlaşan meyveleri **ertesi gün bitmeden** topla; daha uzun beklersen meyveler çürür."),
        ("Kuruma", "**5 gün** susuz kalırsa ağaç kurur ve yok olur."),
    ]))
    b += sec("Ağacı sökmek", p("Ağaca **Shift + sol tık** yap, 5 saniye içinde bir kez daha yap. Ağaç sökülür ve **Shard geri verilmez**. Ağacı yalnızca dikmiş olan oyuncu ya da ada sahibi söker."))
    b += callout("info", "Ağacın üstündeki yazı", "Ağacın üstünde aşaması, sahibi, bugün sulanıp sulanmadığı, meyvenin durumu ve kaçıncı hasatta olduğu yazar. Girişte olgunlaşan ya da susayan ağaçların sana hatırlatılır.")
    # ZENGIN:para-agaci
    b += sec("Kâr hesabı", p("Fidan 250.000 Shard. Sulama bedeli aşamaya göre 10.000, 20.000, 30.000, 40.000 ve 50.000 Shard'dır; ilk dört aşama toplam 100.000 Shard tutar. Meyveli aşamadan sonra her hasat yaklaşık 100.000 Shard öder, her sulama 50.000 Shard'dır. Yani meyve döneminde bir hasat-sulama turu yaklaşık 50.000 Shard kâr bırakır."))
    b += sec("İpuçları", ul([
        "Her gün sulamayı unutma: bir gün atlarsan ağaç solar, hasat edemezsin.",
        "Olgunlaşan meyveyi ertesi gün bitmeden topla; yoksa çürür.",
        "5 gün susuz kalırsan ağaç tamamen yok olur.",
        "Sökersen Shard geri verilmez.",
    ]))
    b += sec("Sık sorulanlar", details("Aynı adaya kaç ağaç dikebilirim?", p("En fazla 3.")) +
             details("Ağaç kaç kere hasat edilir?", p("En fazla 10 kez; sonra yaşlanıp gider.")) +
             details("Başkasının ağacını sulayabilir miyim?", p("Bu sayfada yazmıyor; ağacı yalnızca dikmiş olan oyuncu ya da ada sahibi söker.")))
    return b


@page("kayrak-tasi", "Kayrak Taşı",
      "Spawn'da duran dev kayaya vur, canını bitir; en çok hasar veren ilk 3 kişi ödül kazanır.")
def _():
    b = lead("Spawn'da **Kayrak Taşı** denen dev kayalar durur. Hepsi birlikte vurur, canı bitince kaya parçalanır ve **en çok hasar veren 3 oyuncu** ödül kazanır. Kaya bir süre sonra **farklı bir renkle** yeniden doğar.")
    b += stats([("3 000", "Kaya canı"), ("İlk 3", "Eşya ödülü"), ("2 dk", "Yeniden doğuş"), ("6", "Kaya çeşidi")])
    b += sec("Nasıl oynanır", steps([
        ("Kayaya yaklaş", "Spawn'daki kayaların yanına git. **6 blok** yakınından vurabilirsin."),
        ("Vur", "Kayaya **sol tıkla** vur. En çok hasarı **kazma** verir; elle vurmak ve diğer aletler çok daha az hasar verir."),
        ("Sıranı izle", "Her vuruşta ekranın altında verdiğin hasar, toplam hasarın ve **sıran** yazar."),
        ("Ödülü kap", "Kaya parçalandığında hasar sıralamasında ilk 3'te olanlar ödül alır, sonuç sohbette duyurulur."),
    ]))
    b += sec("Hasar", table(["Alet", "Vuruş başına hasar"], [
        ["Ahşap kazma", "1"], ["Taş kazma", "1,5"], ["Demir ve altın kazma", "2"], ["Elmas kazma", "3"], ["Netherite kazma", "4"], ["Eli boş / kazma dışı alet", "0,5 ve altı"],
    ], num=(1,)) + p("Her **Verimlilik** seviyesi vuruşa **+0,5** hasar ekler. Vuruşların yaklaşık **%10**'u **kritik** olur ve 1,5 kat vurur. Saniyede en fazla 5 vuruş sayılır."))
    b += sec("Kayanın hâlleri", p("Kayanın üstünde **adı, rengi, canı, can çubuğu** ve o an **en çok hasar veren 3 oyuncu** yazar. Canı **%75, %50 ve %25**'e düşünce kaya çatlar, üst kısımları kopar ve sallanır. Son vuruşta **parçalanır**, parçalar etrafa saçılır.") + table(["Çeşit", "Özellik"], [
        ["Mor, Kızıl ve Buz Kayrak", "Normal can"],
        ["Gül Kayrak", "Biraz daha çok can"],
        ["Zümrüt Kayrak", "Daha çok can"],
        ["**Altın Kayrak** (nadir)", "En çok can"],
    ]))
    b += sec("Ödüller", p("Ödül **para değil, eşyadır**. İlk 3'e girenlere birkaç tur rastgele eşya verilir:") + table(["Sıra", "Çekilen eşya sayısı"], [
        ["**1.**", "5 tur"], ["**2.**", "4 tur"], ["**3.**", "3 tur"],
    ], num=(0,)) + table(["Ödül türü", "Neler çıkar", "Şans"], [
        ["Çer çöp", "Kırık taş, çürük et, kemik, sopa, çakmaktaşı, kömür, ekmek", "Sık"],
        ["Maden", "Kızıltaş, lapis, demir, altın, zümrüt, **elmas**, altın elma", "Orta"],
        ["Kasa anahtarı", "AFK Anahtarı, Tomurcuk, Çiçek, Meyve PlumKasa Anahtarı", "Nadir"],
        ["**Spawner**", "İnek, Tavuk, **Blaze**, **Enderman** Spawner", "Çok nadir"],
    ], num=()) + p("Eşyalar doğrudan envanterine girer; yer yoksa ayağının dibine düşer. Ödül çıktığında **çevrimiçi** olman gerekir. İlk 3'e giremeyenler ödül almaz, ama sonuçta kaçıncı olduklarını görürler."))
    b += callout("tip", "Strateji", "Hasar toplamı sayılır, vuruş sayısı değil: elindeki en iyi kazmayı ve Verimlilik büyüsünü kullan. Altın Kayrak çıkınca canı çok büyüktür; ilk 3'e girmek için en iyi kazmanı kullan.")
    b += callout("note", None, "Kayaların sayısı, canı, ödülleri ve yeniden doğuş süresi yöneticiler tarafından değiştirilebilir.")
    # ZENGIN:kayrak-tasi
    b += sec("Sık sorulanlar", details("Hangi aletle vurmalıyım?", p("En çok hasarı kazma verir: Netherite 4, Elmas 3. Her Verimlilik seviyesi +0,5 hasar ekler.")) +
             details("Ödül para mı?", p("Hayır, eşyadır. İlk 3'e giren rastgele eşya çeker (1. sıra 5 tur, 2. sıra 4, 3. sıra 3).")) +
             details("Ödül çıkarken oyunda olmam gerekir mi?", p("Evet, çevrimiçi olman gerekir.")) +
             details("Kaya yeniden doğar mı?", p("Evet, yaklaşık 2 dakika sonra farklı bir renkte.")))
    return b
