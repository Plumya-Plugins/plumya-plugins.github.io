from lib import *

PAGES = []


def page(slug, title, desc):
    def deco(fn):
        PAGES.append({"slug": slug, "title": title, "desc": desc, "body": fn()})
        return fn
    return deco


@page("baslangic", "Yeni Başlayanlar Rehberi",
      "İlk girişten ilk zindana kadar yapman gerekenler, sırasıyla.")
def _():
    b = lead("Skyblock'a yeni başlıyorsan sıra basit: ada kur, günlük görevlerle Shard ve Kırmızı Shard topla, ekipmanını geliştir, sonra zindana gir.")
    b += sec("İlk beş dakika", steps([
        ("Spawn'a geliyorsun", "Girişte spawn noktasına ışınlanırsın. Her zaman geri dönmek için `/spawn` yaz."),
        ("`/menu` ile ana panele bak", "Tüm sistemlere tek ekrandan ulaşırsın: ada yöneticisi, kasa listesi, rütbe paneli, kit yöneticisi, özel büyüler, mağaza, günlük görevler ve oyuncu ayarları."),
        ("Kitini al", "`/kits` menüsünden **Yemek** ve **Başlangıç** kitlerini al. Yemek kiti 30 dakikada bir, diğerleri haftada bir alınır. Ayrıntı: [Kitler](../kitler/)."),
        ("Adanı kur", "`/is create` yaz ve açılan menüden **Normal Ada**'ya tıkla. Sonra `/is go` ile adana dönebilirsin."),
        ("Günlük görevleri aç", "`/quests` ile bugünün üç görevini gör. Her görev Shard ve **Kırmızı Shard** verir. Ayrıntı: [Günlük Görevler](../gunluk-gorevler/)."),
    ]))
    b += sec("Sonraki adımlar", steps([
        ("Bir meslek seç", "`/meslek` ile meslek seç. Aynı anda **1** meslek yapabilirsin (rütbeyle artar). Ayrıntı: [Meslekler](../meslekler/)."),
        ("Cevher üretecini yükselt", "Taş üretecin sadece taş vermez. Shard vererek kömür, demir, elmas gibi cevherlerin çıkma şansını artırırsın. Ayrıntı: [Cevher Üreteci](../cevher-ureteci/)."),
        ("Skyblock Pass'i takip et", "Pass 6 sayfa, 24 adımdan oluşan bir rehber gibidir; adımlar anahtar, Shard, minion ve tecrübe verir. Premium Pass ile her adımda ek bonus alırsın. Ayrıntı: [Skyblock Pass](../skyblock-pass/)."),
        ("Zindana gir", "`/dungeon` ile zindan menüsünü aç. Bir Zindan Anahtarı ile tek başına ya da partinle sonsuz kuleye çık. Ayrıntı: [Zindanlar](../zindanlar/)."),
        ("Demirhanede döv", "Zindanlardan çıkan çekirdekleri `/forge` ile silaha çevir. Ayrıntı: [Demirci](../demirci/)."),
    ]))
    b += callout("tip", "En hızlı yol",
                 "Her gün **günlük görevleri** bitir, **meteor** ve **ejderha** etkinliklerinin saatlerini [Etkinlikler](../meteor/) sayfasından not al, boş zamanında zindan çek. Shard ve Kırmızı Shard buradan gelir.")
    # ZENGIN:baslangic
    b += sec("İlk hafta planı", table(["Gün", "Yapılacak"], [
        ["1. gün", "Ada kur, kitleri al, `/quests` görevlerini yap, meslek seç"],
        ["2-3. gün", "Cevher üretecini yükselt, Skyblock Pass adımlarını ilerlet"],
        ["Sonrası", "İlk Zindan Anahtarınla zindana gir, çekirdekleri `/forge` ile dövdür"],
    ]))
    b += sec("Sık sorulanlar", details("Kaybolursam?", p("`/spawn` ile merkeze, `/is go` ile adana dönersin; `/menu` her şeye ulaştırır.")) +
             details("Kitleri ne sıklıkla alırım?", p("Yemek kiti 30 dakikada bir, diğerleri haftada bir.")) +
             details("İlk parayı nasıl kazanırım?", p("Günlük görevler, madenlerden kazdıkların ve yaratık düşürmeleri satışı, etkinlikler.")))
    return b


