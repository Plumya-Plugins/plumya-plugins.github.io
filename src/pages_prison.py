"""Prison sayfaları. Sayılar plumprison-source kodundan elle yazılmıştır (2026-12-26)."""
from lib import *

PAGES = []


def page(slug, title, desc):
    def deco(fn):
        PAGES.append({"slug": slug, "title": title, "desc": desc, "body": fn()})
        return fn
    return deco


def gorsel(name, alt, cap=None):
    h = shot(f"prison/{name}", alt, cap)
    return h.replace('<figure class="shot">', '<figure class="shot" style="max-width:540px">').replace('width="1600"', 'width="540"') if name.startswith("menu-") else h


TEST = callout("note", "Prison test aşamasında", "Sunucu henüz herkese açık değil. Fiyatlar ve oranlar açılışa kadar değişebilir; açılışta ilerlemeler sıfırdan başlar.")


@page("prison", "Prison'a Başlangıç", "Madende kaz, kazandığın her 60 saniyede satılsın, rütbe atla ve Tahliye ol.")
def _():
    b = lead("Prison'da işin kazmak. Kazdığın bloklar kendiliğinden satılır, parayla **rütbe** atlarsın, her rütbe yeni bir maden açar. En üste ulaşınca **Tahliye** olup kalıcı bonusla baştan başlarsın.")
    b += TEST
    b += gorsel("spawn-ust", "Prison spawn adası, ortada PLUMYA Prison yazısı ve kale")
    b += sec("Nasıl oynanır", steps([
        ("Madene in", "`/maden` yazınca açık olan en yüksek madenine gidersin. Spawn'daki güney kapısından geçmek de aynı işi görür."),
        ("Kazmanı al", "İlk madendeki **Rıfkı**'ya sağ tıkla; sana bedava, büyüsüz bir kazma verir."),
        ("Kaz", "Kazman maden bloklarını tek vuruşta kırar. Bloklar envanterine dolmaz; çanta yok."),
        ("Parayı al", "Kazdığın blokların parası **5 saniyede bir** hesabına yatar. **60 saniyede bir** o sürenin toplamını gösteren bir **fiş** görünür."),
        ("Rütbe atla", "Spawn'da **Eduardo**'ya sağ tıkla. Her rütbe yeni bir maden ve bir Sahil anahtarı verir."),
        ("Kazmanı güçlendir", "Topladığın **Fiş** ile Kazma Menüsü'nden kazmana büyü alırsın."),
        ("Tahliye ol", "Sultan rütbesinden sonra Tahliye satın alırsın. Ayrıntı: [Madenler ve rütbeler](../prison-madenler/#tahliye)."),
    ]))
    b += sec("Öğretici", p("İlk kez girdiğinde ekranın üstünde sıradaki görevi gösteren bir çubuk çıkar, anlatımı sohbete yazılır. Gidilecek karakter sana parlar; kristal küpü, küre ve mor damar önüne getirilir. Oyunu kilitlemez ve yalnız bir kez gösterilir; istemezsen `/prison ogretici kapat`."))
    b += sec("Satış fişi", p("Fiş kazdığın blok değerini, büyülerden gelen kısmı, çarpanını ve toplamı gösterir. Birkaç saniye ekranda kalır.") +
             gorsel("fis", "Ekranın ortasında Plumya Prison satış fişi: kazılan blok, büyü, çarpan, toplam ve karekod"))
    b += sec("Para ve Fiş", table(["", "Para", "Fiş"], [
        ["Nereden gelir", "Blok satışı, küreler, sürprizler, kasalar", "Elle kırdığın her 4 blokta 1, küreler, sürprizler, kasalar"],
        ["Ne alır", "Rütbe, Tahliye, özel maden yükseltmesi", "Kazma büyüleri, pet yumurtası"],
    ]) + p("Büyülerin kırdığı bloklar para verir ama Fiş'i dörtte bir oranında verir."))
    b += sec("Spawn'da kimler var", table(["Kim", "Ne yapar"], [
        ["**Emmi**", "Maden menüsü."], ["**Eduardo**", "Rütbe atlama ve Tahliye."], ["**Kazma Menüsü** (örsteki kazma)", "Kazma büyüleri."],
        ["**Luna**", "Petler."], ["**Yusuf**", "Özel maden."], ["**Reis**", "Lonca."], ["**Dayı**", "Görevler."], ["**Rıfkı** (ilk madende)", "Kazması olmayana bedava kazma."],
        ["**Rüstem**, **Murat**", "Ws ve Ffa arenaları (spawn meydanının kuzeyi)."], ["**Cemal**, **Selim**", "PvP madeni ve turnuva."],
    ]))
    b += gorsel("eduardo", "Spawn'da Eduardo adlı görevli")
    b += sec("Top 5", p("Kalenin kapısının arkasındaki salonda ilk beş oyuncu dans ederek sergilenir. Liste 20 saniyede bir değişir: **En Çok Aranan** (Tahliye ve rütbe), **En Zengin** ve **En Çalışkan** (kazılan blok).") +
             gorsel("top5", "Kale kapısının üstünde Top 5 tabelası"))
    b += sec("Komutlar", table(["Komut", "Ne yapar"], [
        ["`/prison`", "Ana menü. Envanterindeki menü eşyasına sağ tıklamak da açar."], ["`/maden`", "Açık olan en yüksek madenine gidersin."],
        ["`/maden 1` … `/maden 20` · `/maden t1` … `t4`", "Belirli bir madene gidersin."], ["`/spawn`", "Spawn'a döner."],
        ["`/kasa`", "Kasaları sandığın yanına gitmeden açarsın."], ["`/pet`", "Petlerin."], ["`/kozmetik`", "Kozmetiklerin."], ["`/minyon`", "Minyonların."],
        ["`/ah`", "Kazma pazarı. `/ah sat <fiyat>` elindeki kazmayı satışa koyar."], ["`/kazmam`", "Takılı kazman ve yedeklerin."],
        ["`/ws`", "Ws arenası sırasına girer; tekrar yazınca çıkar. `top`, `sira`, `ayril`."],
        ["`/pvpmaden`", "PvP madeni açıkken girer. `/pvpmaden ayril` torbanın yarısını kaybettirir."],
        ["`/turnuva`", "Turnuva kaydı açıkken katılır; tekrar yazınca çekilir. `/turnuva durum`."],
        ["`/ffa`", "Ffa arenasına girer; tekrar yazınca çıkar. `/ffa top` sıralama."],
        ["`/ozelmaden`", "Özel maden: `git`, `davet`, `katil`, `kapat`."], ["`/etkinlik`", "Süren ya da sıradaki sunucu etkinliği."],
    ]) + gorsel("menu-ana", "Prison ana menüsü"))
    b += sec("Kazma pazarı", p("Kazmanı büyüleriyle birlikte başka oyunculara satabilirsin. `/ah sat 50k` elindeki kazmayı pazara koyar (`50000`, `50.000` ve `2,5m` de olur). `/ah` pazarı açar; bir ilana tıklayıp onaylayınca satın alırsın, kendi ilanına tıklarsan geri çekersin.") +
             table(["Kural", "Değer"], [["Satış komisyonu", "%5"], ["İlan süresi", "48 saat; satılmazsa depona döner"], ["En çok ilan", "5"], ["Depodaki yedek kazma", "en çok 5"]]) +
             p("Aldığın kazma, takılı kazman yoksa eline gelir, varsa depona gider; `/kazmam` menüsünden takarsın. Rütbenin henüz açmadığı büyüler **uykuda** kalır, rütbe atlayınca çalışır. Kazman yokken kazamazsın; yedeğin de yoksa **Rıfkı** bedava verir. Satıştan gelen para, oyunda olmasan da hesabına yatar."))
    b += sec("Ws arenası", p("`/ws` yazıp sıraya girersin. İki kişi olunca dövüş 3 saniyelik geri sayımla başlar. **Kazanan arenada kalır**, sıradaki rakip girer. Kimse ölmez, kaybeden spawn'a döner ve eşyasını kaybetmez.") +
             p("Herkes aynı kitle dövüşür: büyülü demir zırh, demir kılıç, yay, 12 ok, 5 altın elma. Dövüş 3 dakikayı geçerse canı çok olan kazanır. Aynı rakibi 10 dakika içinde yeniden yenmek seriye sayılmaz.") +
             table(["Seri", "Ödül (günde bir kez)"], [["3", "2.000 Fiş"], ["5", "1 Sahil anahtarı"], ["10", "1 Korsan anahtarı"]], num=(0,)))
    b += sec("Ffa arenası", p("`/ffa` ile girersin; herkes herkese karşı, ws ile aynı kitle. Arenanın üstündeki halkada doğar, ortadaki delikten ya da kenar açıklıklarından atlarsın. Düşme hasarı yoktur; inene kadar kimse vuramaz, indikten sonra 2 saniye korunursun (saldırırsan koruma biter). 20 saniye içinde atlamazsan aşağı indirilirsin. Ölünce yine halkada doğarsın. Öldürünce canın dolar, 1 altın elma ve 4 ok gelir.") +
             p("Her **5 seride 1.000 Fiş** kazanırsın (günde en çok 5 kez). Aynı kişiyi 10 dakika içinde yeniden öldürmek sayılmaz. Vurulduktan sonraki 10 saniyede çıkmak ölüm sayılır."))
    b += sec("PvP madeni", p("Sunucuda **10 kişi** olunca açılan etkinlik; 15 dakika sürer, kapandıktan sonra en az 1 saat bekler. `/pvpmaden` ile girersin, herkes aynı kiti ve aynı maden kazmasını alır.") +
             p("Kazdığın cevher **torbanda** birikir. Mor kapıda 5 saniye vurulmadan beklersen sağ çıkar, hepsini alırsın. Ölürsen torbanın yarısı öldürene gider; kapıyı kullanmadan çıkarsan da yarısını kaybedersin. Süre dolduğunda içeride sağ kalan torbasının tamamını alır.") +
             table(["Cevher başına", "Kazancın"], [["Para", "Kendi madenindeki blok değerinin 6 katı"], ["Fiş", "1"]]))
    b += sec("Turnuva", p("Her gün **21:00**'de kayıt açılır ve 3 dakika sürer. `/turnuva` ile katılırsın. Teke tek eleme; herkes ws kitiyle dövüşür. Maç 3 dakikayı geçerse canı çok olan kazanır.") +
             table(["Derece", "Ödül"], [["Birinci", "1 Efsane anahtarı"], ["İkinci", "1 Korsan anahtarı"], ["Katılan herkes", "2.000 Fiş"]]) +
             p("Ödüller en az **8 kişiyle** oynanan turnuvada verilir."))
    b += sec("Sık sorulanlar", details("Kazdığım bloklar nereye gidiyor?", p("Hiçbir yere. Kendiliğinden satılır; para 5 saniyede bir hesabına yatar.")) +
             details("Kanca nasıl atılır?", p("Madenin kazı alanındayken Shift'e bas; baktığın bloğa doğru çekilirsin (en çok 40 blok).")) +
             details("Kazmamı atabilir miyim?", p("Hayır. `Q` tuşu kazmayı atmaz; şarj doluyken büyü küpünü çağırır.")) +
             details("Ölebilir miyim?", p("Hayır. Prison'da hasar ve açlık yok.")))
    return b


