"""BoxPvP sayfaları. Tablolar boxpvp_veri.py'den gelir (plumbox-source/tools/wiki_veri.py üretir); metindeki sayılar elle yazılır."""
from lib import *
from boxpvp_veri import *

PAGES = []


def page(slug, title, desc):
    def deco(fn):
        PAGES.append({"slug": slug, "title": title, "desc": desc, "body": fn()})
        return fn
    return deco


@page("boxpvp", "BoxPvP'ye Başlangıç", "Blok kaz, jetona çevir, ekipmanını 20 seviye yükselt ve güvenli bölgenin dışında savaş.")
def _():
    b = lead("BoxPvP'de herkes aynı haritada kazar ve savaşır. Kazdığın blokları **jetona** çevirir, jetonla ekipmanını yükseltirsin. Güvenli bölgenin dışında herkes sana vurabilir; ölürsen üstündeki bloklar, jetonlar ve eşyalar seni öldürene geçer.")
    b += sec("Nasıl oynanır", steps([
        ("Bal Madeni'ni kaz", "Spawn'ın iki yanında birer Bal Madeni var ve ikisi de güvenli bölgede. Kırdığın blok yere düşer gibi çıkar ve envanterine çekilir. Başkası alamaz."),
        ("Blokları çevir", "Madenin yanındaki ustaya sağ tıkla. Blokların **jetona** ve **paraya** dönüşür. 1 jeton için gereken blok sayısı ustanın üstünde yazar."),
        ("Ekipmanını yükselt", "Spawn'daki **Demirci**'ye git ya da `/demirci` yaz. Yedi parçanın her birini ayrı ayrı yükseltirsin."),
        ("Değerli madenlere git", "Bütün madenler baştan açık. `/bolge` ile istediğine ışınlan. Uzak madenler daha az blokla jeton verir ama orada PvP açıktır."),
        ("Kazandığını sakla", "Jetonunu ve bloklarını üstünde taşıma. Spawn'a dönüp ender sandığına, domuzuna ya da demirciye yatır."),
        ("Savaş", "Oyuncu öldürdükçe rütben yükselir ve öldürdüğünün üstündekiler sana geçer."),
    ]))
    b += sec("Para ve jeton", table(["", "Jeton", "Para"], [
        ["Nereden gelir", "Maden ustaları, kasalar, rütbe ödülleri", "Maden ustaları, kasalar, hazine blokları, kelle avı"],
        ["Ne alır", "Ekipman seviyesi ve onarım", "Market, shulker, domuz sayfası, kelle ödülü"],
        ["Nerede durur", "**Eşyadır**, envanterinde durur", "Hesabında durur"],
        ["Ölünce", "Üstündeki jetonlar öldürene geçer", "Kaybolmaz"],
    ]) + p("Tek çeşit jeton var: hangi madenden gelirse gelsin hepsi aynı işe yarar. Skyblock'taki paran ve eşyaların BoxPvP'ye gelmez, buradakiler de Skyblock'a gitmez."))
    b += sec("İlk 10 dakika", p("Yeni oyuncu ilk **10 dakika** korumalıdır: kimse sana vuramaz ve başına ödül konamaz. Birine vurursan koruman hemen biter."))
    b += callout("tip", "İlk hedefin", "İlk seviyeler çok ucuzdur: yedi parçayı 5. seviyeye getirmek toplam **49 jeton** tutar. Bunu Bal Madeni'nde, hiç risk almadan toplayabilirsin.")
    b += sec("Spawn'da neler var", table(["Yer", "Ne işe yarar"], [
        ["**Bal Madenleri**", "Güvenli bölgedeki iki maden."],
        ["**Demirci**", "Ekipman yükseltme ve onarım. [Ekipman](../boxpvp-ekipman/)"],
        ["**Market**", "Yemek, savaş eşyası, iksir ve güçlendirme. [Market](../boxpvp-market/)"],
        ["**Kitler**", "Ücretsiz yiyecek, havai fişek ve altın elma."],
        ["**Sarraf**", "Üstündeki jeton ve bloklar, bütün madenlerin kurları."],
        ["**Shulker**", "Para ile renkli shulker kutusu."],
        ["**Lonca Gücü**", "Loncanın seviyesi, güçleri ve haftalık yarış. [Lonca](../boxpvp-lonca/)"],
        ["**Haftalık Sezon · Kelle Avı · Günlük Kasa · Düello**", "Doğduğun yerin hemen önündeki dört karakter."],
        ["**Kasalar**", "Anahtarla açılan beş kasa. Sol tık içini gösterir. [Kasalar](../boxpvp-kasalar/)"],
        ["**Ender sandıkları**", "Eşyalarını ölümden korur, herkese açıktır."],
    ]))
    b += sec("Uçmak", p("Bütün göğüslükler aynı zamanda **kanattır**. Havadayken tekrar zıpla, havai fişekle hızlan. Düşme hasarı yoktur. Savaştayken havai fişek kullanılamaz."))
    b += sec("Komutlar", table(["Komut", "Ne yapar"], [
        ["`/spawn`", "Güvenli bölgeye döner."], ["`/bolge` · `/maden`", "Madenler ve ışınlanma."],
        ["`/demirci` · `/ekipman`", "Ekipman yükseltme ve onarım."], ["`/jeton`", "Üstündeki jeton ve bloklar, maden kurları."],
        ["`/kit` · `/market`", "Kitler ve market."], ["`/kasa`", "Kasalar, anahtarların ve çıkma şansları."], ["`/gunluk`", "Günlük kasa."],
        ["`/domuz` · `/pv`", "Uçan depo domuzun."], ["`/ec`", "Ender sandığın, güvenli bölgenin her yerinde (VIP ve üstü)."],
        ["`/rutbe`", "Savaş rütben ve ödüller."], ["`/sezon`", "Haftalık sezon sıralaman."], ["`/kelle`", "[Kelle Avı ve hafta sonu zincirleme av](../boxpvp-savas/#kelle-avi)."], ["`/duello <oyuncu>`", "1'e 1 düello."],
        ["`/savas`", "Bölge savaşları ve bölge sahipleri."], ["`/atlantida`", "Atlantida madeni."], ["`/lonca` · `/loncagucu`", "Lonca menüsü ve BoxPvP'deki lonca güçleri."],
        ["`/stats` · `/istatistik`", "Kendi istatistiklerini aç. Başka bir oyuncunun istatistikleri için Shift basılıyken ona sağ tıkla."],
        ["`/siralama`", "Rütbe puanı, öldürme, ekipman gücü, kırılan blok ve Kelle Avcıları kategorilerinde ilk 10."], ["`/quests` · `/gorevler`", "Sana özel ve ortak görevler."], ["`/oy`", "Oy ver, Oy Kasası anahtarı kazan."],
    ]) + p("Işınlanmak için **5 saniye** kıpırdamadan beklersin. Madenlere yalnız güvenli bölgeden ışınlanabilirsin. Savaştayken hiçbir komut çalışmaz."))
    b += sec("Sık sorulanlar", details("Öldüm, ekipmanım gitti mi?", p("Hayır. Zırhın, kılıcın, kazman ve baltan sana bağlıdır, düşmez. Geçerli bir PvP ölümünde kazma ve balta dahil yedi parçanın gücü bir seviye düşebilir. Demircide hepsini birlikte onarırsın. Ayrıntı: [Savaş](../boxpvp-savas/#olunce-ne-olur).")) +
             details("Jetonlarım nerede birikiyor?", p("Jeton gerçek bir eşyadır, envanterinde durur. Ölünce kaybetmemek için ender sandığına ya da domuzuna koy.")) +
             details("Envanterim doldu, ne yapayım?", p("Envanterin doluyken blok kırılmaz, yani blok boşa gitmez. Madenin yanındaki ustaya sağ tıklayıp blokları çevir.")) +
             details("VIP daha güçlü ekipman alır mı?", p("Hayır. Rütbe kitleri yiyecek, havai fişek, altın elma ve ücretsiz onarım verir, ekipman vermez.")) +
             details("Afk kalınca ödül var mı?", p("Hayır. BoxPvP'de ödüller oynayarak kazanılır.")))
    return b