@page("komutlar", "Komut Listesi",
      "Oyuncuların kullandığı tüm komutlar. Bir komuta tıklayarak kopyalayabilirsin.")
def _():
    b = lead("Komutlara tıkla, panoya kopyalansın. `<...>` zorunlu, `[...]` isteğe bağlı değerdir.")
    b += sec("Genel", table(["Komut", "Ne yapar"], [
        ["`/menu`", "Ana paneli açar."],
        ["`/spawn`", "Spawn noktasına ışınlar."],
        ["`/fly` · `/flymenu`", "Adalarda uçuş ve uçuş mağazası. Ayrıntı: [Uçuş](../ucus/)."],
        ["`/duello <oyuncu>` · `/1v1`", "1'e 1 düello. Ayrıntı: [Düello](../duello/)."],
        ["`/duyuru ac` · `/duyuru kapat`", "Sohbetteki ipucu duyurularını açar veya kapatır."],
        ["`/yenilikler`", "Son güncellemeleri anlatan kitabı açar."],
        ["`/vipol`", "1 haftalık ücretsiz VIP. Her oyuncu bir kez kullanabilir."],
        ["`/oy` · `/vote`", "Oy ver, ödül al. Ayrıntı: [Oy Ver](../oy/)."],
        ["`/lobi`", "Lobiye gider."],
        ["`/tamir`", "Elindeki eşyayı Shard ile tamir eder (önce fiyatı gösterir)."],
        ["`/domuz` · `/pv`", "Depo domuzu. Ayrıntı: [Depo Domuzu](../domuz/)."],
        ["`/teslimat`", "Sezonluk teslimat. Ayrıntı: [Teslimat](../teslimat/)."],
        ["`/gk` · `/ak` · `/lk` · `/pk`", "Sohbet kanalları. Ayrıntı: [Sohbet](../sohbet/)."],
        ["`/muzik`", "Spawn, orman ve maden müziğini açar veya kapatır."],
        ["`/warp` · `/warps`", "Warp menüsünü açar. `/warp <ad>` ile doğrudan ışınlanırsın. Liste: [Menü ve Warplar](../menu-ve-warplar/)."],
        ["`/shop`", "Mağaza listesini açar."],
        ["`/sell` · `/sat`", "Satış menüsünü açar. Satmak istediğin eşyaları menüye koy ve menüyü kapat (Esc), eşyalar anlık piyasa fiyatından satılır. Ayrıntı: [Piyasa](../piyasa/)."],
        ["`/piyasa` · `/fiyatlar`", "Anlık piyasa fiyatlarını gösterir. Ayrıntı: [Piyasa](../piyasa/)."],
        ["`/afkmarket`", "AFK Marketi'ni açar. Ayrıntı: [AFK Sistemi](../afk/#afk-marketi)."],
        ["`/farm`", "Farm Marketi'ni açar: farm coinleriyle çiftlik ürünleri ve ödüller al. Ayrıntı: [Çiftlik Bölgesi](../cift-bolgesi/#farm-marketi)."],
        ["`/skypass`", "Skyblock Pass menüsünü açar. Ayrıntı: [Skyblock Pass](../skyblock-pass/)."],
        ["`/dragon join`", "Süren ejderha etkinliğine katılır (1.000 Shard). Ayrıntı: [Ejderha](../ejderha/)."],
        ["`/cratesui`", "Kasa listesini (ödül önizleme) açar."],
        ["`/kits`", "Kit menüsünü açar. `/kit <ad>` ile doğrudan da alabilirsin."],
        ["`/rank` · `/ranks`", "Rütbe panelini açar."],
        ["`/settings`", "Oyuncu ayarları: skor tablosu, özel mesajlar, ışınlanma istekleri, spawn müziği."],
        ["`/rapor <oyuncu>`", "Bir oyuncuyu hile, küfür, bug gibi nedenlerle yetkililere raporlar. Ayrıntı: [Rapor Sistemi](../rapor/)."],
        ["`/language` · `/lang`", "Sunucu mesajlarını hangi dilde göreceğini seçer."],
    ]))
    b += sec("Ada", table(["Komut", "Ne yapar"], [
        ["`/is create`", "Ada kurma menüsünü açar."],
        ["`/is go`", "Adana ışınlar."],
        ["`/is upgrade`", "Ada yükseltmeleri menüsü."],
        ["`/is missions`", "Ada görevleri."],
        ["`/is top`", "Ada sıralaması."],
        ["`/is bank`", "Ada bankası."],
        ["`/is warp`", "Ada warpları."],
        ["`/is invite <oyuncu>`", "Oyuncuyu adana davet eder."],
        ["`/generator` · `/gen`", "Cevher üretecini yükseltme menüsü."],
        ["`/farmer`", "Çiftçi menüsü. Ayrıntı: [Çiftçi](../ciftci/)."],
        ["`/reklam` · `/ad`", "Adanı reklam listesine koyar. Ayrıntı: [Ada Reklamları](../ada-reklamlari/)."],
    ]))
    b += callout("note", None, "`/is` komutunun takma adları: `/island`, `/islands`.")
    b += sec("Gelişim", table(["Komut", "Ne yapar"], [
        ["`/quests` · `/dailyquests`", "Sana özel günlük görevler. Ayrıntı: [Günlük Görevler](../gunluk-gorevler/)."],
        ["`/gorevler` · `/mistik`", "Ortak Mistik Görevler."],
        ["`/meslek`", "Meslekler."],
        ["`/forge`", "Demirci menüsü."],
    ]))
    b += sec("Ekonomi", table(["Komut", "Ne yapar"], [
        ["`/ah` · `/pa` · `/auctionhouse`", "Açık artırma."],
        ["`/trade <oyuncu>`", "Güvenli takas isteği gönderir."],
        ["`/soul amount [oyuncu]`", "Ruh küpü bakiyeni (ya da başkasınınkini) gösterir."],
        ["`/soul send <oyuncu> <miktar>`", "Başka oyuncuya ruh küpü gönderir."],
        ["`/soul top`", "En çok ruh küpü olan 10 oyuncu."],
        ["`/credit` · `/kredi`", "Kredi bakiyen. Krediler mağaza sitesinden yüklenir."],
    ]))
    b += sec("Shard oyunları", table(["Komut", "Ne yapar"], [
        ["`/takvim`", "Etkinlik takvimini açar. Ayrıntı: [Etkinlik Takvimi](../etkinlik-takvimi/)."],
        ["`/piyango` · `/piyango al <adet>`", "Haftalık piyango durumunu gösterir, bilet alır. Ayrıntı: [Piyango](../piyango/)."],
        ["`/mezat` · `/mezat <tutar>`", "Kapalı kutu mezatında durumu gösterir, teklif verir. Ayrıntı: [Mezat](../mezat/)."],
        ["`/tavsan` · `/tavsan al <ag|bal|tuzak> [adet]`", "Altın tavşan avı durumu ve av araçları. Ayrıntı: [Altın Tavşan](../altin-tavsan/)."],
        ["`/agac` · `/agac al`", "Para ağacı menüsü, fidan alma. Ayrıntı: [Para Ağacı](../para-agaci/)."],
    ]))
    b += sec("Zindan ve parti", table(["Komut", "Ne yapar"], [
        ["`/dungeon` · `/dungeons`", "Zindan menüsü."],
        ["`/party`", "Parti menüsünü açar: üyeler, davet, isim verme, ayrılma. Ayrıntı: [Parti](../parti/)."],
        ["`/party invite <oyuncu>`", "Oyuncuyu partine davet eder."],
        ["`/party accept`", "Gelen daveti kabul eder. Davet **60 saniye** geçerli."],
        ["`/party leave`", "Partiden ayrılır."],
        ["`/party kick <oyuncu>`", "Lider olarak üyeyi atar."],
        ["`/party chat`", "Parti sohbetine geçer."],
        ["`/dungeon` · `/dungeon top`", "Zindan menüsü ve zindan sıralaması."],
        ["`/dungeon leave` · `/leave`", "Zindandan çıkar."],
    ]))
    b += callout("warn", "Zindanın içinde",
                 "Zindanda komutların çoğu kapalıdır. Yalnızca `/party`, `/msg`, `/tell`, `/w`, `/r` ve çıkış komutları çalışır.")
    # ZENGIN:komutlar
    b += sec("En çok kullanılan beş komut", ul([
        "`/menu`: Her şeye tek ekrandan ulaşırsın.",
        "`/spawn` ve `/is go`: Merkeze ve adana dönersin.",
        "`/quests`: Günlük görevlerin.",
        "`/shop` ve `/sell`: Alışveriş ve satış.",
        "`/takvim`: Etkinlik saatleri.",
    ]))
    return b


