from lib import *

PAGES = []


def page(slug, title, desc):
    def deco(fn):
        PAGES.append({"slug": slug, "title": title, "desc": desc, "body": fn()})
        return fn
    return deco


@page("rutbeler", "Rütbeler",
      "VIP, MVIP ve PVIP rütbeleri: Skyblock, Baron, BoxPvP için tüm avantajların karşılaştırma tablosu.")
def _():
    b = lead("Üç ücretli rütbe vardır. Rütbeler mağaza sitesinden alınır. Skyblock'ta `/rank` ile rütbe panelini de açabilirsin. Rütbesiz başlangıç düzeyi **Tutorial**'dır.")
    b += callout("info", "Rütbe rozetleri", "Rütben sohbette, tab listesinde ve kafanın üstünde renkli bir rozetle görünür. Bakır, Demir, Altın, Elmas ve Zümrüt kademelerinde **I / II** seviyesi rozetin sağındaki koyu bölmede yazar.")
    b += sec("Rütbeleri karşılaştır", p("Hangi rütbede ne var, yan yana gör. **Rütbesiz** sütunu rütbesi olmayan oyuncunun durumudur. Rütbeler birikir: MVIP, VIP'in; PVIP de MVIP'in her şeyini içerir."))
    b += sec("Skyblock", table(["", "Rütbesiz", badge('VIP', 'elite'), badge('MVIP', 'legend'), badge('PVIP', 'lethal')], [
        ["Haftalık kit", "Yok", "`vip` kiti", "`mvip` kiti", "`pvip` kiti"],
        ["Açık artırma ilan slotu", "2", "4", "6", "8"],
        ["Açık artırma ilan süresi", "48 saat", "60 saat", "72 saat", "96 saat"],
        ["Açık artırma ilan ücreti", "500", "450", "400", "300"],
        ["Ruh küpü çarpanı", "x1", "x2", "x3", "x4"],
        ["Aynı anda meslek", "1", "2", "3", "4"],
        ["Ev sayısı", "3", "5", "7", "10"],
        ["Minion limiti", "5", "8", "12", "16"],
        ["Uçuş hızı", "Yok", "Hız 2", "Hız 3", "Hız 3"],
        ["Süresiz uçuş", "Yok", "Yok", "Yok", "Var"],
        ["Her yerde uçuş", "Yok", "Yok", "Yok", "Var"],
        ["Uçuş efekti", "Yok", "4 efekt", "8 efekt", "11 efektin hepsi"],
        ["Ağaç kesici", "Yok", "Yok", "Var", "Var"],
        ["Kozmetik", "Yok", "Ay Tüyü", "+ Altın Hale", "+ Taç, Evcil, Gece Kristali"],
        ["`/workbench` ve `/feed` (`/feed` 5 dk beklemeli)", "Yok", "Var", "Var", "Var"],
        ["`/anvil` ve `/heal` (`/heal` 10 dk beklemeli)", "Yok", "Yok", "Var", "Var"],
        ["`/ec` (ender sandığı)", "Yok", "Yok", "Yok", "Var"],
        ["VIP Davet reklam şablonu", "Yok", "Var", "Var", "Var"],
    ], caption="Skyblock avantajları"))
    b += sec("Cevher Baronu", table(["", "Rütbesiz", badge('VIP', 'elite'), badge('MVIP', 'legend'), badge('PVIP', 'lethal')], [
        ["Çevrimdışı kazım", "Yok", "Var", "Var", "Var"],
        ["`/kozmetikanahtar`: Gardırop Sandığı anahtarı", "Yok", "14 günde bir", "14 günde bir", "14 günde bir"],
    ], caption="Cevher Baronu avantajları"))
    b += sec("BoxPvP", table(["", "Rütbesiz", badge('VIP', 'elite'), badge('MVIP', 'legend'), badge('PVIP', 'lethal')], [
        ["Rütbe kiti", "Üye kiti", "`vip` kiti", "`mvip` kiti", "`pvip` kiti"],
        ["Kit bekleme süresi", "1 saat (üye kiti)", "24 saat", "20 saat", "12 saat"],
        ["Kit eşya onarımı", "Yok", "1", "1", "2"],
        ["`/ec` (ender sandığı)", "Yok", "Var", "Var", "Var"],
    ], caption="BoxPvP avantajları"))
    b += sec("Her sunucuda", table(["", "Rütbesiz", badge('VIP', 'elite'), badge('MVIP', 'legend'), badge('PVIP', 'lethal')], [
        ["Rütbe rozeti (sohbet, tab, kafanın üstü)", "Yok", "Var", "Var", "Var"],
        ["Mesaj rengi (`/sohbetrenk`)", "Yok", "6 renk", "12 renk", "18 renk (6'sı gradyan)"],
    ], caption="Skyblock, Baron, BoxPvP ve lobide ortak avantajlar") + p("`/sohbetrenk` menüsünde renkler rütbeye göre sıralıdır. Kilitli renklerin üstünde hangi rütbe gerektiği yazar."))
    b += sec("Avantajlar", cards([
        ("Haftalık kit", "Rütbene özel kit 7 günde bir alınır. [Kitler](../kitler/)", None, "Kit"),
        ("Daha çok ilan", "Açık artırmada aynı anda 4, 6 ya da 8 ilan. [Açık Artırma](../acik-artirma-takas/)", None, "Ekonomi"),
        ("Ruh küpü hızlanması", "Yaratıklardan düşen ruh küpü 2 – 4 kat. [Ruh Küpü](../ruh-kupu/)", None, "Ekonomi"),
    ], cols=3))
    b += callout("tip", "Liman rütbeleri", "Oynayarak kazanılan Bakır, Demir, Altın, Elmas ve Zümrüt kademeleri [Liman](../liman/) sayfasındadır.")
    b += callout("note", None, "Rütbe alımı için mağaza sitesine bak. Bu sayfa avantajları listeler, fiyat içermez.")
    # ZENGIN:rutbeler
    b += sec("Rakamlarla karşılaştırma", p("Aşağıdaki örnekler tabloyu somutlaştırır. Ruh küpü çarpanı, düşen miktara uygulanır. İskelet gibi %20 şansla 1 ruh küpü düşüren bir yaratıkta 100 öldürmede ortalama düşüş şöyledir:") + table(["Rütbe", "Çarpan", "100 iskelette ortalama ruh küpü"], [
        ["Rütbesiz (Tutorial)", "x1", "20"], ["VIP", "x2", "40"], ["MVIP", "x3", "60"], ["PVIP", "x4", "80"],
    ], num=(1, 2)) + p("Rütbeyle gelen aynı anda meslek sayısı ve açık artırma ilan slotu da artar. Kit, haftada bir alınabilen rütbeye özel eşya paketidir."))
    b += sec("Hangi rütbe kime uygun", ul([
        "**VIP:** Kit, 4 ilan, x2 ruh küpü ve 2 meslek isteyen yeni oyuncular için.",
        "**MVIP:** Çok meslek (3) ve daha çok ilan (6) isteyen orta seviye oyuncular için.",
        "**PVIP:** Her avantajın en yükseği; 8 ilan, x4 ruh küpü ve 4 meslek.",
    ]))
    b += sec("Sık sorulanlar", details("Rütbeler kalıcı mı?", p("Bu sayfa süre bilgisi vermez. Süre ve fiyat için mağaza sitesine bak.")) +
             details("Rütbesiz oynayabilir miyim?", p("Evet. Rütbesiz başlangıç düzeyi **Tutorial**'dır. Tüm oyun içeriği oynanabilir; rütbe yalnızca ek avantaj verir.")) +
             details("Oynayarak rütbe kazanılır mı?", p("Ücretli VIP, MVIP, PVIP için hayır. Ama [Liman](../liman/) sayfasındaki Bakır'dan Zümrüt'e kadar kademeleri oynayarak kazanırsın.")))
    return b