@page("boxpvp-madenler", "Madenler, Hazine ve Akşam Bonusu", "Bütün madenlerin jeton kurları ve paraları, hazine bloğu ve her akşamki 2 kat para saati.")
def _():
    b = lead("Bütün madenler ilk andan itibaren herkese açıktır. Aradaki fark **kur**: değerli madenlerde daha az blok 1 jeton eder.")
    b += sec("Jeton madenleri", table(["Maden", "Bölge", "1 jeton için blok", "Blok başına para", "PvP"], MADEN, num=(2, 3)) +
             p("Maden, **60 saniyede** bir ya da bloklarının dörtte biri kaldığında hemen dolar. Dolarken içindeysen kenarına çıkarılırsın."))
    b += sec("Para madenleri", p("Bu dört maden jeton vermez ama blok başına en çok parayı onlar verir. Hepsinde PvP açıktır.") + table(["Maden", "Blok başına para"], YAN, num=(1,)))
    b += sec("Blokları çevirmek", p("Madenin yanındaki ustaya sağ tıkla. Üstündeki **bütün** madenlerin blokları birden çevrilir, yani hangi ustaya gittiğin fark etmez.") + kv([
        ("Örnek", "Üstünde 400 Sarı Maden bloğu var. 192 blok 1 jeton eder: **2 jeton** ve 384 bloğun parası olarak **768 para** alırsın, 16 blok üstünde kalır."),
        ("Artan bloklar", "1 jetona yetmeyen bloklar silinmez, sende kalır. Bir sonraki turda kullanırsın."),
        ("Farklı madenler", "Farklı madenlerin blokları birbirine eklenmez, her tür kendi kuruyla hesaplanır."),
    ]))
    b += sec("Hangi madene gitmeli", table(["Durumun", "Öneri"], [
        ["Yeni başladın", "**Bal Madeni**: kuru en düşük ama güvenli bölgede."],
        ["Risk almak istiyorsun", "**Kırmızı** ya da **Pembe**: 128 blok 1 jeton."],
        ["Ekipmanın iyi", "**Eflatun, Mor, Yeşil, Açık Yeşil, Beyaz**: 96 blok 1 jeton."],
        ["Güçlüsün ya da loncanlasın", "**Asgard Altını, Hades Netherite, Atlantida Buzu**: 64 blok 1 jeton. En kalabalık yerler de buralar."],
        ["Paraya ihtiyacın var", "**Elmas** (14) ve **Zümrüt** (10)."],
    ]))
    b += sec("Hazine bloğu", p("Maden dolarken her bloğun **2.000'de 1** ihtimalle yerine parlak bir **hazine bloğu** çıkar. Etrafında parıltı olur. İlk kıran ödülü alır; bulunana kadar maden yenilense de yerinde bekler.") + table(["İçinden çıkabilecekler", "Şans"], HAZINE, num=(1,)))
    b += sec("Akşam 2 kat para", p("Her akşam **20:00 - 22:00** arasında (Türkiye saati) kırdığın her bloğun para değeri **o anda bir kez daha** hesabına eklenir. Blokları ustaya götürünce normal parasını da alırsın.") +
             callout("note", None, "Bonus kırarken işler, çevirirken değil. Gündüzden blok biriktirip akşam çevirmek fazladan para kazandırmaz."))
    b += sec("2 kat para güçlendirmesi", p("Marketten ya da kasalardan gelen **2 kat para**, ustaların verdiği parayı süresi boyunca ikiye katlar. Jetonu artırmaz. Süren varken yenisini alırsan üstüne eklenir. Akşam bonusuyla birlikte çalışır."))
    b += sec("Sık sorulanlar", details("Başkası kırdığım bloğu alabilir mi?", p("Hayır. Kırdığın blok yalnız sana görünür ve sana gelir.")) +
             details("Madene nasıl hızlı giderim?", p("Güvenli bölgede `/bolge` yaz, madeni seç, 5 saniye kıpırdama. Uçarak da gidebilirsin.")) +
             details("Blok parası bölge sahibine göre değişir mi?", p("Para değişmez, ama bölgenin sahibi olan loncanın üyeleri o bölgede **%10** ihtimalle fazladan blok alır. Bkz. [Bölge savaşı](../boxpvp-lonca/#bolge-savasi).")))
    return b