@page("menu-ve-warplar", "Menü ve Warplar",
      "Ana paneldeki bölümler ve ışınlanabileceğin tüm warp noktaları.")
def _():
    b = lead("`/menu` her şeyin başlangıç noktasıdır. Aşağıdaki menülerin altında ortak bir alt çubuk bulunur: **Özellikler Paneli**, **Warp Listesi** ve **Demirci**.")
    b += sec("Ana panel", table(["Bölüm", "İçeriği", "Sayfa"], [
        ["Ada Yöneticisi", "Adanı yönet", "[Ada](../ada/)"],
        ["Kasa Listesi", "Kasaların ödüllerini ve anahtarlarını önizle", "[Kasalar](../kasalar/)"],
        ["Rütbe Paneli", "Rütbelerin avantajları", "[Rütbeler](../rutbeler/)"],
        ["Kit Yöneticisi", "Kitlerin içeriği, ödülünü almak için", "[Kitler](../kitler/)"],
        ["Özel Büyüler", "Rastgele büyü kitabı kutuları", "[Büyüler](../buyuler/)"],
        ["Mağaza", "Ruh küpü mağazası ve diğer mağazalar", "[Mağazalar](../magazalar/)"],
        ["Günlük Görevler", "Görev yap, ödül kazan", "[Günlük Görevler](../gunluk-gorevler/)"],
        ["Oyuncu Ayarları", "Skor tablosu, özel mesajlar, ışınlanma istekleri", "[Komutlar](../komutlar/)"],
    ]))
    b += p("Ana panelin üstünde oyuncu bilgin görünür: adın, seviyen, ruh küpü, Kırmızı Shard ve Shard bakiyen.")
    b += sec("Oyuncu ayarları", p("**Oyuncu Ayarları** menüsünün ikinci sayfasından hile inceleme bildirimlerini ve ışınlanma animasyonunu açıp kapatabilirsin."))
    b += sec("Destek talepleri", p("[plumya.net/support](https://www.plumya.net/support) üzerinden açtığın talep cevaplandığında, oyundaysan sohbette bildirim alırsın. Site adın oyundaki adınla aynı olmalıdır."))
    b += sec("Warplar", table(["Warp", "Komut", "Ne var"], [
        ["Spawn", "`/warp spawn`", "Sunucunun merkezi."],
        ["Zindan", "`/dungeon`", "Zindan menüsü: anahtarla giriş, parti, sıralama. [Zindanlar](../zindanlar/)"],
        ["Kasa", "`/warp crates`", "Kasaların bulunduğu alan. [Kasalar](../kasalar/)"],
        ["Büyü", "`/warp enchant`", "Büyü alanı. [Büyüler](../buyuler/)"],
        ["Balık", "`/warp fish`", "Balık tutma alanı."],
        ["Çiftlik", "`/warp farm`", "Çiftlik bölgesi. [Çiftlik Bölgesi](../cift-bolgesi/)"],
    ]))
    b += callout("info", None, "Demirci için ayrıca warp gerekmez: `/forge` yazman yeterli.")
    b += callout("tip", "Işınlanma animasyonu", "Uzak bir yere ışınlanırken (`/is go`, `/spawn`, `/warp`, `/home`, `/back`) kamera yukarı yükselir, ekran kararır ve hedefte aşağı iner. Kısa mesafeli ışınlanmalarda animasyon oynamaz. Animasyon sırasında bir şey yapman gerekmez.")
    # ZENGIN:menu-ve-warplar
    b += sec("Sık kullanılan kısayollar", ul([
        "`/spawn` merkeze döner, `/warp crates` kasa alanına gider.",
        "`/dungeon` zindan menüsünü açar; demirci için warp gerekmez, `/forge` yeter.",
        "`/is go` adana, `/home` evine, `/back` bir önceki yere götürür.",
    ]))
    b += sec("Sık sorulanlar", details("Işınlanma animasyonunu kapatabilir miyim?", p("Evet. Oyuncu Ayarları menüsünün ikinci sayfasından açıp kapatırsın.")) +
             details("Destek talebime cevap geldiğini nasıl anlarım?", p("plumya.net/support üzerinden açtığın talep cevaplanınca, oyundaysan sohbette bildirim gelir. Site adın oyundaki adınla aynı olmalıdır.")))
    return b