@page("liman", "Liman",
      "Skyport: kendi limanında üret, sat, limanı büyüt ve liman rütbeleri kazan.")
def _():
    b = lead("Her oyuncunun kendi **limanı** vardır. Ham maddeyi işlersin, müşterilere **Akçe** karşılığı satarsın, limanı büyütürsün.")
    b += sec("Gidiş ve dönüş", kv([
        ("Gidiş", "Adandaki [ada gemisine](../ada/) sağ tıkla. `/liman` ışınlamaz; limandayken işletme menüsünü açar."),
        ("Adaya dönüş", "Limandaki **Ada Kaptanı**."),
        ("Ortak kasaba", "Limandaki **Kayıkçı** tekneyle götürür (liman seviyesi 2)."),
    ]))
    b += sec("Başlangıç", p("**Muhtar** ile konuş; eğitim seni buğday → un → ekmek → ilk satış → Kâhya adımlarından geçirir. Kâhya üretimi senin yerine yapar."))
    b += sec("Üretim yolları", table(["Yol", "Açılış (liman seviyesi)", "İstasyonlar"], [
        ["Ekmek", "1", "Değirmen Taşı → Taş Fırın"],
        ["Balık", "2", "Tuzlama Kazanı → Füme Ocağı"],
        ["Kereste", "3", "Hızar → Marangoz Tezgâhı"],
        ["Demir", "4", "Madenci → Demirci"],
    ]) + p("İstasyonlar 3 × 3 büyüklüğündedir ve üretim sırasında çalışırken görünür. Tıkla: menü. Çömelip tıkla: elle üretim."))
    b += sec("Komutlar", table(["Komut", "Ne yapar"], [
        ["`/liman`", "İşletme menüsü."], ["`/liman ambar`", "Depo."], ["`/liman kahya`", "Kâhya."],
        ["`/liman proje`", "Liman geliştirme projesi."], ["`/liman siparis`", "Siparişler."],
        ["`/liman sefer`", "Liman rütbesi ve Yeni Sefer."], ["`/liman kit`", "Haftalık liman kiti."],
    ]))
    b += sec("Yeni Sefer ve liman rütbeleri", p("Limanı **fulleyince** (liman seviyesi 4, tüccar seviyesi 10, bütün istasyonlar 5/5, ambar 8/8, Kâhya iş gücü 16) `/liman sefer` ile yeni sefere çıkabilirsin. Rütbe atlarsın; limanın sıfırdan başlar.") +
             callout("warn", "Sıfırlanır", "Liman ve tüccar seviyesi, yükseltmeler, Kâhya, Akçe, ambar, süren işler ve siparişler silinir. Ada, envanter ve Shard etkilenmez.") +
             table(["Rütbe", "Satış kazancı", "Zorluk", "Yeni ayrıcalık", "Bir kerelik ödül"], [
                 ["Bakır I", "+%10", "x1,25", "/craft, Çiftçi parlaması", "2 AFK anahtarı"],
                 ["Bakır II", "+%20", "x1,5", "/ec, Çiftçi görünümü", "1 Tomurcuk anahtarı"],
                 ["Demir I", "+%30", "x1,8", "Çiftçi XP toplayıcı", "Demir coin yığını"],
                 ["Demir II", "+%40", "x2,15", "6 minion", "2 Tomurcuk anahtarı"],
                 ["Altın I", "+%50", "x2,55", "/feed, Çiftçi vergisi -%10", "Altın coin yığını"],
                 ["Altın II", "+%60", "x3", "5 ev", "1 Çiçek anahtarı"],
                 ["Elmas I", "+%70", "x3,5", "Çiftçi otomatik satış, 5 ilan", "Zümrüt coin yığını"],
                 ["Elmas II", "+%80", "x4,1", "7 minion, 3 çiftçi", "2 Çiçek anahtarı"],
                 ["Zümrüt I", "+%90", "x4,8", "/anvil, /hat, Çiftçi vergisi -%20", "Elmas coin yığını"],
                 ["Zümrüt II", "+%100", "x5,6", "En yüksek rütbe", "1 Meyve anahtarı, özel dekor"],
             ]) + p("Ayrıcalıklar birikir. Haftalık liman kiti rütbeyle birlikte büyür."))
    # ZENGIN:liman
    b += sec("İlk gün", steps([
        ("Gemiye bin", "Adandaki ada gemisine sağ tıkla."),
        ("Muhtarla konuş", "Eğitim seni buğday → un → ekmek → ilk satış → Kâhya adımlarından geçirir."),
        ("Üret ve sat", "`/liman` ile işletme menüsünü aç; Kâhya üretimi senin yerine yapar."),
        ("Eve dön", "Limandaki Ada Kaptanı seni adana geri götürür."),
    ]))
    b += sec("Sık sorulanlar", details("Yeni Sefer neyi siler?", p("Liman ve tüccar seviyesi, yükseltmeler, Kâhya, Akçe, ambar, süren işler ve siparişler silinir. Ada, envanter ve Shard etkilenmez.")) +
             details("Yeni Sefer için ne gerekir?", p("Liman seviyesi 4, tüccar seviyesi 10, bütün istasyonlar 5/5, ambar 8/8 ve Kâhya iş gücü 16.")) +
             details("İstasyonlara elle üretim yapılır mı?", p("Evet. İstasyona çömelip tıklarsan elle üretirsin.")))
    return b