@page("boxpvp-ekipman", "Ekipman ve Demirci", "Yedi parça, 20 seviye: bütün jeton fiyatları, seviye farkının gücü ve onarım.")
def _():
    b = lead("Yedi parçan var: kask, göğüslük, pantolon, bot, kılıç, kazma ve balta. Her biri **1'den 20'ye** kadar ayrı ayrı yükselir. Sıra zorunlu değil; istersen önce yalnız kılıcını büyütebilirsin.")
    b += sec("Seviye fiyatları", table(["Seviye", "Görünüş", "Bir parça", "Yedi parça", "Baştan buraya toplam"], SEVIYE, num=(0, 2, 3, 4)) + p("Fiyatlar **jeton** olarak yazılıdır. Bir parçanın fiyatı yalnız o parçanın bir sonraki seviyesine bağlıdır. Yedi parçayı 20. seviyeye getirmek toplam **13.174 jeton** tutar. 18. seviyeden sonra zırh altın, kırmızı ve mavi işlemeler alır."))
    b += sec("Hangi parça ne sağlar", table(["Parça", "Etkisi"], [
        ["**Kılıç**", "Vuruş gücün. Yay ve arbaletin gücü de kılıcının seviyesinden hesaplanır."],
        ["**Kask, göğüslük, pantolon, bot**", "Dördünün **ortalaması** savunmandır."],
        ["**Kazma, balta**", "Eşya açıklamasında Verimlilik değerini görürsün. Bu değer en az 3, daha yüksek güçlerde parçanın güncel gücüne eşittir. Balta ile vurursan onun seviyesi geçerlidir."],
        ["**Göğüslük**", "Her seviyede aynı zamanda kanattır."],
    ]))
    b += sec("Seviye farkı ne kadar eder", p("Silahının seviyesi ile rakibinin zırh ortalaması karşılaştırılır. Her seviye farkı yaklaşık **%6** hasar demektir.") + table(["Silahın rakibin zırhına göre", "Verdiğin hasar"], [
        ["10 seviye yüksek", "1,79 kat"], ["5 seviye yüksek", "1,34 kat"], ["3 seviye yüksek", "1,19 kat"], ["Aynı", "1 kat"], ["3 seviye düşük", "0,84 kat"], ["5 seviye düşük", "0,75 kat"], ["10 seviye düşük", "0,56 kat"],
    ], num=(1,)) + p("Fark ne kadar büyük olursa olsun hasar en çok **2,75 kata** çıkar, en az **0,35 kata** iner."))
    b += sec("Onarım", p("Geçerli bir PvP ölümünde yedi parçan birlikte **1 seviye hasar** alır. En çok **3 seviye** hasar birikir. Hiçbir parçanın gücü 1’in altına inmez. Demircide her onarım, bütün parçaların ortak hasarını bir azaltır.") +
             p("Örneğin 8. seviye kazman bir hasar alınca **Güç 7** ve **Verimlilik 7** ile çalışır. Onarırsan ikisi de 8 olur. Önce yükseltirsen kazmanın asıl seviyesi 9, gücü 8 olur. Hasarı da onarınca 9 güce ulaşırsın.") +
             p("Demirci, yedi parçanın asıl seviyelerinin ortalamasını en yakın tam sayıya yuvarlar. Bir onarım, o seviyenin tek parça fiyatının yaklaşık %70’i kadar jeton tutar.") + table(["Yedi parçanın ortalama seviyesi", "Bir seviye onarım (jeton)"], ONARIM, num=(0, 1)) +
             p("**Ücretsiz onarım hakkın** varsa önce o kullanılır. Hak kasalardan, günlük kasadan, marketten ve lonca gücünden gelir. VIP kitleri de kit alınırken onarım yapar."))
    b += sec("Seviye ödülleri", p("Yedi parçanın **hepsi** ilk kez **5, 8, 11, 14, 17 ve 20.** seviyeye ulaşınca birer **Meyve Kasası anahtarı** alırsın."))
    b += callout("tip", None, "Savaşmayı seviyorsan önce kılıcı ve zırhı, sakin kazmak istiyorsan önce kazmayı yükselt. Ama seviye ödülü için yedi parçanın da aynı seviyeye gelmesi gerekir.")
    return b