@page("giris-kayit", "Giriş ve Kayıt",
      "Sunucuya ilk girişte sohbete yazarak kayıt ol, sonra şifrenle giriş yap. Hesabın sitede de geçerli.")
def _():
    b = lead("Sunucuya bağlandığında önce bir bekleme alanına düşersin. Kayıt ve giriş **komut yazmadan, sohbete yazarak** yapılır; yazdığın şifreyi kimse göremez. Oyundaki hesabın sitede de aynı şifreyle geçerlidir.")
    b += sec("İlk giriş: kayıt", steps([
        ("Kuralları oku", "Bağlanınca sunucu kuralları sohbete yazılır. Giriş yaparak bu kuralları kabul etmiş sayılırsın."),
        ("Adım 1 · Şifre belirle", "Bir şifre yaz ve Enter'a bas."),
        ("Adım 2 · Şifreni tekrar yaz", "Doğrulamak için aynı şifreyi tekrar yaz. Eşleşmezse 1. adıma dönersin."),
        ("Adım 3 · E-posta", "E-posta adresini yaz. Şifreni unutursan sitede kullanılır; bir e-posta yalnızca bir hesapta kullanılabilir."),
    ]) + p("Kayıt bitince sunucuya aktarılırsın. Aynı kullanıcı adı ve şifreyle **siteye de** giriş yapabilirsin."))
    b += sec("Sonraki girişler", p("Şifreni sohbete yazman yeterli. Sitede hesabın varsa oyunda da aynı şifreyle girersin.") + kv([
        ("Süre", "Kayıt için **3 dakika**, giriş için **1 dakika** süren var; üstteki çubuk kalan süreyi gösterir."),
        ("Yanlış şifre", "**3** yanlış denemede sunucudan atılırsın. Kısa sürede çok kez atılan bağlantı 15 dakika bekletilir."),
        ("Oturum hatırlama", "Aynı internet bağlantısından **12 saat** içinde tekrar girersen şifre sorulmaz."),
        ("Bedrock", "Bedrock (telefon, konsol) oyuncuları da Java oyuncuları gibi sohbete yazarak kayıt olur ve şifreyle giriş yapar."),
    ]))
    b += sec("Şifre kuralları", ul([
        "En az **6**, en fazla **64** karakter.",
        "Boşluk içeremez.",
        "Kullanıcı adınla aynı olamaz.",
        "`123456`, `qwerty`, `sifre` gibi kolay tahmin edilen şifreler kabul edilmez.",
    ]))
    b += callout("warn", "Kullanıcı adının yazımı", "Kullanıcı adın büyük/küçük harfiyle kayıtlıdır. **Xeppto** olarak kayıtlıysan **xeppto** yazarak giremezsin; doğru yazımı sana söylenir.")
    b += callout("info", "Şifreni değiştirmek ya da unutmak", "Şifre değiştirme ve sıfırlama oyunda değil, **sitemizde** yapılır. Sitede değiştirdiğin şifre oyunda anında geçerli olur.")
    b += sec("Desteklenen sürümler", callout("note", None, "Sunucuya **Java 1.21.4 - 26.3** arası sürümlerle girebilirsin. En sorunsuz deneyim için güncel sürümü öneririz."))
    # ZENGIN:giris-kayit
    b += sec("Sık sorulanlar", details("Şifremi unuttum.", p("Şifre değiştirme ve sıfırlama sitede yapılır. Sitede değiştirdiğin şifre oyunda anında geçerli olur.")) +
             details("'Kullanıcı adı yanlış' diyor.", p("Kullanıcı adın büyük/küçük harfiyle kayıtlıdır. Xeppto olarak kayıtlıysan xeppto yazarak giremezsin.")) +
             details("Süre yetmedi, atıldım.", p("Kayıt için 3 dakika, giriş için 1 dakika süren vardır. Çok kez atılırsan bağlantın 15 dakika bekletilir.")) +
             details("Telefondan girebilir miyim?", p("Evet. Bedrock oyuncuları da sohbete yazarak kayıt olur ve şifreyle giriş yapar.")) +
             details("Her seferinde şifre mi yazacağım?", p("Aynı internet bağlantısından 12 saat içinde tekrar girersen şifre sorulmaz.")))
    return b