@page("maden", "Maden",
      "Farm bölgesindeki portaldan gir: cevher kaz, maden coini topla, kazmanı geliştir.")
def _():
    b = lead("Madene **farm bölgesindeki portaldan** girilir. İlk kazmanı **Madenci Ustası** verir. Madende normal kazma ve el işe yaramaz.")
    b += kv([
        ("Cevherler", "Kömür, demir, altın, elmas, zümrüt. Kazılan cevher 20–40 saniyede yenilenir."),
        ("Coin", "Her cevher kendi maden coinini düşürür."),
        ("Seviye kilidi", "Kazma seviyesi 1 kömür, 2 demir, 3 altın, 4 elmas, 5 zümrüt açar."),
        ("Geliştirme", "**Çömelip sağ tık**: hız, bereket, çifte cevher, hazine."),
        ("Market", "Madendeki satıcıdan Usta Kazması, XP, Shard, Ruh Küpü ve anahtarlar alınır. Fiyatlar deste (16 coin) üzerindendir."),
    ])
    # ZENGIN:maden
    b += sec("Kazma seviyesi ve cevherler", p("Kazma seviyen hangi cevheri kazabileceğini belirler. Seviye arttıkça yeni bir cevher açılır.") + table(["Kazma seviyesi", "Açılan cevher"], [
        ["1", "Kömür"], ["2", "Demir"], ["3", "Altın"], ["4", "Elmas"], ["5", "Zümrüt"],
    ], num=(0,)) + p("Kazmayı geliştirme menüsü çömelip sağ tıkla açılır."))
    b += sec("Nasıl ilerlersin", steps([
        ("Portala gir", "Farm bölgesindeki portaldan madene geç."),
        ("Madenci Ustası'ndan kazma al", "İlk kazmanı usta verir. Normal kazma ya da elle madende kazı yapamazsın."),
        ("Cevher kaz, coin topla", "Her cevher kendi maden coinini düşürür. Kazdığın cevher 20-40 saniye sonra yenilenir, beklemeden başka damara geç."),
        ("Kazmanı geliştir", "Çömelip sağ tıkla: hız, bereket, çifte cevher ve hazine yükseltmelerini alırsın."),
        ("Marketten harca", "Coinlerle Usta Kazması, XP, Shard, Ruh Küpü ve anahtar alırsın. Fiyatlar 1 deste (16 coin) üzerindendir."),
    ]))
    b += sec("Sık sorulanlar", details("Madende normal kazmam neden çalışmıyor?", p("Madende yalnızca Madenci Ustası'ndan aldığın özel kazma işe yarar. Normal kazma ve el kazı yapmaz.")) +
             details("Cevher bitince ne olur?", p("20-40 saniye içinde aynı yerde yeniden belirir. Birkaç damar arasında dolaşmak boşta beklemeyi azaltır.")) +
             details("Fiyatlardaki deste ne demek?", p("Maden marketinde fiyatlar 1 deste, yani 16 coin üzerinden yazılır.")))
    return b


@page("parti", "Parti",
      "Arkadaşlarınla parti kur: davet, sohbet ve zindan girişi.")
def _():
    b = lead("Parti, zindana birlikte girmenin yoludur. En fazla **4** kişilik olur. `/party` komutunun kısa adı `/pt`'dir.")
    b += sec("Parti menüsü", p("`/party` yazınca parti menüsü açılır; komut ezberlemene gerek yok. Menüde partindeki üyeleri (kafalarıyla), parti adını ve lideri görürsün.") + kv([
        ("Üye Ekle", "Çevrimiçi oyuncuların listesi açılır; birine tıklayınca davet gider. Zaten partide olanlar işaretli görünür."),
        ("Partine İsim Ver", "Lider olarak partine kendi seçtiğin bir ad verirsin."),
        ("Üye yönetimi", "Lider, bir üyenin kafasına **sol tıkla** liderliği devredebilir, **sağ tıkla** onu partiden çıkarabilir (önce onay sorulur)."),
        ("Ayrıl / Dağıt", "Üyeler partiden ayrılır. Lider partiyi dağıtabilir; herkes partiden çıkar."),
    ]))
    b += sec("Komutlar", table(["Komut", "Ne yapar"], [
        ["`/party invite <oyuncu>`", "Oyuncuyu davet eder."],
        ["`/party accept`", "Daveti kabul eder."],
        ["`/party leave`", "Partiden ayrılır."],
        ["`/party kick <oyuncu>`", "Üyeyi partiden atar (lider)."],
        ["`/party decline`", "Daveti reddeder."],
        ["`/party promote <oyuncu>`", "Liderliği devreder (lider)."],
        ["`/party disband`", "Partiyi dağıtır (lider)."],
        ["`/party rename`", "Partiye ad verir (lider, adı sohbete yazarsın)."],
        ["`/party chat`", "Parti sohbeti. Mesajlar `[Parti]` ile görünür."],
        ["`/party list`", "Partideki üyeleri listeler."],
        ["`/party guild`", "Çevrimiçi lonca üyelerini partine davet eder."],
    ]))
    b += kv([
        ("Davet süresi", "Davet **60 saniye** geçerlidir."),
        ("Lider", "Lider ayrılırsa liderlik otomatik olarak başka bir üyeye geçer."),
        ("Dağılma", "Parti yeterli üye kalmayınca dağılır."),
    ])
    b += callout("tip", None, "Zindana partiyle girerken **1 anahtarı sadece lider** harcar. [Zindanlar](../zindanlar/)")
    # ZENGIN:parti
    b += sec("Parti kurma adımları", steps([
        ("Partiyi aç", "`/party` yaz; menüden her şeyi yapabilirsin."),
        ("Davet et", "Üye Ekle'ye tıkla ve çevrimiçi bir oyuncu seç. Davet 60 saniye geçerlidir."),
        ("Kabul et", "Davet edilen oyuncu `/party accept` yazar."),
        ("Zindana gir", "Lider `/dungeon` ile girer; 1 anahtarı sadece lider harcar."),
    ]))
    b += sec("Sık sorulanlar", details("Lider çıkarsa ne olur?", p("Liderlik otomatik olarak başka bir üyeye geçer.")) +
             details("En fazla kaç kişi?", p("4 kişi.")) +
             details("Parti sohbeti nasıl yazılır?", p("`/party chat` ile yazarsın; mesajlar [Parti] ile görünür.")) +
             details("Lonca arkadaşlarımı hızlı davet edebilir miyim?", p("Evet, `/party guild` çevrimiçi lonca üyelerini davet eder.")))
    return b