@page("boxpvp-savas", "Savaş Kuralları", "Güvenli bölge, savaş etiketi, ölünce ne kaybedersin, kelle avı ve düello.")
def _():
    b = lead("Güvenli bölgenin dışında her yerde savaş açıktır. Lonca arkadaşına ve ilk 10 dakikasındaki yeni oyunculara vuramazsın.")
    b += sec("Savaş etiketi", p("Birine vurunca ya da vurulunca **15 saniye** savaşta sayılırsın. Her vuruş süreyi baştan başlatır. Bu sürede:") + ul([
        "Komut kullanamaz, ışınlanamazsın.", "Havai fişekle uçamazsın.", "Ender sandığını, domuzunu, shulkerini ve kasaları açamazsın; NPC'ler de cevap vermez.", "**Oyundan çıkarsan ölürsün** ve üstündekiler rakibine geçer.",
    ]))
    b += sec("Ölünce ne olur", kv([
        ("Geçenler", "Üstündeki **her şey**: bloklar, jetonlar, altın elmalar, iksirler, shulker ve içindekiler. Hepsi doğrudan seni öldürenin envanterine girer; sığmayanlar yere düşer ve 30 saniye yalnız onundur."),
        ("Kalanlar", "Yedi ekipman parçan, paran, anahtarların, rütben, ender sandığındaki ve domuzundaki eşyalar."),
        ("Ekipman", "Geçerli bir PvP ölümünde kazma ve balta dahil yedi parçanın gücü bir seviye düşebilir. En çok üç seviye hasar birikir. [Onarım](../boxpvp-ekipman/#onarim) demircide."),
        ("Kendi kendine ölürsen", "Ekipmanın zayıflamaz ama üstündekiler yere düşer."),
    ]))
    b += sec("Güçsüz oyuncu koruması", p("Öldürenin ekipman ortalaması seninkinden **6 ya da daha fazla** seviye yüksekse ekipmanın zayıflamaz. Öldüren de bu ölümden rütbe puanı, sezon puanı, lonca XP'si ve kelle ödülü almaz. Aynı kişiyi **10 dakika** içinde tekrar öldürmek de sayılmaz."))
    b += sec("Eşyalarını güvende tut", table(["Yer", "Nasıl açılır", "Ölünce"], [
        ["**Ender sandığı**", "Spawn'daki sandıklar herkese açık. VIP ve üstü `/ec` ile de açar.", "Güvende"],
        ["**Depo domuzu**", "`/domuz` ya da `/pv`. İlk sayfa bedava.", "Güvende"],
        ["**Shulker**", "Elindeyken sağ tık.", "Üstündeyse içindekilerle birlikte gider"],
    ]) + p("Ender sandığı ve domuz yalnız **güvenli bölgede** açılır."))
    b += sec("Kelle Avı", p("**10 aktif oyuncu** ve uygun bir hedef olduğunda av başlar. Ekranın üstündeki çubukta hedefi, ödülü ve kalan süreyi görürsün. `/kelle` menüsünde kırmızı kafatasına tıklayarak hedefin bölgesini, ödül artışını ve sonraki parlamayı güncelleyebilirsin. Hedefin kafası toplam ödülü, kum saati son beş sonucu gösterir.") +
             p("Hedef, en az **10 dakikadır** çevrimiçi olan, koruması bitmiş ve PvP alanındaki oyuncular arasından rastgele seçilir. AFK olanlar, yöneticiler, görünmez oyuncular ve son iki avda hedef olanlar kuraya girmez.") +
             p("Ödül **10.000 para** ile başlar ve her dakika **2.500** artarak en fazla **50.000** olur. Hedefi geçerli bir vuruşla öldürürsen ödülü sunucu öder. Hedefin bakiyesi korunur.") +
             table(["Av süresi", "Normal avda dönem başı ödülü", "Hedef ne kadar görünür?"], [
                ["0–2 dk", "10.000", "Parlama yok"],
                ["2–5 dk", "15.000", "30 saniyede bir 3 saniye"],
                ["5–10 dk", "22.500", "30 saniyede bir 5 saniye"],
                ["10–15 dk", "35.000", "20 saniyede bir 5 saniye"],
                ["15–16 dk", "47.500", "15 saniyede bir 8 saniye"],
                ["16–20 dk", "50.000", "15 saniyede bir 8 saniye"],
             ], num=(1,)) +
             p("Hedefsen parlamadan 3 saniye önce uyarı alırsın. Parladığında yakındaki oyuncular seni duvarların arkasından görebilir. **20 dakikanın tamamını** hedef olarak geçirip hayatta kalırsan **25.000 para ve 1 Meyve anahtarı** kazanırsın. Sonradan hedef olduysan para payın hedef kaldığın süreyle orantılıdır. Örneğin son 10 dakikayı oynarsan 12.500 para alırsın.") +
             p("Hafta içi geçerli bir öldürme avı bitirir. İki etkinlik arasında **15 dakika** beklenir. Aktif oyuncu sayısı bir dakika boyunca 6’nın altında kalırsa av duraklar. 6 aktif oyuncuya ulaşınca devam eder."))
    b += sec("Hafta sonu zincirleme av", p("Türkiye saatine göre cumartesi ve pazar başlayan avlarda hedefi öldürünce ödülü hemen alırsın. Hedef olmaya uygunsan avcılar bu kez seni arar. Her geçerli öldürmede sonraki ödüle **5.000 para** eklenir. Dakikalık artış sürer ve üst sınır yine 50.000’dir.") +
             callout("tip", None, "Dördüncü dakikada hedefi avlarsan 20.000 para kazanırsın. Yeni hedef olduğunda başına 25.000 para konur. Avın kalan 16 dakikası devam eder."))
    b += sec("Hedef değişirse", ul([
        "Hedef oyundan çıkar, AFK kalır veya güvenli bölgeden 15 saniye içinde dönmezse ödül ve süre korunur. Yeni hedefe 15 saniye hazırlık süresi verilir. Oyundan ayrılan hedef aynı avda tekrar seçilmez.",
        "Savaş sırasında çıkış ölüm sayılır. Geçerli bir saldırgan varsa ödül ona gider. Geçerli bir avcı yoksa ödül yeni hedefe geçer.",
        "Aynı IP’den oynayan hesaplar, aynı loncanın üyeleri, aşırı güç farkı ve 10 dakika içinde aynı kişiyi tekrar öldürmek etkinlik ödülü kazandırmaz.",
        "`/stats` menüsünde avladığın hedefleri, kurtuluşlarını, toplam etkinlik kazancını, en yüksek kelle ödülünü ve hayatta kalma rekorunu görebilirsin. `/siralama` içindeki Kelle Avcıları listesi avlanan hedef sayısına göre sıralanır.",
    ]))
    b += sec("Oyuncuya ödül koymak", p("Bir oyuncunun başına para koyabilirsin. Oyuncu aynı zamanda etkinliğin hedefiyse geçerli bir avda iki ödülü birlikte alırsın.") + steps([
        ("Ödülü koy", "`/kelle <oyuncu> <miktar>` yaz. En az **1.000 para**. Oyuncu o anda BoxPvP'de olmalı."),
        ("Ödül büyür", "Aynı kişinin başına herkes ekleyebilir; bir kellede en çok **1.000.000 para** birikir. Her ekleme sohbette duyurulur."),
        ("Avla", "`/kelle` listesinden kimin başında ne kadar olduğunu ve çevrimiçi olup olmadığını gör, sonra güvenli bölgenin dışında yakala."),
    ]) + p("Ödül, oyuncu çıksa da sunucu yeniden başlasa da durur. Aynı bağlantıdaki hesabın ya da 10 dakika kuralına takılan bir öldürme ödülü almaz, kelle durmaya devam eder. Kendine veya yeni oyuncu koruması devam eden birine ödül koyamazsın."))
    b += sec("Düello", p("Riske girmeden dövüşmek için ayrı bir arenada 1'e 1 maç yaparsın. Bitince envanterin, canın ve yerin aynen geri gelir.") + table(["Komut", "Ne yapar"], [
        ["`/duello <oyuncu>`", "PvP tipini, arenayı ve tur sayısını seçip davet edersin. Rakibin 30 saniyesi var."], ["`/duello kabul` · `/duello reddet`", "Gelen davete cevap."],
        ["`/duello izle <oyuncu>` · `/duello ayril`", "Süren maçı izler, izlemeyi bırakır."], ["`/duello duzen`", "Kit eşyalarının dizilişi."], ["`/duello istatistik`", "Maç geçmişin."],
    ]) + p("BoxPvP'de bahis yoktur; düello rütbe puanı, sezon ve görev saymaz. Savaştayken davet kabul edilmez. PvP tiplerinin tam listesi: [Düello](../duello/#pvp-tipleri)."))
    b += sec("Sık sorulanlar", details("Güvenli bölgeye kaçınca kurtulur muyum?", p("Güvenli bölgede kimse sana vuramaz. Ama savaş etiketin bitene kadar komut kullanamaz ve sandık açamazsın, çıkarsan da ölürsün.")) +
             details("Düşünce ölür müyüm?", p("Düşme ve duvara çarpma hasarı yoktur. Haritadan aşağı düşersen savaşta değilsen spawn'a ışınlanırsın.")) +
             details("Örümcek ağı ne işe yarar?", p("Rakibin ayağının dibine koyarsan yavaşlar. 10 saniye sonra kaybolur. Güvenli bölgeye ve madenlerin içine konmaz.")))
    return b