@page("prison-madenler", "Madenler, Rütbeler ve Tahliye", "20 rütbe madeni, 4 Tahliye madeni, VIP madenleri, özel maden ve rütbe fiyatları.")
def _():
    b = lead("Her rütbenin kendi adası ve kendi blokları vardır. Rütben yükseldikçe madendeki bloklar değerlenir.")
    b += gorsel("maden", "Bir rütbe madeninin yukarıdan görünüşü: ortada kazı çukuru, çevresinde ada")
    b += sec("Rütbe fiyatları", p("Fiyat, o rütbeye geçmek için ödediğin paradır. Sultan'dan sonrası Tahliye'dir.") + table(["#", "Rütbe", "Bölge", "Fiyat"], [
        ["1", "Çaylak", "Sahil köyü", "Başlangıç"], ["2", "Miço", "Sahil köyü", "28.000"], ["3", "Balıkçı", "Sahil köyü", "49.000"], ["4", "Dalgıç", "Sahil köyü", "74.000"], ["5", "Gemici", "Sahil köyü", "82.000"],
        ["6", "Kazıcı", "Harabeler", "130.000"], ["7", "Madenci", "Harabeler", "260.000"], ["8", "Kâşif", "Harabeler", "370.000"], ["9", "Arkeolog", "Harabeler", "540.000"], ["10", "Defineci", "Harabeler", "700.000"],
        ["11", "Tayfa", "Korsan limanı", "960.000"], ["12", "Yağmacı", "Korsan limanı", "1.700.000"], ["13", "Topçu", "Korsan limanı", "3.000.000"], ["14", "Dümenci", "Korsan limanı", "4.000.000"], ["15", "Kaptan", "Korsan limanı", "6.300.000"],
        ["16", "Muhafız", "Kale", "11.500.000"], ["17", "Şövalye", "Kale", "17.500.000"], ["18", "Komutan", "Kale", "30.000.000"], ["19", "Amiral", "Kale", "49.000.000"], ["20", "Sultan", "Kale", "100.000.000"],
    ], num=(3,)) + p("Her rütbe **1 Sahil anahtarı**, her 5 rütbede bir de **1 Korsan anahtarı** verir.") + gorsel("menu-rutbe", "Eduardo'nun rütbe menüsü"))
    b += sec("Tahliye", p("Sultan olduktan sonra **175.000.000** ödeyip Tahliye olursun. Rütben Çaylak'a ve paran sıfıra döner; kazman, büyülerin, petlerin ve Fiş'in kalır.") + kv([
        ("Kalıcı bonus", "Her Tahliye satış kazancına **+%2,5** ekler."),
        ("Hediye", "1 **Efsane anahtarı**."),
        ("Zorluk", "Her Tahliye'den sonra bütün fiyatlar ilk fiyatların beşte biri kadar artar."),
        ("Sınır", "Bir sezonda en çok 30 Tahliye."),
    ]))
    b += sec("Tahliye madenleri", table(["Maden", "Açılışı", "Blok değeri"], [
        ["Ametist Ocağı", "Tahliye 5", "Kendi madeninin 1,25 katı"], ["Buz Mahzeni", "Tahliye 10", "1,40 katı"],
        ["Kadim Kazı", "Tahliye 20", "1,55 katı"], ["Müdürün Kasası", "Tahliye 30", "1,70 katı"],
    ]))
    b += sec("VIP madenleri", table(["Maden", "Kimlere açık", "Blok değeri"], [
        ["VIP Madeni", "VIP ve üstü", "Kendi madeninin 1,25 katı"], ["MVIP Madeni", "MVIP ve üstü", "1,35 katı"], ["PVIP Madeni", "PVIP", "1,50 katı"],
    ]) + p("Maden menüsü (**Emmi**) bütün madenleri ve kilitlerini gösterir.") + gorsel("menu-maden", "Emmi'nin maden menüsü"))
    b += sec("Özel maden", p("**Kazıcı** rütbesinden itibaren kendine ait bir maden adan olur. Blokları o anki rütbenin bloklarıdır, değeri 1,15 katından başlar. 10 seviyeye kadar yükseltilir, her seviye +0,05 ekler.") +
             p("`/ozelmaden davet <oyuncu>` ile arkadaşını çağırırsın, o da `/ozelmaden katil <senin adın>` yazar. `/ozelmaden kapat` herkesi çıkarır."))
    b += sec("Maden yenilenmesi", p("Kırılan bloklar (büyüyle kırılanlar da) 20 saniye sonra azar azar geri gelir. Blokların %60'ı kalınca maden tek seferde yenilenir."))
    return b