@page("afk", "AFK Sistemi",
      "5 dakika hareketsiz kalınca otomatik AFK olursun; AFK sunucusunda Ay Jetonu kazanıp AFK Marketi'nde harcarsın.")
def _():
    b = lead("Oyundan uzaklaştığında sunucudan atılmazsın. **5 dakika** hareketsiz kalırsan otomatik olarak AFK moduna geçersin ve AFK sunucusuna aktarılırsın. Beklerken kazandığın **Ay Jetonu**'nu AFK Marketi'nde harcarsın.")
    b += steps([
        ("Otomatik AFK", "5 dakika boyunca hareket etmez, yazmaz ve hiçbir şeyle etkileşime geçmezsen AFK olursun. Ekranda **AFK MODDASIN** yazar."),
        ("AFK sunucusu", "AFK olunca bekleme sunucusuna geçersin. Burada **her dakika 1 Ay Jetonu** kazanırsın (saatte 60)."),
        ("Geri dön", "`/skyblock` yazarak Skyblock sunucusuna dönersin."),
        ("Harca", "`/afkmarket` ya da `/shop` → **AFK Marketi** ile jetonlarını ödüllere çevir."),
    ])
    b += sec("AFK Marketi", p("Fiyatlar Ay Jetonu iledir. Menüde bakiyen ve fiyatlar ay ikonuyla görünür.") + table(["Ürün", "Fiyat (Ay Jetonu)", "Yaklaşık AFK süresi"], [
        ["1.000 Exp", "30", "30 dakika"],
        ["AFK Anahtarı", "50", "50 dakika"],
        ["Rastgele Büyü Kitabı", "80", "1 saat 20 dakika"],
        ["×50 Ruh Küpü", "100", "1 saat 40 dakika"],
        ["25.000 Shard", "100", "1 saat 40 dakika"],
        ["×10 Kırmızı Shard", "150", "2 saat 30 dakika"],
        ["Tomurcuk PlumKasa Anahtarı", "200", "3 saat 20 dakika"],
        ["İnek Spawner", "300", "5 saat"],
        ["Farmer Minion", "400", "6 saat 40 dakika"],
        ["Çiçek PlumKasa Anahtarı", "600", "10 saat"],
        ["Meyve PlumKasa Anahtarı", "1.500", "25 saat"],
    ], num=(1,)), anchor="afk-marketi")
    b += callout("note", None, "Hareket etmek, sohbete yazmak ya da bir şeye tıklamak AFK modunu bitirir. AFK olman seni oyundan atmaz.")
    # ZENGIN:afk
    b += sec("Ne kadar beklersen ne alırsın", p("Saatte 60 Ay Jetonu kazanırsın. Sık hedefler:") + table(["Hedef", "Jeton", "Bekleme"], [
        ["Meyve PlumKasa Anahtarı", "1.500", "25 saat"], ["Farmer Minion", "400", "6 saat 40 dakika"], ["Çiçek PlumKasa Anahtarı", "600", "10 saat"],
        ["25.000 Shard", "100", "1 saat 40 dakika"],
    ]))
    b += sec("Sık sorulanlar", details("AFK olunca sunucudan atılır mıyım?", p("Hayır. AFK olman seni oyundan atmaz.")) +
             details("AFK'dan nasıl çıkarım?", p("Hareket et, sohbete yaz ya da bir şeye tıkla. Skyblock'a dönmek için `/skyblock` yaz.")) +
             details("Jeton nerede harcanır?", p("`/afkmarket` ya da `/shop` → AFK Marketi.")))
    return b