@page("boxpvp-rutbeler", "Savaş Rütbeleri ve Haftalık Sezon", "Acemi'den Ölümsüz'e on rütbe, ödülleri ve her hafta sıfırlanan kişisel sıralama.")
def _():
    b = lead("Oyuncu öldürdükçe puan toplar, rütbe atlarsın. Rütben sohbette ve oyuncu listesinde adının yanında görünür. Haftalık sezon ise her Pazar sıfırlanır: herkes yeniden eşit başlar.")
    b += sec("Rütbeler", table(["Rütbe", "Gereken puan", "Ödül"], RUTBE, num=(1,)) + p("Her ödülü bir kez alırsın. **Puan ölünce düşmez.** Rütbe ödül ve unvan verir, güç vermez. Durumunu `/rutbe` ile görürsün."))
    b += sec("Puan nasıl gelir", table(["Ne yapınca", "Puan"], [["Oyuncu öldürme", "10"], ["Öldürdüğün kişinin rütbesi seninkinden yüksekse", "+5"], ["5 ve üstü seri yapmış birini öldürme", "+5"]], num=(1,)) +
             p("Aynı kişi **10 dakikada bir** sayılır. Ekipmanı ortalama 6 seviye ve daha fazla geride olan oyuncu puan vermez."))
    b += sec("Haftalık sezon", p("İki ayrı liste var: **haftanın en çok kazanları** ve **haftanın en çok öldürenleri**. Lonca gerekmez, herkes kendiliğinden katılır. Sezon her **Pazar 21:00**'de (Türkiye saati) biter ve yenisi başlar.") + table(["Sıra (her iki listede)", "Ödül"], [
        ["1.", "3 Meyve anahtarı"], ["2.", "2 Meyve anahtarı"], ["3.", "1 Meyve anahtarı"], ["4. - 10.", "1 Çiçek anahtarı"]]) + kv([
        ("En az ne gerekir", "Kazı listesinde **10.000 blok**, savaş listesinde **20 öldürme**. Altında kalan ilk 10'da olsa da ödül almaz."),
        ("İki listede birden", "İkisinde de dereceye girersen iki ödülü de alırsın."),
        ("Çevrimdışıysan", "Ödülün BoxPvP'ye bir sonraki girişinde gelir."),
        ("Nereden bakılır", "`/sezon`, spawn'daki Haftalık Sezon karakteri ve oyuncu tablosu."),
    ]))
    b += sec("Sıralamalar", p("`/siralama` menüsünde dört kalıcı liste var: rütbe puanı, öldürme, ekipman gücü ve kırılan blok. Spawn'daki tablo bunları haftalık listeler ve başına ödül konanlarla birlikte sırayla gösterir."))
    return b