@page("duello", "Düello",
      "1'e 1 PvP: 10 tip, ayarlanabilir kurallar, Shard ya da eşya bahsi, izleme ve sıralama.")
def _():
    b = lead("`/duello <oyuncu>` yazarak birine meydan oku. Kısa adları `/duel`, `/1v1` ve `/1vs1`'dir. Maç arena sunucusunda oynanır; bitince geldiğin sunucuya dönersin, envanterin, canın ve yerin **aynen durur**.")
    b += sec("Hangi sunucularda var", p("Skyblock, BoxPvP, Baron, Prison ve Lobi'de aynı komutla açılır. Rakibinle aynı sunucuda olmalısın. Galibiyetler her sunucuda ayrı sayılır.") + table(["Sunucu", "Bahis", "Kendi Eşyan tipi"], [
        ["Skyblock", "Var", "Var"],
        ["BoxPvP", "Yok", "Var"],
        ["Baron, Prison, Lobi", "Yok", "Yok"],
    ]))
    b += sec("Nasıl oynanır", kv([
        ("1. Ayarla", "Açılan menüden PvP tipini, arenayı, tur sayısını (**1 / 3 / 5**) ve tur süresini (**3 / 5 / 10 dakika**) seç. Kurallar sekmesinden altın elma, inci, totem, kalkan, blok koyma gibi mekanikleri aç ya da kapat."),
        ("2. Davet et", "Rakip **30 saniye** içinde kabul eder ya da reddeder."),
        ("3. Bahis", "İki taraf bahsini koyar ve **Hazır** der. Bahissiz de oynanır."),
        ("4. Dövüş", "Geri sayımdan sonra maç başlar."),
    ]))
    b += sec("PvP tipleri", table(["Tip", "İçerik"], [
        ["Klasik", "Elmas zırh, keskin kılıç, altın elma"],
        ["Netherite Pot", "Netherite zırh, iyileştirme ve hız iksirleri"],
        ["Kristal", "256 end kristali, 192 obsidyen, 16 totem, 64 canlanma çapası"],
        ["Balta / Kalkan", "Balta, kalkan, arbalet ve ok"],
        ["Okçu", "Yalnız yay ve ok, deri zırh"],
        ["Sumo", "Hasar yok; platformdan düşen kaybeder"],
        ["UHC", "Doğal can yenilenmesi yok, lava ve su kovası"],
        ["Mace", "Gürz ve rüzgar topu"],
        ["Mızrak Gürz", "Netherite zırh, mızrak, gürz, kılıç ve rüzgar topu; mızrakla atıl, rüzgarla yüksel, gürzle in"],
        ["Kendi Eşyan", "Kit verilmez, kendi envanterinle dövüşürsün; maç sonunda her şey aynen döner"],
    ]) + p("Arenalar: **Çayır**, **Çöl** ve **Japon Bahçesi**. Sumo için ayrı küre arenaları var.") +
             p("Mızrak Gürz'de mızrakla atılmak için oyun sürümün en az **1.21.11** olmalı."))
    b += sec("Botla dövüş", p("`/duello` yazıp **isim yazmazsan** rakibin arenada eğitilen bir bot olur; açılan menüden kiti, zorluğu ve tur sayısını seçersin. Menüdeki **Oyuncu** sekmesinden isim yazmadan bir oyuncuya da davet atabilirsin. Rakip bulamadığında antrenman yapmak için uygundur, bahis yoktur."))
    b += sec("Bahis", p("Bahis yalnız Skyblock'ta vardır.") + kv([
        ("Neler konur", "Shard, Kırmızı Shard, Ruh Küpü ve envanterindeki eşyalar. Spawner, shulker ve bundle gibi bazı eşyalar konamaz."),
        ("Güvence", "Bahisler maç boyunca emanette durur. Teklif değişirse iki tarafın onayı sıfırlanır."),
        ("Kesinti", "Kazanılan paradan **%5** kesilir; eşyalardan kesinti yoktur."),
        ("Berabere", "Bahisler geri verilir."),
        ("Aynı bağlantı", "Aynı IP'deki iki hesap arasında bahis yapılamaz."),
    ]), anchor="bahis")
    b += callout("warn", None, "Maç sırasında oyundan çıkarsan o tur rakibe yazılır. **20 saniye** içinde dönmezsen maçı kaybedersin.")
    b += sec("Komutlar", table(["Komut", "Ne yapar"], [
        ["`/duello <oyuncu>`", "Davet menüsünü açar."],
        ["`/duello`", "Botla dövüş menüsü; Oyuncu sekmesinden rakip de seçilir."],
        ["`/duello yardim`", "Bütün düello komutları."],
        ["`/duello kabul` · `/duello reddet`", "Gelen daveti kabul eder ya da reddeder."],
        ["`/duello duzen`", "Kit eşyalarının envanterindeki dizilişini ayarlar."],
        ["`/duello izle <oyuncu>`", "Süren bir düelloyu izler."],
        ["`/duello ayril`", "İzlemeyi bırakır."],
        ["`/duello teslim`", "Bekleyen ödüllerini teslim alır."],
        ["`/duello istatistik [oyuncu]`", "Galibiyet ve yenilgi sayıları."],
        ["`/duello top`", "En çok kazananlar."],
        ["`/duello kapat` · `/duello aç`", "Davet almayı kapatır ya da açar."],
    ]))
    b += callout("tip", None, "Spawn'daki düello panosu en çok galibiyet ve en uzun galibiyet serisini sırayla gösterir.")
    # ZENGIN:duello
    b += sec("İlk düello", steps([
        ("Meydan oku", "`/duello <oyuncu>` yaz."),
        ("Ayarla", "PvP tipini, arenayı, tur sayısını ve süreyi seç."),
        ("Bahsi koy", "İki taraf bahsini koyup Hazır der; bahissiz de oynanır."),
        ("Dövüş", "Geri sayımdan sonra maç başlar; bitince envanterin ve yerin geri gelir."),
    ]))
    b += sec("Sık sorulanlar", details("Kazandığım paradan kesinti var mı?", p("Kazanılan paradan %5 kesilir; eşyalardan kesinti yoktur.")) +
             details("Maç sırasında oyundan çıkarsam?", p("O tur rakibe yazılır. 20 saniye içinde dönmezsen maçı kaybedersin.")) +
             details("Beraberlikte bahisler?", p("Geri verilir.")) +
             details("Arena sunucusu kapanırsa?", p("Maç iptal olur ve bahisler iki tarafa geri verilir.")) +
             details("Kendi eşyalarımı kaybeder miyim?", p("Bahse koymadıkça hayır. Kendi Eşyan tipinde de maç sonunda her şey aynen geri döner.")))
    return b