@page("sss", "Sıkça Sorulan Sorular", "Oyuncuların en çok sorduğu sorular ve kısa cevapları.")
def _():
    qa = [
        ("Kırmızı Shard nasıl kazanılır?",
         "Günlük görevlerden (kolay 2, orta 5, zor 7 Kırmızı Shard), Skyblock Pass adımlarından, ejderha etkinliğinden ve madencilik sırasında şansa bağlı **+1 Kırmızı Shard** düşmesinden. Kırmızı Shard, demirhanede çekirdekle birlikte harcanır. Ayrıntı: [Para Birimleri](../para-birimleri/)."),
        ("Ay Jetonu ve farm coinleri ne işe yarar?",
         "**Ay Jetonu** AFK sunucusunda beklerken kazanılır (dakikada 1) ve [AFK Marketi](../afk/#afk-marketi)'nde harcanır. **Farm coinleri** çiftlik bölgesinde ekin kırarken şansa bağlı düşen eşyalardır; `/farm` ile açılan [Farm Marketi](../cift-bolgesi/#farm-marketi)'nde harcanır. Deste, yığın ve keseleri elinde sağ tıklayarak tek coine bozarsın."),
        ("Ruh küpü nedir, nereden gelir?",
         "Yaratık öldürünce şansa bağlı düşen özel para birimidir. Rütbe çarpanı vardır (x1 – x4). Minion, spawner ve büyü almak için harcanır. Ayrıntı: [Ruh Küpü](../ruh-kupu/)."),
        ("Zindan anahtarı nereden alınır?",
         "Kasalardan ve Skyblock Pass adımlarından **Zindan Anahtarı** gelir. Her girişte 1 anahtar harcanır (partide lider öder); zorluk seçimi yoktur, kule yükseldikçe zorlaşır. Ayrıntı: [Zindanlar](../zindanlar/)."),
        ("Çekirdekleri nereden bulurum?",
         "Alev, Yeşil ve Karanlık çekirdekler zindanın kat sandıklarından düşer; derin katlarda şans artar, zindan patronunu yenince üçü de garantidir. Demirhanede silah dövmek için gerekir."),
        ("Zindanda öldüm, ne olur?",
         "Katın başında yeniden doğarsın. Herkesin **3 canı** vardır (her patrondan sonra +1); canın biterse zindandan çıkarsın. Bir seviyeyi **15 dakikada** temizlemen gerekir."),
        ("Bir partiye kaç kişi girebilir?",
         "En fazla **4** kişi. Zindanı parti lideri başlatır ve anahtarı o harcar."),
        ("Kitimi neden alamıyorum?",
         "Bekleme süresi dolmamıştır: Yemek kiti 30 dakika, diğer kitler 7 gün. [Kitler](../kitler/)."),
        ("Rütbe nasıl alınır?",
         "Rütbeler mağaza sitesinden satın alınır. VIP, MVIP ve PVIP rütbeleri kit, açık artırma slotu ve ruh küpü çarpanı verir. [Rütbeler](../rutbeler/)."),
        ("Adama kaç kişi ekleyebilirim?",
         "Başlangıçta **4** kişi. Üye sınırı yükseltmesiyle 8, 16 ve 32'ye çıkar. [Ada Yükseltmeleri](../ada-yukseltmeleri/)."),
        ("Meteor ve ejderha ne zaman?",
         "Meteor Pazartesi ve Perşembe 21:00; ejderha etkinliği Salı ve Cuma 20:00 (GMT+3). Tüm program: `/takvim` ya da [Etkinlik Takvimi](../etkinlik-takvimi/)."),
        ("Bir oyuncuyu nasıl raporlarım?",
         "`/rapor <oyuncu>` yaz, menüden nedeni seç ve onayla. 60 saniyede bir rapor gönderebilirsin, en fazla 3 açık raporun olabilir. [Rapor Sistemi](../rapor/)."),
        ("Neden bir an geri atıldım?",
         "Hile koruması, bağlantın takılınca ya da gecikme olunca seni bir an önceki konuma çekebilir. Bu bir ceza değildir. Tekrar tekrar oluyorsa internet bağlantını kontrol et. [Kurallar ve Hile Koruması](../kurallar/)."),
        ("Şematik (Litematica gibi) mod kullanabilir miyim?",
         "Yapıyı sadece görüntü olarak gösteren modlar yasak değildir. Blokları senin yerine koyan ya da kıran otomasyon yasaktır. [Kurallar](../kurallar/)."),
        ("Neden bazı komutlar “Böyle bir komut yok” diyor?",
         "Sunucu, oyuncuların görmemesi gereken komutları gizler. Kullanabileceğin komutların tamamı [Komut Listesi](../komutlar/) sayfasında."),
    ]
    b = lead("Burada cevabını bulamadığın bir şey varsa arama kutusunu dene (`/` tuşu).")
    for q, a in qa:
        b += details(q, p(a))
    # ZENGIN:sss
    b += sec("Aradığını bulamadın mı?", p("Arama kutusunu dene ( / tuşu) ya da sol menüden ilgili sayfaya bak. Hile ya da kural ihlali gördüysen Rapor Sistemi'ni kullan."))
    return b