@page("prison-kazma", "Kazma ve Büyüler", "Fiş ile alınan 12 büyü ve seri çarpanı.")
def _():
    b = lead("Büyüler Fiş ile alınır ve Tahliye'de silinmez. Rütben yükseldikçe yeni büyülerin kilidi açılır (Tahliye olduktan sonra hepsi açıktır).")
    b += sec("Kazma", p("Yalnız maden bloklarını kırar ve onları tek vuruşta kırar. İlk madendeki Rıfkı'dan alınan elmas kazmadır; görünüşünü kozmetikle değiştirebilirsin, [kazma pazarında](../prison/) satabilirsin. Aldığın büyüler kazmanın açıklamasında yazar."))
    b += sec("Büyü alma", p("Spawn'daki örse saplı **Kazma Menüsü**'ne sağ tıkla. Sol tık bir seviye, sağ tık en çok on seviye alır. Fiyat her seviyede artar.") +
             gorsel("menu-buyu", "Kazma büyüleri menüsü, Servet büyüsünün açıklaması açık"))
    b += sec("Büyüler", table(["Büyü", "En çok", "Açılan rütbe no", "İlk fiyat (Fiş)", "Etkisi"], [
        ["Servet", "100", "1", "6.000", "Her blok seviye başına %2 daha değerli"],
        ["Fişçi", "100", "1", "10.000", "Seviye başına %2 daha çok Fiş"],
        ["Usta", "50", "1", "12.000", "Kristal şarjı seviye başına %2 daha hızlı dolar"],
        ["Küre Avcısı", "50", "2", "14.000", "Küreler daha sık çıkar"],
        ["Mor Göz", "50", "2", "14.000", "Mor damar daha sık gelir"],
        ["Patlayıcı", "100", "3", "20.000", "Blok patlatır, 50'den sonra 5x5x5"],
        ["Damar", "100", "4", "16.000", "Bitişik aynı cevherleri toplar"],
        ["Anahtar Bulucu", "50", "5", "24.000", "Kazarken kasa anahtarı bulur"],
        ["Matkap", "100", "8", "48.000", "Kırdığın katta 5x5 alanı siler"],
        ["Lazer", "100", "10", "40.000", "Baktığın yöne tek sıra 4 blok kırar"],
        ["Göktaşı", "50", "14", "80.000", "Gökten taş düşer: krater ve para"],
        ["Nükleer", "50", "20", "160.000", "Küre şeklinde bir alanı yok eder"],
    ], num=(1, 2, 3)))
    b += sec("Seri çarpanı", p("Çarpan x1,00'dan başlar; elle kırdığın her 20 blokta 0,01 artar, en çok **x2,50** olur. Kazmayı bırakınca ekranın üstündeki çubukta 10 saniyelik geri sayım başlar; yeniden kazarsan sayım iptal olur. Sayım biterse çarpan saniyede 0,01 düşer. Başka madene ya da spawn'a geçmek çarpanı sıfırlamaz; oyundan çıkınca sıfırlanır."))
    return b