@page("minionlar-spawnerlar", "Minionlar ve Spawnerlar",
      "Senin yerine çalışan minionlar ve yaratık üreten spawnerlar. Nereden alınır, nasıl yükseltilir.")
def _():
    b = lead("Minionlar senin yerine çalışır; spawnerlar yaratık üretir. İkisi de **ruh küpü** ile alınır, bir kısmı da [Skyblock Pass](../skyblock-pass/) ödülüdür.")
    b += sec("Minionlar", table(["Minion", "Görevi"], [
        ["Collector", "Çevresindeki bütün eşyaları toplar"],
        ["Farmer", "Yakındaki ekinleri hasat eder ve yeniden eker"],
        ["Fisher", "Balık tutar"],
        ["Lumberjack", "Ağaçları hızlıca keser"],
        ["Miner", "Yakındaki blokları kazar"],
        ["Slayer", "Çevresindeki yaratıkları öldürür"],
        ["Seller", "Topladıklarını satar (Pass premium ödülü)"],
        ["Crafter", "Eşya üretir (Pass premium ödülü)"],
    ]) + p("Satın alma: [Ruh Küpü Mağazası](../magazalar/#ruh-kupu-magazasi) (her biri 3.000 ruh küpü)."))
    b += sec("Spawnerlar", p("Zombi, İskelet (5.000), Blaze ve Enderman (7.000) spawnerları Ruh Küpü Mağazası'nda satılır. Ayrıca Skyblock Pass'ten Zombi ve Blaze, premium bonuslarından Blaze ve Demir Golem spawner çıkar.") +
             p("Spawnerların yaratık üretme hızını adana [Spawner Hızı yükseltmesi](../ada-yukseltmeleri/#spawner-hizi) ile **4 kata** kadar artırabilirsin. Spawnerları taşımak için **İpek Spawner** büyüsünü kullanabilirsin ([Büyüler](../buyuler/))."))
    b += callout("tip", "Madenci başlangıcı", "Pass'in ilk adımlarından **Madenci Minion** ve **Çiftçi Minion** ödülü alırsın; ilk minionunu ruh küpü harcamadan edinebilirsin.")
    # ZENGIN:minionlar-spawnerlar
    b += sec("Hangisini seç", table(["Amacın", "Öneri"], [
        ["Ekin hasat etmek", "Farmer Minion"], ["Odun kesmek", "Lumberjack Minion"], ["Taş ve cevher kazmak", "Miner Minion"],
        ["Balık tutmak", "Fisher Minion"], ["Yerdeki eşyayı toplamak", "Collector Minion"], ["Yaratık öldürmek", "Slayer Minion"],
    ]))
    b += sec("Maliyet", p("Minionların her biri **3.000 ruh küpü**. Spawnerlar: Zombi ve İskelet **5.000**, Blaze ve Enderman **7.000**. Ruh küpünü yaratık öldürerek kazanırsın ([Ruh Küpü](../ruh-kupu/)), rütben çarpanı artırır."))
    b += sec("İpuçları", ul([
        "İlk minionunu harcamadan almak için [Skyblock Pass](../skyblock-pass/)'in ilk adımlarını tamamla: Madenci ve Çiftçi Minion ödülü verir.",
        "Spawner hızı yükseltmesi hızı en fazla 4 kata çıkarır; önce adanın yükseltmesine bak ([Ada Yükseltmeleri](../ada-yukseltmeleri/)).",
        "Spawner'ı yerinden kaldırmak için İpek Spawner büyüsü gerekir ([Büyüler](../buyuler/)).",
    ]))
    b += sec("Sık sorulanlar", details("Seller ve Crafter minion nereden alınır?", p("Ruh küpü mağazasında satılmaz; Pass premium ödülüdür.")))
    return b


@page("cift-bolgesi", "Çiftlik Bölgesi",
      "Çiftlik alanında ekin kır, şansa bağlı coin düşür; /farm marketinde çiftlik ürünleri ve ödüller al.")