@page("kurallar", "Kurallar ve Hile Koruması",
      "Sunucuda yasak olanlar, hile korumasının nasıl çalıştığı ve ceza düzeni.")
def _():
    b = lead("Sunucuda herkes aynı şartlarda oynar. Hile korumamız oyunu **otomatik** denetler; yine de bir şüphen olursa [Rapor Sistemi](../rapor/) ile bize bildirebilirsin.")
    b += sec("Yasak olanlar", table(["Ne", "Örnek"], [
        ["Hile istemcisi ve modları", "Uçma, hız, duvardan geçme, vuruş menzili/otomatik hedefleme (Kill Aura), X-Ray"],
        ["Makro ve otomasyon", "Senin yerine blok koyan ya da kıran araçlar, otomatik farm, otomatik tıklayıcı (autoclicker), bot"],
        ["Bug ve dupe", "Eşya ya da para çoğaltmak, hataları kendi çıkarına kullanmak"],
        ["Sohbet", "Küfür, hakaret, taciz, spam ve reklam"],
        ["Dolandırıcılık", "Takas ve ticarette kandırmak"],
        ["Ada ve yapı bozma", "İzinsiz başkasının adasına zarar vermek"],
    ]))
    b += sec("Serbest olanlar", p("Sadece ekranda **görüntü gösteren** şematik modları (örneğin yapıyı hayalet olarak gösterenler) yasak değildir; blokları sen elinle koyarsın. Yasak olan, blokları **senin yerine** koyan ya da kıran otomasyondur."))
    b += sec("Hile koruması nasıl çalışır?", p("Koruma, hareketini ve hareket etme şeklini sunucudaki oyun kurallarıyla karşılaştırır. Bir kural dışılık görürse seni önce **geri çeker**, tekrarlarsa yetkililere uyarı gider.") + kv([
        ("Geri çekilme", "Bir an olduğun yere geri atılabilirsin. Bağlantın takılırsa ya da internetin dalgalanırsa bu normaldir; ceza anlamına gelmez."),
        ("Otomatik ban yok", "Koruma kimseyi kendi başına banlamaz. Ağır ve tekrarlayan durumlarda oyundan **atılabilirsin**; ban kararını her zaman bir yetkili verir."),
        ("Yetkililer görür", "Uyarılar ve geçmiş kayıtlar yetkililere gösterilir; her şüpheli durum insan gözüyle de incelenir."),
    ]))
    b += sec("Ceza düzeni", table(["Basamak", "Ne olur"], [
        ["Uyarı", "Sohbet ve davranış ihlallerinde ilk adım."],
        ["Susturma", "Sohbet kurallarını tekrar çiğneyenler için süreli."],
        ["Atılma", "Hile şüphesi yüksekse ya da tekrarlıysa oyundan atılırsın."],
        ["Uzaklaştırma (ban)", "Hile, bug ve ağır ihlallerde süreli ya da kalıcı. Tekrarda süre uzar."],
    ]))
    b += callout("tip", "Haksız bir ceza mı aldın?", "Bir yetkiliye ulaşıp durumu anlat. Takılma ya da bağlantı sorunu yüzünden olduysa kayıtlara bakılır.")
    # ZENGIN:kurallar
    b += sec("Kısaca", ul([
        "Yasak olan, senin yerine blok koyan ya da kıran otomasyondur; yalnızca görüntü gösteren şematik modları serbesttir.",
        "Hile koruması kimseyi tek başına banlamaz; ban kararını her zaman bir yetkili verir.",
        "Kuralı çiğneyeni `/rapor <oyuncu>` ile bildir.",
    ]))
    b += sec("Sık sorulanlar", details("Sürekli geri çekiliyorum, ceza mı?", p("Bağlantın takılıyorsa ya da internetin dalgalanıyorsa bu normaldir; ceza anlamına gelmez.")) +
             details("Haksız ceza aldım.", p("Bir yetkiliye ulaşıp durumu anlat. Takılma ya da bağlantı sorunu yüzünden olduysa kayıtlara bakılır.")) +
             details("Ceza düzeni nasıl işler?", p("Uyarı, susturma, atılma ve uzaklaştırma (ban) sırasıyla; tekrarda süre uzar.")))
    return b