@page("boxpvp-lonca", "Bölge Savaşı, Lonca Gücü ve Atlantida", "Her saat başı bölge savaşı, lonca seviyesinin BoxPvP'deki güçleri, haftalık yarış ve günlük Atlantida madeni.")
def _():
    b = lead("Loncan Skyblock'taki loncanla **aynıdır**. BoxPvP'de oynadıkça ona XP kazandırır, seviyesi yükseldikçe BoxPvP'de ek güçler açarsınız.")
    b += sec("Bölge savaşı", p("Her **saat başı** beş bölgeden birinin madeninde başlar ve **10 dakika** sürer: Mısır, Olimpos, Midgard, Helheim, Zirve. 5 dakika önce sohbette duyurulur. Katılmak için bir loncada olman gerekir.") + steps([
        ("Alana gir", "`/savas` ile yerini gör. Alan, parlayan çerçeveyle gösterilir ve madenin 6 blok dışına kadar uzanır."),
        ("Tek başınıza tutun", "Alanda yalnız senin loncan varken süreniz işler. Başka lonca girince durur."),
        ("Kazanın", "Toplam **3 dakika** tutan lonca hemen kazanır. Süre biterse en çok tutan kazanır; en az 30 saniye gerekir."),
    ]) + kv([
        ("Loncanın kazancı", "O bölgenin madenlerinde üyeleriniz **%10** ihtimalle fazladan blok alır. Bölge, yeni bir savaşa kadar, en çok 24 saat sizde kalır."),
        ("Senin kazancın", "Alanda en az 30 saniye kaldıysan **1 Zafer anahtarı**. Bölge savaşı ve Atlantida'dan günde toplam en çok 4."),
        ("Lonca XP'si", "Rakip varken 100, rakip gelmeden alınan bölge için 20."),
    ]))
    b += sec("Lonca XP'si nasıl gelir", table(["Ne yapınca", "XP"], [["Oyuncu öldürme", "5"], ["Düşman loncadan oyuncu öldürme", "10"], ["5 ve üstü seriyi bozma", "+5"], ["Her 3.000 blok", "5"], ["Bölge savaşı kazanma", "100"], ["Rakipsiz bölge alma", "20"]], num=(1,)))
    b += sec("Lonca güçleri", p("Güçler yalnız BoxPvP'de geçer ve loncanın bütün üyelerine açıktır. `/loncagucu` ile ya da spawn'daki Lonca Gücü karakterinden görürsün.") + table(["Lonca seviyesi", "Güç"], GUC, num=(0,)) +
             p("Aynı türden yalnız **en yükseği** geçerlidir, toplanmaz. Loncaya yeni giren üyeye güçler **24 saat** sonra açılır."))
    b += sec("Haftalık lonca yarışı", p("BoxPvP'de loncana kazandırdığın XP, yarışta puan da sayılır. Yarış her **Pazar 21:00**'de biter. Sıralama spawn'daki tabloda ve `/loncagucu` menüsündedir.") + table(["Sıra", "Üyelere ödül"], [["1. lonca", "3 Meyve anahtarı"], ["2. lonca", "2 Meyve anahtarı"], ["3. lonca", "1 Meyve anahtarı"]]) + kv([
        ("Şartın", "Ödül için o hafta loncana en az **25 puan** kazandırmış olman gerekir."),
        ("Puan hesabı", "Her loncanın en çok puan getiren **5 üyesi** ve kazandığı savaşlar sayılır. Yani kalabalık olmak tek başına yetmez."),
        ("Yeni üye", "Loncaya giren üye ilk 24 saat puan toplayamaz."),
        ("Çevrimdışıysan", "Anahtarın BoxPvP'ye bir sonraki girişinde gelir."),
    ]))
    b += sec("Atlantida", p("Her gün **18:30** ve **21:30**'da (Türkiye saati) buz kıyısında büyük bir maden **10 dakikalığına** ortaya çıkar. Buradaki her blok **2 Atlantida Buzu** verir: 64 buz 1 jetondur, yani oyundaki en hızlı jeton buradadır. `/atlantida` ile yanına ışınlanırsın. Lonca gerekmez, PvP açıktır.") +
             table(["Sıra", "Ödül"], [["En çok kazan ilk 3 kişi", "1 Zafer anahtarı"], ["En az 100 blok kazan diğer herkes", "1 Tomurcuk anahtarı"]]) + callout("tip", None, "Başlamadan önce envanterini boşalt. Doluyken blok kıramazsın."))
    return b