def _():
    b = lead("Çiftlik alanı `/warp farm` ile ulaşılan, spawn dünyasındaki özel bir bölgedir. Ekin kırdıkça şansa bağlı olarak **farm coini** düşer. Coinleri `/farm` ile açılan **Farm Marketi**'nde harcarsın.")
    b += kv([
        ("Düşme şansı", "Her kırılan ekinde **%8**. Coin doğrudan envanterine gelir; envanterin doluysa yere düşer."),
        ("Yenilenme", "Kırdığın ekin **5 – 10 saniye** içinde yeniden büyür. Ekinler sadece senin için kaybolur; diğer oyuncular kendi ekinlerini kırar."),
        ("Coin bir eşyadır", "Envanterinde taşırsın, oyunculara verebilir ya da takas edebilirsin."),
    ])
    b += sec("Coin türleri", p("Coinler **6 metal** ve **8 biçimde** düşer. Metal ne kadar nadirse market fiyatlarında o kadar değerlidir.") + table(["Metal", "Ne sıklıkla"], [
        ["Ahşap", "Çok sık"], ["Taş", "Sık"], ["Demir", "Orta"], ["Altın", "Seyrek"], ["Zümrüt", "Nadir"], ["Elmas", "Çok nadir"],
    ]) + table(["Biçim", "İçindeki coin", "Ne sıklıkla"], [
        ["Tek coin", "1", "Çok sık"], ["2 / 3 / 4 coin", "2 / 3 / 4", "Sık"], ["Deste", "8", "Seyrek"],
        ["Küçük yığın", "16", "Nadir"], ["Büyük yığın", "32", "Çok nadir"], ["Kese", "64", "Efsanevi"],
    ], num=(1,)))
    b += sec("Coin bozdurma", p("Market fiyatları **tek coin** üzerindendir. 2/3/4'lü coin, deste, yığın ya da keseyi elinde tutup **sağ tıkla**: bir tanesi aynı metalin tek coinlerine bozulur. **Shift + sağ tık** elindeki hepsini bozar. Tek coinler 64'e kadar üst üste yığıldığı için bozmak envanterde de yer açar."))
    b += sec("Farm Marketi", p("`/farm` yazınca açılır. Üstteki **ÇİFTLİK** ve **ÖDÜLLER** sekmeleriyle sayfa değiştirirsin. Bir ürünün okuna tıkla; fiyatı olan coinler envanterinden alınır, ürün verilir. Bazı ödüllerin günlük sınırı vardır, her gün **06:00**'da yenilenir.")
        + table(["Çiftlik sekmesi", "Fiyat"], [
            ["64 Kemik Tozu", "40 Ahşap Coin"], ["64 Buğday Tohumu", "8 Ahşap Coin"], ["16 Kabak Tohumu", "10 Ahşap Coin"],
            ["16 Karpuz Tohumu", "10 Ahşap Coin"], ["32 Şeker Kamışı", "24 Ahşap Coin"], ["16 Saman Balyası", "20 Ahşap Coin"],
            ["16 Kakao Çekirdeği", "16 Taş Coin"], ["16 Nether Siğili", "20 Taş Coin"], ["16 Altın Havuç", "30 Taş Coin"],
            ["Su Kovası", "6 Demir Coin"], ["Verimli Çapa (Verimlilik III, Servet II)", "16 Demir Coin"],
            ["Çiftçi Çapası (Verimlilik V, Servet III, Kırılmazlık III)", "12 Elmas Coin"],
        ])
        + table(["Ödüller sekmesi", "Fiyat", "Günlük sınır"], [
            ["1.000 Exp", "16 Demir Coin", "—"], ["10.000 Shard", "10 Altın Coin", "—"], ["25 Ruh Küpü", "15 Altın Coin", "—"],
            ["50 Ruh Küpü", "28 Altın Coin", "—"], ["AFK Anahtarı", "12 Altın Coin", "5"], ["5 Kırmızı Shard", "10 Zümrüt Coin", "—"],
            ["Rastgele Büyü Kitabı", "10 Zümrüt Coin", "—"], ["İnek Spawner", "20 Zümrüt Coin", "1"], ["Tomurcuk PlumKasa Anahtarı", "10 Elmas Coin", "2"],
            ["Farmer Minion", "24 Elmas Coin", "1"], ["Çiçek PlumKasa Anahtarı", "30 Elmas Coin", "1"], ["Meyve PlumKasa Anahtarı", "64 Elmas Coin", "1"],
        ]), anchor="farm-marketi")
    b += sec("Farm çapaları", p("Verimli Çapa ve Çiftçi Çapası **yalnız çiftlik bölgesinde** çalışır ve kullandıkça gelişir. **Çömelip sağ tıklayınca** geliştirme menüsü açılır.") + kv([
        ("Seviye", "Hasat sayısı ve farm coiniyle yükselir (en çok 5)."),
        ("Geliştirmeler", "Alan, Bereket, Çifte hasat ve Hazine (AFK anahtarı bulma şansı)."),
    ]), anchor="capalar")
    b += callout("note", None, "Farm coinleri ayrı bir birimdir; Shard, Kırmızı Shard, Ay Jetonu ya da ruh küpü ile karıştırma. [Para Birimleri](../para-birimleri/)")
    # ZENGIN:cift-bolgesi
    b += sec("Hızlı başlangıç", steps([
        ("Alana git", "`/warp farm` yaz."),
        ("Ekin kır", "Her kırılan ekinde %8 ihtimalle coin düşer; ekin 5-10 saniyede yeniden büyür."),
        ("Coinleri bozdur", "Deste, yığın ya da keseyi sağ tıkla; Shift + sağ tık elindeki hepsini tek coine bozar."),
        ("Marketten al", "`/farm` ile coinlerini ürün ve ödüllere çevir."),
    ]))
    b += sec("Sık sorulanlar", details("Coin yer kaplıyor.", p("Tek coinler 64'e kadar üst üste yığılır; bozdurmak envanterde yer açar.")) +
             details("Başkasına coin verebilir miyim?", p("Evet. Coin bir eşyadır; oyunculara verebilir ya da takas edebilirsin.")) +
             details("Günlük ödül sınırı ne zaman yenilenir?", p("Her gün 06:00'da.")))
    return b


@page("lonca", "Lonca",
      "Lonca kurma, davet, lonca seviyeleri, puan kazanma, lonca etiketi ve lonca bayrağı.")