@page("prison-surprizler", "Kazarken Çıkanlar", "Küreler, mor damar, sürpriz bloklar, çılgınlık, büyü küpü, ışın ve sunucu etkinlikleri.")
def _():
    b = lead("Kazmak yalnız blok kırmak değil: rastgele küreler, mor damarlar ve sürpriz bloklar çıkar.")
    b += sec("Küreler", p("Kazarken mercan renkli küreler fırlar. Hepsi aynı görünür; tıklayınca ne çıktığı belli olur. 15 saniye içinde almazsan kaybolur.") +
             gorsel("kure", "Madenin kenarında havada duran mercan renkli küreler") +
             table(["İçinden", "Ne verir", "Şans"], [
                 ["Hız", "1-20 saniye hızlı koşu, hızlı kazma ve tek sırada 3 blok", "%35"], ["Para", "Madenine göre para", "%40"], ["Fiş", "Rütbene göre Fiş", "%17"],
                 ["Patlama", "Sıradaki 3 blok 3x3x3 patlar", "%6"], ["Anahtar", "1 Sahil anahtarı", "%2"],
             ], num=(2,)))
    b += sec("Mor damar", p("Yanındaki 3-5 blok mora döner. **12 saniye** içinde hepsini kırarsan para ödülü alırsın. Art arda tamamladıkça ödül x1,5, x2 ve x3 olur.") +
             gorsel("mor-damar", "Madende mora dönmüş bloklar ve ekranın üstünde Mor damar çubuğu"))
    b += sec("Sürpriz bloklar", table(["Blok", "Kırınca"], [
        ["**Altın blok**", "Para ve 5 küre birden."], ["**Sandık bloğu**", "Sahil ya da Korsan anahtarı, Fiş ya da büyük para."],
    ]) + p("Yalnız sana görünür ve 20 saniye bekler."))
    b += sec("Çılgınlık", p("Nadiren her şey mora döner: **10 saniye** boyunca kazancın **x3**.") + gorsel("cilginlik", "Bütün maden mor, üstte Çılgınlık Kazanç x3 çubuğu"))
    b += sec("Şarj, ışın ve büyü küpü", p("Elle kırdığın her blok ekranın üstündeki şarjı doldurur (3.000 blok). Şarjı iki şekilde harcarsın:") + kv([
        ("Işın", "Kazman elindeyken **sağ tıkı basılı tut**. Işının değdiği bloklar boyanır; boyalı bloğu kırınca fazla kazanırsın. Dolu şarj yaklaşık 12 saniye yanar."),
        ("Büyü küpü", "Şarj tam doluyken `Q`'ya bas. Çıkan küpe 5 kez vur, içinden rastgele bir büyü çıksın."),
    ]) + gorsel("kup", "Madende havada dönen mor büyü küpü"))
    b += sec("Birlikte boyama", p("Aynı bloğu birden fazla oyuncu ışınla boyayabilir. Boya kalabalıklaştıkça renk ve çarpan değişir. Çarpanı yalnız o bloğu boyayanlar alır; hangisi kırarsa o kazanır.") + table(["Boyayan", "Renk", "Kazanç"], [
        ["1 kişi", "Mor", "x3"], ["2 kişi", "Kırmızı", "x4"], ["3 kişi", "Turuncu", "x5"], ["4 kişi", "Sarı", "x6"],
    ], num=(2,)))
    b += sec("Küpten çıkan büyüler", table(["Büyü", "Ne yapar"], [
        ["Dev Kazmalar", "12 saniye etrafında dönüp kazar."], ["Çılgınlık", "Her taraf mor, kazanç x3."], ["Klonlar", "12 saniye altı kopyan seninle kazar."],
        ["Meteor Yağmuru", "Gökten dört taş iner."], ["Yıldırım Fırtınası", "10 saniye yıldırımlar krater açar."], ["Kara Delik", "Çevresindeki blokları yutar."],
        ["Dev Matkap", "Altına 5x5, 6 blok derin kuyu açar."], ["Para Yağmuru", "8 saniye gökten para yağar."], ["Nükleer", "Üç patlama."],
    ]))
    b += sec("Sunucu etkinlikleri", p("Her **20 dakikada** bir, 3 dakika süren bir etkinlik açılır.") + table(["Etkinlik", "Ne olur"], [
        ["2 Kat Fiş", "Kazdığın Fiş ikiye katlanır."], ["2 Kat Satış", "Para kazancı ikiye katlanır."], ["Küre Yağmuru", "Küreler 5 kat sık çıkar."], ["Göktaşı Yağmuru", "Madendeki herkesin yanına göktaşı düşer."],
    ]))
    return b