@page("boxpvp-kasalar", "Kasalar ve Günlük Kasa", "Altı kasanın içeriği ve şansları, anahtarların nereden geldiği, anahtar takası ve seri.")
def _():
    b = lead("Beş kasa anahtarla, **Günlük Kasa** ise anahtarsız açılır. Anahtarların hesabında durur: ölünce kaybolmaz, envanterinde yer kaplamaz.")
    b += sec("Kasa nasıl açılır", ul(["Spawn'daki kasaya **sağ tık**: açar ve 1 anahtar harcar.", "**Sol tık**: içindekileri ve çıkma şanslarını gösterir.", "`/kasa`: bütün kasaları, anahtar sayılarını ve nereden geldiklerini gösterir."]) +
             p("Şerit yavaşlayıp durunca ortadaki ödül senindir. Menüyü kapatsan da açılış sürer ve ödülün gelir; beklemeden işine dönebilirsin. Açmak için envanterinde en az **2 boş yer** olmalı. Savaştayken kasa açılmaz."))
    b += sec("Günlük Kasa", p("**Anahtar gerekmez.** Günde bir açılır, **gece 00:00**'da (Türkiye saati) yenilenir. `/gunluk` yaz ya da spawn'daki Günlük Kasa karakterine tıkla.") + table(["Ödül", "Temel şans", "Nadir"], GUNLUK, num=(1,)) +
             p("**Seri:** her gün açarsan nadir ödüllerin şansı gün başına %2 artar (en çok %60). Serinin **5'in katı** günlerinde nadir şansı ayrıca 1,5 katına, **7'nin katı** günlerinde 2 katına çıkar. Bir gün atlarsan serin 1. güne döner.") +
             details("Seri arttıkça nadir ödül şansı", table(["Seri günü", "Nadir bir ödül çıkma şansı"], [[f"{n}. gün", "%" + f"{100 * 14 * c / (86 + 14 * c):.1f}".replace(".", ",").replace(",0", "")] for n in (1, 2, 5, 7, 14, 30, 35) for c in [(1 + .02 * min(30, n - 1)) * (2 if n % 7 == 0 else 1.5 if n % 5 == 0 else 1)]], num=(1,))))
    for ad, nereden, odul in KASA.values():
        b += sec(ad, "<p><strong>Anahtar nereden gelir</strong></p>\n" + ul(nereden) + table(["Ödül", "Şans"], odul, num=(1,)))
    b += sec("Anahtar takası", p("Biriken küçük anahtarları büyüğüne çevirebilirsin. Kasaya sol tıkla ve **Takas** düğmesine bas.") + table(["Verdiğin", "Aldığın"], [["5 Tomurcuk anahtarı", "1 Çiçek anahtarı"], ["5 Çiçek anahtarı", "1 Meyve anahtarı"]]) + p("Takas geri çevrilmez."))
    b += sec("Sık sorulanlar", details("Kasayı açarken oyundan çıkarsam ödül gider mi?", p("Hayır. Ödül kasa açıldığı anda belirlenir ve sana verilir.")) +
             details("2 kat para ödülü neyi katlar?", p("Maden ustalarından aldığın parayı. Jetonu artırmaz. Süren varsa üstüne eklenir.")) +
             details("Ücretsiz onarım hakkı ne işe yarar?", p("Demircide ekipmanını onarırken jeton yerine kullanılır. Birikir, süresi yoktur.")) +
             details("Her gün kaç Zafer anahtarı alabilirim?", p("Bölge savaşı ve Atlantida'dan toplam 4.")))
    return b