def _():
    b = lead("**Lonca**, arkadaşlarınla kurduğun kalıcı bir topluluktur. Lonca adın TAB listesinde isminin yanında ve kafanın üstünde görünür. Loncanın flaması, bütün üyelerin arkasında dolaşan bir **bayrak** olarak görünür. Birlikte puan kasıp loncanızın seviyesini yükseltirsiniz; her seviye daha fazla üye hakkı açar.")
    b += stats([("1.500 Shard", "Kurma ücreti"), ("20", "Seviye"), ("5 → 50", "Üye sınırı"), ("Ücretsiz", "Lonca bayrağı")])
    b += sec("Komutlar", table(["Komut", "Ne yapar"], [
        ["`/lonca`", "Lonca menüsünü açar."],
        ["`/lonca oluştur <isim>`", "Yeni bir lonca kurarsın (1.500 Shard). İsim 5–15 karakter olmalı."],
        ["`/lonca davet <oyuncu>`", "Oyuncuyu loncana davet edersin."],
        ["`/lonca kabul <oyuncu>`", "Gelen daveti kabul edip loncaya katılırsın."],
        ["`/lonca katıl <kod>`", "Lonca kodu ile katılırsın."],
        ["`/lonca at <oyuncu>`", "Oyuncuyu loncadan atarsın."],
        ["`/lonca ayrıl`", "Loncandan ayrılırsın."],
        ["`/lonca mesaj <mesaj>`", "Yalnızca lonca üyelerinin gördüğü sohbete yazarsın."],
        ["`/lonca isim <isim>`", "Lonca ismini değiştirirsin."],
        ["`/lonca savaş <start/end> <lonca>`", "Başka bir loncaya savaş açar ya da savaşı bitirirsin."],
        ["`/bayrak`", "Lonca bayrağını açıp kapatırsın."],
        ["`/lonca flama`", "Elindeki flamayı lonca flaması yaparsın. Bayrak bu flamanın desenini alır."],
    ]))
    b += sec("Lonca puanı", p("Lonca üyelerinin yaptıkları loncaya puan kazandırır. Puan biriktikçe lonca seviye atlar.") + table(["Ne yaparsan", "Puan"], [
        ["Bir oyuncuyu öldürmek", "2"], ["Düşman loncadan bir oyuncuyu öldürmek", "4"],
        ["Zombi öldürmek", "1"], ["İskelet öldürmek", "2"], ["Creeper öldürmek", "3"],
    ], num=(1,)))
    b += sec("Seviyeler", p("Her seviye toplam puanla açılır ve loncanın alabileceği üye sayısını artırır. Lonca seviyesi skor tablosunda da görünür.") + table(["Seviye", "Ad", "Gereken puan", "Üye sınırı"], [
        ["1", "Ekip", "0", "5"], ["2", "Çete", "250", "7"], ["3", "Takım", "1.000", "9"], ["4", "Grup", "2.250", "11"],
        ["5", "Birlik", "4.000", "13"], ["6", "Topluluk", "6.250", "15"], ["7", "Klan", "9.000", "17"], ["8", "Loca", "12.250", "19"],
        ["9", "Ocak", "16.000", "21"], ["10", "Şövalyeler", "20.250", "23"], ["11", "Kardeşlik", "25.000", "25"], ["12", "Teşkilat", "30.250", "27"],
        ["13", "Konsey", "36.000", "29"], ["14", "Lejyon", "42.250", "31"], ["15", "Ordu", "49.000", "33"], ["16", "Krallık", "56.250", "35"],
        ["17", "Hanedan", "64.000", "37"], ["18", "Devlet", "72.250", "40"], ["19", "Saltanat", "81.000", "45"], ["20", "İmparatorluk", "90.250", "50"],
    ], num=(0, 2, 3)))
    b += sec("Lonca bayrağı", kv([
        ("Ücret", "Lonca bayrağı **bütün loncalara ücretsizdir**."),
        ("Nasıl görünür", "Loncanın flaması (desenleri ve renkleriyle) üyelerin **arkasında, başlarının hizasında** bir bayrak olarak durur ve oyuncuyu takip eder. Bayrak, kafanın baktığı yöne döner. Flamayı `/lonca flama` ile değiştirince bayrak da değişir."),
        ("Aç / kapat", "`/bayrak` ile kendi bayrağını açıp kapatırsın."),
        ("Kaynak paketi", "Bayrağı görmek için ayrı bir pakete gerek yok."),
    ]))
    b += callout("tip", "İpucu", "Loncası olmayan oyuncunun TAB listesinde ve kafasının üstünde lonca yazısı görünmez. Loncaya katıldığın anda adın listede belirir.")
    # ZENGIN:lonca
    b += sec("Lonca kurma adımları", steps([
        ("Kur", "`/lonca oluştur <isim>` yaz (1.500 Shard, isim 5-15 karakter)."),
        ("Davet et", "`/lonca davet <oyuncu>` ile arkadaşlarını çağır; onlar `/lonca kabul <oyuncu>` yazar ya da kodla `/lonca katıl <kod>`."),
        ("Puan kas", "Yaratık ve oyuncu öldürerek puan kazan; düşman loncadan birini öldürmek 4 puandır."),
        ("Flama yap", "Elindeki flamayı `/lonca flama` ile lonca flaması yap; `/bayrak` bayrağı açıp kapatır."),
    ]))
    b += sec("Sık sorulanlar", details("Üye sınırı nasıl artar?", p("Lonca seviyesiyle: 5 üyeyle başlar, seviye atladıkça artar ve 20. seviyede 50 olur.")) +
             details("Lonca sohbeti nasıl yazılır?", p("`/lonca mesaj <mesaj>`; yalnızca lonca üyeleri görür.")) +
             details("Loncayla parti kurabilir miyim?", p("Evet, `/party guild` çevrimiçi lonca üyelerini partine davet eder.")))
    return b


@page("rapor", "Rapor Sistemi",
      "Hile, küfür ya da bug kullanan bir oyuncuyu menüden raporla; yetkililer inceler.")
def _():
    b = lead("Kuralları çiğneyen birini gördüysen `/rapor <oyuncu>` yaz. Açılan menüden nedeni seçersin, rapor yetkililere ulaşır. Sohbette yazıp beklemene gerek yok.")
    b += sec("Nasıl raporlarım?", steps([
        ("Komutu yaz", "`/rapor <oyuncu>`. Oyuncu çevrimdışı olsa da raporlayabilirsin."),
        ("Nedeni seç", "Menüde dokuz neden var, hangisi uyuyorsa ona tıkla."),
        ("Onayla", "**Raporu gönder**'e tıkla. Yanlış seçtiysen **Geri** ya da **Vazgeç** ile çıkabilirsin."),
    ]))
    b += sec("Rapor nedenleri", table(["Neden", "Ne zaman seçilir"], [
        ["Hile: Uçma / Hız", "Havada uçuyor, çok hızlı koşuyor ya da duvardan geçiyor"],
        ["Hile: Savaş", "Çok uzaktan ya da bakmadan vuruyor"],
        ["Makro / Otomatik farm", "Otomatik tıklama, ekin ya da blok kırma/koyma botu"],
        ["Bug / Dupe kullanımı", "Eşya ya da para çoğaltıyor, hatayı istismar ediyor"],
        ["Küfür / Hakaret", "Sohbette küfür, hakaret ya da taciz"],
        ["Spam / Reklam", "Sohbeti dolduruyor ya da başka sunucuyu tanıtıyor"],
        ["Dolandırıcılık", "Takas ya da ticarette kandırıyor"],
        ["Ada / Yapı bozma", "İzinsiz adaya zarar veriyor"],
        ["Diğer", "Yukarıdakilerden hiçbiri değil, yetkili inceler"],
    ]))
    b += sec("Hile inceleme daveti", p("Şüpheli bir an kaydedildiğinde sana **inceleme daveti** gelebilir. **İZLE**'ye tıklayıp tekrarı izle; kaydın çoğunu izledikten sonra *hile*, *temiz* ya da *emin değilim* oyu ver.") +
             kv([("Ödül", "Oyun yetkili kararıyla aynıysa **1 Kredi** (günde en fazla 5 vaka)."),
                 ("Davet", "Kısa süre içinde tıklanmazsa kaybolur. İstemiyorsan bildirimleri `/menu` → Oyuncu Ayarları'ndan kapatabilirsin.")]))
    b += sec("Sınırlar", kv([
        ("Bekleme", "İki rapor arasında **60 saniye** beklemelisin."),
        ("Açık rapor", "Aynı anda en fazla **3** açık raporun olabilir."),
        ("Aynı kişi", "Bir oyuncuyu, rapor sonuçlanana kadar ikinci kez raporlayamazsın."),
        ("Kendini", "Kendini raporlayamazsın."),
    ]))
    b += callout("warn", "Asılsız rapor", "Birini kasıtlı olarak haksız yere raporlamak da bir kural ihlalidir ve ceza sebebi olabilir. Raporlar hiçbir zaman otomatik ceza vermez; her rapor bir yetkili tarafından incelenir.")
    b += callout("tip", None, "Raporunu ne kadar net seçersen yetkili o kadar hızlı karar verir. Kanıtın (ekran görüntüsü, video) varsa bir yetkiliye ulaştır. Genel kurallar: [Kurallar ve Hile Koruması](../kurallar/).")
    # ZENGIN:rapor
    b += sec("İyi rapor için", ul([
        "Nedeni doğru seç; yetkili seçimine bakıp hızlı karar verir.",
        "Kanıtın (ekran görüntüsü, video) varsa bir yetkiliye ulaştır.",
        "Asılsız rapor ceza sebebi olabilir; emin olduğunda raporla.",
    ]))
    b += sec("Sık sorulanlar", details("Rapor otomatik ceza verir mi?", p("Hayır. Her rapor bir yetkili tarafından incelenir.")) +
             details("Aynı oyuncuyu tekrar raporlayabilir miyim?", p("Rapor sonuçlanana kadar ikinci kez raporlayamazsın.")) +
             details("İnceleme daveti ne işe yarar?", p("Tekrarı izleyip oy verirsin. Oyun yetkili kararıyla aynıysa 1 Kredi alırsın (günde en fazla 5 vaka).")))
    return b