@page("prison-kasalar", "Kasalar, Petler ve Kozmetik", "Üç kasa ve ödülleri, altı pet, görünüş kozmetikleri, lonca ve görevler.")
def _():
    b = lead("Anahtarlar rütbe atlarken, kürelerden, sürprizlerden ve Anahtar Bulucu büyüsünden gelir.")
    b += sec("Kasalar", p("Spawn'ın güneybatısındaki sandıklara **sağ tık** açar, **sol tık** ödülleri gösterir. `/kasa` yazıp menüden de açabilirsin. Çark dönerken menüyü kapatsan da açılış sürer, ödülün ekrana ve sohbete yazılır.") +
             gorsel("kasalar", "Çardağın altındaki kasa sandıkları") +
             table(["Ödül", "Şans", "Sahil", "Korsan", "Efsane"], [
                 ["Para", "%32", "600 blok değeri", "2.400", "9.000"], ["Fiş", "%28", "400", "1.600", "6.000"], ["Kristal Şarjı (taşan Fiş olur)", "%16", "500", "2.000", "3.000"],
                 ["Üst anahtar", "%7", "Korsan", "Efsane", "2 Efsane"], ["Pet yumurtası", "%7", "1", "1", "1"], ["Büyük ödül", "%3", "5.000 blok değeri", "20.000", "75.000"],
                 ["Kırma efekti (30 gün)", "%4", "1", "1", "1"], ["Kırma sesi (30 gün)", "%3", "1", "1", "1"],
             ]) + p("Para ödülleri rütbene göre büyür: tablodaki sayı, madenindeki ortalama blok değeriyle çarpılır.") + gorsel("menu-kasa", "Kasa ödülleri menüsü"))
    b += sec("Minyonlar", p("`/minyon` yazınca ya da Prison menüsünden açılır. Sen madendeyken minyonların madende kendi başlarına dolaşıp kendi hızlarıyla kazar. 3 dakika boyunca bakışın ve yerin değişmezse (AFK) mola verirler, kıpırdayınca devam ederler.") +
             table(["", "Ayrıntı"], [
                 ["Fiyat", "**10.000 Fiş**"], ["Birleştirme", "3 aynı seviye 1 üst seviye olur (en çok 5): 10 dk, 1 sa, 4 sa, 12 sa"],
                 ["Yükseltme", "Hız ve kazanç, 10'ar seviye; her seviye %3. Fiyat 5.000'den 50.000 Fiş'e, süre 5 dakikadan 24 saate"],
                 ["Madende çalışan", "Başta 1, Defineci rütbesinde 2, 1. Tahliye'de 3"],
             ]) + p("Aynı anda tek birleştirme ya da yükseltme yapılır; süre oyundan çıkınca da işler."))
    b += sec("Petler", p("Yanına aldığın petin kafası sağ omzunun yanında seninle gelir, üstünde adı ve seviyesi yazar; sen kazdıkça seviye atlar (en çok 20). Pet yumurtası **150.000 Fiş**.") +
             p("Aynı anda normal oyuncu 1, **VIP 2, MVIP 3, PVIP 4** pet alabilir. Yanındaki her petin etkisi işler ve hepsi seviye atlar; petler sağında alt alta dizilir.") +
             table(["Pet", "Etkisi", "1. seviye", "Her seviye"], [
                 ["Maymun", "Satış kazancı", "%10", "+%2"], ["Papağan", "Fiş", "%15", "+%4"], ["Yengeç", "Blok değeri", "%10", "+%2"],
                 ["Kaplumbağa", "Şarj hızı", "%20", "+%5"], ["Ahtapot", "Büyü tetiklenme şansı", "%8", "+%2"], ["Altın Kedi", "Anahtar bulma şansı", "%25", "+%8"],
             ]))
    b += sec("Kozmetik", p("Kazma görünümü, parıltı, sohbet ünvanı, yürüyüş izi ve kazı efekti. **Yalnız görünüştür**, kazanca etkisi yoktur.") +
             p("**Kırma efektleri ve sesleri** üç normal kasadan çıkar ve **30 gün** sürer; aynısı tekrar çıkarsa süresine 30 gün eklenir. Yakındaki herkes görür ve duyar. `/kozmetik` menüsünden takılır. Aynı anda normal oyuncu 1, VIP 2, MVIP 3, PVIP 4 efekt ve aynı sayıda ses takabilir.") +
             p("**Efektler:** Kristal Kırığı, Mercan Halka, Yıldız Sarmalı, Şimşek, Havai Fişek, Lav Patlaması, Gökkuşağı Kemeri, Hortum, Kara Delik, Ruh Küresi, Altın Yağmuru, Kar Fırtınası, Su Sıçraması, Aşk Patlaması.") +
             p("**Sesler:** Arp Ezgisi, Ametist, Cam Kırığı, Baloncuk, Sikke Şıngırtısı, Kedi, Davul Ritmi, 8 Bit Ezgi, Banjo, Çan Sesi, Lazer, Demirci Örsü, Köpek, Yıldırım. **Oyun sesleri:** Tecrübe Küresi, Tecrübe Şişesi, Seviye Atlama, Örs Düşüşü, Patlama, Işınlanma, Totem, Ok İsabeti, Kalkan, Alet Kırılması, Balçık, Sandık Kapağı.") +
             p("Kozmetik Sandığı anahtarı yalnız **VIP, MVIP ve PVIP** rütbelere, 2 haftada bir verilir. Bazı kozmetikler doğrudan rütbeye özeldir.") + gorsel("menu-kozmetik", "Kozmetik menüsü"))
    b += sec("Lonca", p("Skyblock'taki loncan Prison'da da geçer. Lonca seviyesi başına satış kazancı **+%1** artar (en çok +%20) ve her 30.000 blokta loncana 20 XP kazandırırsın. Lonca Skyblock'ta kurulur."))
    b += sec("Günlük görevler", table(["Görev", "Ne yapacaksın", "Puan"], [
        ["Ada Sakini", "Prison'da 15 dakika oyna", "25"], ["Ada Madencisi", "Elle 2.000 blok kaz", "35"], ["Küre Peşinde", "6 küreye tıkla", "40"], ["Mor Avı", "3 mor damar tamamla", "45"],
    ], num=(2,)))
    return b