@page("boxpvp-market", "Market, Kitler ve Depolar", "Market fiyatları, ücretsiz kitler, shulker kutuları, depo domuzu ve ender sandığı.")
def _():
    b = lead("Market **para** ile çalışır; para blokları çevirdikçe gelir. Spawn'daki iki Market karakterinden ya da `/market` ile açılır.")
    for ad, l in MARKET.items():
        b += sec(ad, table(["Eşya", "Adet", "Fiyat (para)"], l, num=(1, 2)))
    b += sec("Güç", table(["Ürün", "Fiyat (para)", "Ne yapar"], [
        ["15 dakika 2 kat para", "4.800", "Ustalar iki kat para verir. Süren varsa üstüne eklenir."], ["60 dakika 2 kat para", "16.800", "Aynısının uzunu."],
        ["10 dakika Kazı Hızı II", "1.200", "Daha hızlı kazarsın. Ölünce gider."], ["Ücretsiz onarım hakkı", "3.000", "Ekipmanını jetonsuz bir seviye onarır."],
        ["5 jeton", "24.000", "Acelesi olana. Kazmak çok daha ucuzdur."], ["Tomurcuk anahtarı", "12.000", "Tomurcuk Kasası'nı açar."]], num=(1,)))
    b += sec("Savaş eşyalarının püf noktaları", kv([
        ("Yay ve arbalet", "Gücü kılıcının seviyesine göre artar. Ok gerekir."), ("Olta", "Rakibe at ve çek, sana doğru gelir."), ("Rüzgar topu", "Rakibi geri savurur; yere atarsan seni zıplatır."),
        ("Örümcek ağı", "Rakibin ayağının dibine koy. 10 saniye sonra kaybolur; güvenli bölgeye ve madenlere konmaz."), ("Totem", "Elindeyken seni bir kez ölümden kurtarır."), ("Süt", "İyi kötü bütün etkileri siler."),
        ("Havai fişek", "Göğüslüğünle süzülürken hızlandırır. Savaştayken çalışmaz."),
    ]))
    b += sec("Kitler", table(["Kit", "Ne sıklıkla", "İçinde", "Onarım (seviye)"], KIT, num=(3,)) + p("`/kit` ya da spawn'daki Kitler karakteri. Üye kiti herkese açıktır; VIP'ler kendi kitlerini de alır. Envanterinde yer yoksa kit verilmez ve hakkın yanmaz."))
    b += sec("Shulker kutuları", p("Spawn'daki **Shulker** karakteri sade kutu ve 16 renkte shulker satar.") + table(["İşlem", "Fiyat (para)"], [["Yeni shulker", "15.000"], ["Elindekini boyama", "1.000"]], num=(1,)) +
             p("Shulkeri yere koymana gerek yok: elindeyken **sağ tıkla**, açılır. Satıcıda boyamak istediğin renge sağ tıkla; içindekiler durur. Savaştayken açılmaz, ölürsen içindekilerle birlikte seni öldürene geçer."))
    b += sec("Depo domuzu", p("`/domuz` ile sırtında sandık taşıyan uçan bir domuz çağırırsın. `/pv <sayfa>` istediğin sayfayı doğrudan açar. Koyduğun eşyalar **ölünce kaybolmaz**. Yalnız güvenli bölgede açılır. İlk sayfa bedava, en çok 20 sayfa olur.") + details("Sayfa fiyatları", table(["Sayfa", "Fiyat (para)"], DOMUZ, num=(0, 1))))
    b += sec("Ender sandığı", p("Spawn'daki ender sandıklarını herkes kullanır. **VIP ve üstü** rütbeler güvenli bölgenin her yerinde `/ec` ile açar."))
    return b


@page("boxpvp-gorevler", "BoxPvP Görevleri", "Her gün yenilenen kişisel görevler, savaş görevi ve ortak Mistik görevler.")
def _():
    b = lead("`/quests` her gün sana özel dört görev gösterir. Görevler gece yarısı yenilenir.")
    b += sec("Günlük görevlerin", table(["Zorluk", "Bunlardan biri gelir", "Ödül"], [
        ["Kolay", "1.000 blok kaz · 10 jeton al · 15 dakika oyna", "1 Tomurcuk anahtarı"],
        ["Orta", "3.000 blok kaz · 40 jeton al · değerli madenlerde 2.000 blok kaz", "2 Tomurcuk anahtarı"],
        ["Zor", "8.000 blok kaz · 110 jeton al · değerli madenlerde 6.000 blok kaz", "1 Çiçek anahtarı"],
        ["Savaş", "3 oyuncu öldür · 5 oyuncu öldür · oyunculara 300 hasar ver", "1 Çiçek anahtarı"],
        ["**Kolay, orta ve zoru bitir**", "Üçü tamamlanınca kendiliğinden gelir", "1 Meyve anahtarı"],
    ]) + p("**Değerli maden**, 1 jetonu 96 blok ya da daha az olan madendir: Eflatun, Mor, Yeşil, Açık Yeşil, Beyaz, Asgard Altını, Hades Netherite ve Atlantida Buzu. \"Jeton al\" görevleri maden ustalarından aldığın jetonu sayar."))
    b += sec("Mistik görevler", p("`/gorevler` bütün sunucuların ortak görevlerini açar. Kazandığın **Mistik Puan** ile lobideki Gizemli Kutuları açarsın."))
    b += sec("Bir günde neler alınır", table(["Ne", "Ne zaman"], [
        ["[Günlük Kasa](../boxpvp-kasalar/#gunluk-kasa)", "Günde bir, gece yarısı yenilenir"], ["Kişisel görevler", "Günde dört, gece yarısı yenilenir"], ["[Atlantida](../boxpvp-lonca/#atlantida)", "18:30 ve 21:30"],
        ["[2 kat para saati](../boxpvp-madenler/#aksam-2-kat-para)", "20:00 - 22:00"], ["[Bölge savaşı](../boxpvp-lonca/#bolge-savasi)", "Her saat başı"], ["Haftalık sezon ve lonca yarışı", "Pazar 21:00'de biter"],
    ]))
    return b