@page("orman", "Orman",
      "Farm bölgesindeki portaldan ormana gir: ağaç kes, orman coini topla, baltanı geliştir.")
def _():
    b = lead("Ormana **farm bölgesindeki portaldan** girilir. İlk baltanı **Oduncu Ustası** verir.")
    b += sec("Nasıl işler", ul([
        "Beş ağaç türü vardır: **meşe, huş, ladin, akasya, kiraz**. Balta seviyen yükseldikçe yeni türler açılır.",
        "Kesilen her ağaç kendi **orman coinini** düşürür; ağaç 40-70 saniye sonra yenilenir.",
        "Coinlerle baltanı geliştirirsin: **hız, bereket, çifte, hazine** ve senin için ağaç kesen **klonlar**.",
    ]))
    b += sec("Orman marketi", table(["Ürün", "Fiyat"], [
        ["Usta Baltası", "64 kiraz coini"], ["10.000 Shard", "36 ladin coini"], ["25 Ruh Küpü", "60 ladin coini"],
        ["5 Kırmızı Shard", "30 akasya coini"], ["AFK Anahtarı (günde 3)", "50 akasya coini"],
        ["Rastgele Büyü Kitabı", "40 akasya coini"], ["Tavuk Spawner (günde 1)", "64 kiraz coini"],
    ]))
    return b


@page("domuz", "Depo Domuzu",
      "Yanında uçan domuz: sırtındaki sandık senin ek deponudur.")
def _():
    b = lead("`/domuz` yazınca sırtında sandık taşıyan uçan bir domuz seni takip eder. Domuza **sağ tıklayınca** kendi depon açılır.")
    b += table(["Komut", "Ne yapar"], [
        ["`/domuz`", "Domuzu çağırır."], ["`/domuz git`", "Domuzu gönderir."],
        ["`/pv [sayfa]`", "Depoyu doğrudan açar."],
    ])
    b += sec("Depo sayfaları", p("İlk sayfa bedavadır. En fazla **20 sayfa** olur; ek sayfalar Shard ile alınır. İkinci sayfa 5.000 Shard'dır, fiyat her sayfada artar (20. sayfa 750.000 Shard)."))
    b += callout("note", None, "Domuz ve depo, düello, zindan ve ada etkinliği alanlarında kapalıdır.")
    return b


@page("teslimat", "Teslimat",
      "45 günlük sezonlarda istenen ürünleri teslim et, aşama ve sıralama ödülü al.")
def _():
    b = lead("`/teslimat` (ya da `/teslim`) menüsünde sezonun istekleri listelenir. Ürünleri teslim ettikçe ilerlersin. Sezon **45 gün** sürer.")
    b += sec("Kategoriler", p("Her kategoride sezon başına **3 ürün** istenir: **Tarım, Maden, Hayvan, Liman, Balıkçılık**."))
    b += sec("Aşama ödülleri (her kategoride)", table(["İlerleme", "Ödül"], [
        ["%25", "10.000 Shard"], ["%50", "25.000 Shard"], ["%75", "50.000 Shard"], ["%100", "100.000 Shard"],
    ], num=(1,)) + p("Sezon bitince almadığın aşama ödülleri kendiliğinden verilir."))
    b += sec("Sıralama ödülleri", table(["Sıra", "Kişisel (her kategori)", "Lonca (genel)"], [
        ["1.", "1000 Kredi", "200.000 Shard"], ["2.", "500 Kredi", "100.000 Shard"], ["3.", "250 Kredi", "50.000 Shard"],
    ]) + p("Lonca ödülü, o sezon teslimat yapmış her üyeye verilir."))
    return b


@page("sohbet", "Sohbet",
      "Sohbet kanalları ve sohbete eşya, konum, para gibi bilgileri ekleme.")
def _():
    b = lead("Sohbette kanal seçebilir ve mesajının içine etiketlerle bilgi ekleyebilirsin.")
    b += sec("Kanallar", table(["Komut", "Kanal"], [
        ["`/gk [mesaj]`", "Genel"], ["`/ak [mesaj]`", "Ada"], ["`/lk [mesaj]`", "Lonca (sunucular arası)"], ["`/pk [mesaj]`", "Parti"],
    ]) + p("Mesaj yazmadan kullanırsan o kanala geçersin."))
    b += sec("Etiketler", table(["Yaz", "Sohbette görünen"], [
        ["[item]", "Elindeki eşya"], ["[envanter]", "Envanterin (tıklanınca açılır)"], ["[ender]", "Ender sandığın"], ["[zirh]", "Zırhın"],
        ["[para]", "Bakiyen"], ["[ada]", "Adan"], ["[lonca]", "Loncan"], ["[konum]", "Bulunduğun dünya"], ["[ping]", "Gecikmen"], ["[sure]", "Oyun süren"],
    ]) + p("Bir mesajda en fazla **3** etiket kullanılır."))
    return b


@page("oy", "Oy Ver ve Ücretsiz VIP",
      "/oy ile oy verip ödül al, /vipol ile bir kereliğine 1 haftalık VIP kazan.")
def _():
    b = lead("`/oy` (ya da `/vote`) oy adresini gösterir. Oyun, **oynadığın her sunucuda** ayrı ödül verir; ödülü o sunucuya girdiğinde alırsın.")
    b += table(["Sunucu", "Oy ödülü"], [
        ["Skyblock", "1 Tomurcuk PlumKasa anahtarı"], ["Lobi", "50 Mistik Puan"], ["Cevher Baronu", "Herkese 2 saat x2 kazanç"],
    ])
    b += p("Ödülü **7 gün** içinde almalısın.")
    b += sec("Ücretsiz VIP", p("`/vipol` ile her oyuncu **bir kez** 1 haftalık VIP alır. Skyblock, Lobi ve Baron'da çalışır; hak tektir."))
    return b
