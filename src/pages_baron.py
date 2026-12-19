from lib import *

PAGES = []


def page(slug, title, desc):
    def deco(fn):
        PAGES.append({"slug": slug, "title": title, "desc": desc, "body": fn()})
        return fn
    return deco


@page("cevher-baronu", "Cevher Baronu",
      "Skyblock'tan ayrı bir maden imparatorluğu oyunu: kayaya vur, damar aç, madencilerin senin için kazsın.")
def _():
    b = lead("Cevher Baronu'nda kendi madenin olur. Kayaya vurup para kazanır, bu parayla **damarlar** açarsın; her damardaki madenciler sen vurmasan da saniye saniye üretir.")
    b += shot("spawn", "Cevher Baronu spawn meydanı", "Spawn meydanı: maden kapısı, kasalar ve rehber panoları.")
    b += sec("Nasıl oynanır", steps([
        ("Kayaya vur", "Madendeki kayaya tıkla. Sol tuşu basılı tutarsan kazmaya devam edersin. Her vuruş para verir."),
        ("Damar aç", "İlk damar **Taş**. Damarlar sırayla açılır: bir öncekini açmadan sonrakini alamazsın."),
        ("Damarı yükselt", "Bir damar en çok **100. seviye** olur. **10** ve **25**. seviyelerde üretimi 2 katına, **50** ve **75**. seviyelerde 3 katına çıkar."),
        ("Otomatikleştir", "Oto Kırıcı senin yerine vurur (açılınca 12 saat çalışıp durur, panosuna sol tıklayıp yeniden başlatırsın), Konveyör cevheri anında satar."),
        ("Deprem yap", "Her şeyi bitirince depremle baştan başlar, kalıcı gelir çarpanı kazanırsın ([Prestij](../baron-prestij/))."),
    ]))
    b += sec("Spawn'da neler var", table(["Yer", "Ne işe yarar"], [
        ["**Maden Kapısı**", "Kemerin içine yürü: madenine gidersin."], ["**Tema Atölyesi**", "Maden temaları."],
        ["**Başarım Kürsüsü**", "Başarım listesi."], ["**Nasıl Oynanır**", "Kısa anlatım."],
        ["**Kasalar**", "Baron Kasası, Gardırop Sandığı ve Günlük Kasa."], ["**İlk 5 heykelleri**", "Sıralamalardaki ilk beş oyuncu; liste sırayla değişir."],
        ["**Etkinlik panosu**", "Sıradaki etkinlik ve geri sayım."],
    ]))
    b += sec("Envanterindeki eşyalar", p("**Maden Menüsü** kitabı menüyü, **Kozmetikler** dolabını, yatak ya da pusula spawn ile maden arasında geçişi açar. Envanterdeki bu eşyalar yerinden oynamaz.") +
             p("**Madenci Kazması** damar açtıkça görünüş olarak yükselir:") + table(['Kazma', 'Açık damar sayısı'], [['Tahta kazma', '1 – 3'], ['Taş kazma', '4 – 6'], ['Bakır kazma', '7 – 9'], ['Demir kazma', '10 – 12'], ['Altın kazma', '13 – 15'], ['Elmas kazma', '16 – 18'], ['Netherite kazma', '19 – 20']], num=(1,)))
    b += sec("Maden menüsü", p("Envanterindeki **Maden Menüsü** kitabıyla açılır. Damarlarda **sol tık** 1 seviye, **sağ tık** 10 seviye, **shift + tık** paranın yettiği kadar alır. Madendeki duvar düğmeleri de aynı işi görür."))
    b += sec("Yükseltmeler", table(["Yükseltme", "Ne yapar"], [
        ["**Kaya** (25 seviye)", "Her seviye vuruş başı kazancı %4 artırır. Vuruş değeri madencilerinin üretimiyle de büyür."],
        ["**Oto Kırıcı** (5 seviye)", "Saniyede 0,25 · 0,5 · 1 · 1,5 · 2,5 vuruş. Sırasıyla Kömür, Kalay, Altın, Kızıltaş ve Yakut damarını ister. Bir kez açılınca **12 saat** çalışır, sonra durur: panosuna **sol tıklayarak** (ya da maden menüsünde sağ tıkla) yeniden 12 saate başlatırsın; her çalıştırma 12 saatlik vuruşlarının %10'u kadar para alır."],
        ["**Ambar** (15 seviye)", "2 dakikadan **48 saate** kadar üretim tutar (boost ve hızlandırıcı çarpanı da kapasiteye eklenir). Ambara sağ tıklayınca satılır. **Dolunca kendiliğinden satılmaz**: taşan cevher boşa gider, Konveyör kurmadıysan zamanında topla."],
        ["**Konveyör**", "Bir kez alınır; cevher ambarda beklemeden anında satılır."],
        ["**Bütün Maden** (10 seviye)", "Madendeki duvardan alınır; her seviye bütün kazancı %5 artırır."],
        ["**Hızlandırıcı**", "10 dakika kazanç x2. Üst üste açarsan x3, x4 olur."],
        ["**Zaman Yolculuğu**", "10 dakikalık üretimini peşin alırsın."],
    ]))
    b += sec("Yükseltme fiyatları", details("Oto Kırıcı", table(['Seviye', 'Vuruş/sn', 'Fiyat', 'Gerekli'], [['1', '0,25', '22.80K', 'Kömür damarı'], ['2', '0,5', '1.49M', 'Kalay damarı'], ['3', '1', '608.0M', 'Altın damarı'], ['4', '1,5', '1.44T', 'Kuvars damarı'], ['5', '2,5', '3.42aa', 'Yakut damarı']], num=(0, 1, 2))) + details("Ambar", table(['Seviye', 'Kapasite', 'Fiyat'], [['1', '2 dakika', 'Baştan açık'], ['2', '6 dakika', '11.40K'], ['3', '20 dakika', '91.00K'], ['4', '1 saat', '744.0K'], ['5', '2 saat', '42.80M'], ['6', '3 saat', '304.0M'], ['7', '4 saat', '15.20B'], ['8', '6 saat', '104.4B'], ['9', '8 saat', '722.0B'], ['10', '12 saat', '35.20T'], ['11', '16 saat', '248.0T'], ['12', '20 saat', '1.71aa'], ['13', '24 saat', '85.60aa'], ['14', '32 saat', '598.0aa'], ['15', '48 saat', '4.18ab']], num=(0, 2))) + details("Bütün Maden", table(['Seviye', 'Fiyat', 'Toplam kazanç'], [['1', '22.80K', '+%5'], ['2', '1.49M', '+%10'], ['3', '85.60M', '+%15'], ['4', '4.16B', '+%20'], ['5', '208.8B', '+%25'], ['6', '10.08T', '+%30'], ['7', '496.0T', '+%35'], ['8', '24.72aa', '+%40'], ['9', '1.20ab', '+%45'], ['10', '58.80ab', '+%50']], num=(0, 1, 2))) + details("Kaya (25 seviye)", table(['Seviye', 'Fiyat', 'Toplam vuruş'], [['1', '405', '+%4'], ['2', '405', '+%8'], ['3', '5.70K', '+%12'], ['4', '45.50K', '+%16'], ['5', '372.0K', '+%20'], ['6', '2.92M', '+%24'], ['7', '2.92M', '+%28'], ['8', '21.40M', '+%32'], ['9', '152.0M', '+%36'], ['10', '1.04B', '+%40'], ['11', '7.60B', '+%44'], ['12', '7.60B', '+%48'], ['13', '52.20B', '+%52'], ['14', '361.0B', '+%56'], ['15', '2.52T', '+%60'], ['16', '17.60T', '+%64'], ['17', '17.60T', '+%68'], ['18', '124.0T', '+%72'], ['19', '855.0T', '+%76'], ['20', '6.18aa', '+%80'], ['21', '42.80aa', '+%84'], ['22', '42.80aa', '+%88'], ['23', '299.0aa', '+%92'], ['24', '2.09ab', '+%96'], ['25', '14.70ab', '+%100']], num=(0, 1, 2))) + p("**Konveyör** tek seferliktir: **2.08B**."))
    b += sec("Damarlar", table(['#', 'Damar', 'Açma fiyatı', '1. seviye', '100. seviye'], [['1', 'Taş', '810', '0.3/sn', '1.14K/sn'], ['2', 'Kömür', '11.40K', '0.9/sn', '3.36K/sn'], ['3', 'Bakır', '91.00K', '3.3/sn', '11.99K/sn'], ['4', 'Kalay', '744.0K', '13/sn', '49.32K/sn'], ['5', 'Demir', '5.84M', '63/sn', '229.7K/sn'], ['6', 'Gümüş', '42.80M', '331/sn', '1.19M/sn'], ['7', 'Altın', '304.0M', '1.71K/sn', '6.16M/sn'], ['8', 'Ametist', '2.08B', '9.25K/sn', '33.30M/sn'], ['9', 'Lapis', '15.20B', '55.40K/sn', '199.4M/sn'], ['10', 'Kızıltaş', '104.4B', '294.0K/sn', '1.06B/sn'], ['11', 'Kuvars', '722.0B', '1.86M/sn', '6.70B/sn'], ['12', 'Obsidyen', '5.04T', '10.40M/sn', '37.44B/sn'], ['13', 'Elmas', '35.20T', '62.20M/sn', '223.9B/sn'], ['14', 'Zümrüt', '248.0T', '437.0M/sn', '1.57T/sn'], ['15', 'Yakut', '1.71aa', '2.65B/sn', '9.54T/sn'], ['16', 'Safir', '12.36aa', '15.30B/sn', '55.08T/sn'], ['17', 'Antik Cevher', '85.60aa', '106.0B/sn', '381.6T/sn'], ['18', 'Yıldız Taşı', '598.0aa', '618.0B/sn', '2.22aa/sn'], ['19', 'Kök Kristali', '4.18ab', '4.32T/sn', '15.55aa/sn'], ['20', 'Dünya Kalbi', '29.40ab', '30.40T/sn', '109.4aa/sn']], num=(0, 2, 3, 4)) + p("Sayılar kısaltılır: **K** bin, **M** milyon, **B** milyar, **T** trilyon, sonrası **aa**, **ab** diye gider. Üretimlere prestij, Bütün Maden ve boost çarpanları ayrıca eklenir. Her seviyenin fiyatı bir öncekinden %8 pahalıdır."))
    b += sec("Damar patlaması", p("Arada bir (5–10 dakikada bir) açık damarlarından biri **30 saniye** boyunca **3 kat** üretir. Sohbette hangisi olduğu yazar."))
    b += sec("Çevrimdışı kazanç", p("Oyunda değilken madenin yalnızca rütbeliler için çalışır; hızı normalin **%25**'idir.") + table(["Rütbe", "En çok"], [
        ["Rütbesiz", "Çevrimdışı kazanç yok"], ["VIP", "2 saat"], ["MVIP", "6 saat"], ["PVIP", "10 saat"],
    ]))
    b += sec("Ziyaret ve beğeni", kv([
        ("Ziyaret", "`/visit <oyuncu>` ile başka birinin madenine gidersin."),
        ("Ziyaretçi defteri", "Ziyaretteyken `/is defter yaz <mesaj>` ile sahibin defterine not bırakırsın (80 karakter, kişi başı tek not). Sahibi `/is defter` ile son 10 notu okur; defter en çok 30 not tutar ve deprem silmez."),
        ("Yardım et", "Ziyaretteyken kayaya vur: maden sahibi **5 dakika x2** kazanır. Günde bir kez yapabilirsin; sahibi oyunda olmalı."),
        ("Beğen", "`/begen` ile madeni beğenirsin. Aynı madeni haftada bir beğenebilirsin."),
    ]))
    b += sec("Arkadaş ve lonca", p("`/friend` arkadaş listesini, `/fm <oyuncu> <mesaj>` arkadaşına mesajı, `/lonca` lonca menüsünü, `/lc <mesaj>` lonca sohbetini açar. `/msg <oyuncu> <mesaj>` ile özel mesaj atarsın."))
    b += sec("Temalar", p("`/tema` ya da spawn'daki **Tema Atölyesi** ile madeninin görünümünü değiştirirsin. Temalar yalnızca görünüştür. Bir temaya **sağ tıklarsan** 15 saniye önizlersin. Yeni temalar [Gardırop Sandığı](../baron-kasalar/#gardirop-sandigi)ndan ya da mağazadan gelir."))
    b += sec("Komutlar", table(["Komut", "Ne yapar"], [
        ["`/maden`, `/is`, `/ada`", "Nerede olursan ol madeninin başına ışınlar."],
        ["`/spawn`", "Meydana döner."],
        ["`/visit <oyuncu>` · `/begen`", "Maden ziyareti ve beğeni."],
        ["`/gunluk` · `/kasa`", "Günlük kasa ve sandıklar."],
        ["`/gardirop` · `/pet` · `/binek`", "Kozmetikler, petler, binekler."],
        ["`/tema`", "Maden temaları."],
        ["`/basarimlar` · `/koleksiyon`", "Başarımlar ve buluntu defteri."],
        ["`/siralama`", "Liderlik tablosu."],
        ["`/etkinlik` · `/boost`", "Etkinlik saatleri ve aktif boost."],
        ["`/deprem`", "Prestij durumu."],
        ["`/yardim`", "Komut listesi."],
    ]))
    b += sec("Galeriler", p("Madendeki **tünel ağızlarına** (her katta batıda ve doğuda bir tane, toplam 10) **sağ tıklayınca** dağın içindeki açık ocağa (üstü açık bir kazı alanı) girersin. Oradaki kayalar, tünelin yanındaki **iki damarın cevherinden** yapılıdır; her oda o ikilinin salonudur (Taş & Kömür Salonu, Bakır & Kalay Salonu gibi). Ziyaretçiler başkasının galerisinde kaya kıramaz; kırdıkça para kazanırsın.") + kv([
        ("Kilit", "**Kat 1** baştan açıktır. Her üst kat bir **deprem** ister: Kat 2 için 1, Kat 3 için 2 ... Kat 5 için 4 deprem."),
        ("Kazı gücü", "Her damarın odada kendi **panosu** vardır (10 düğme). Her kayanın **canı** vardır (100); panodan **vuruş hasarını** artırırsın: kaya başta 10 vuruşta kırılır, hasar arttıkça 6, 4, 3, 2 ve 10. seviyede **tek vuruşa** iner. Her düğmenin fiyatı bir öncekinden %45 pahalıdır. Her damardan 10 kaya vardır (odada 20); kayalar paketle gösterilir ama içlerinden geçilemez. Damarı önce açmış olman gerekir."),
        ("Ödül", "Kırılan kaya para verir (saniyelik üretimin ya da 5 vuruşun değerinin hangisi büyükse yaklaşık %18'i; üst katlarda %25'er fazla) ve her kırışta %4 şansla **hızlandırıcı**, %1 şansla **zaman yolculuğu** düşer. Kırılan kaya **40 saniyede** yenilenir."),
        ("Çıkış", "Odanın girişindeki kemere sağ tıkla; tünelin önüne dönersin."),
        ("Deprem", "Galeri kazı güçleri depremde sıfırlanır; kat kilitleri prestije bağlı olduğu için açık kalır."),
    ]) + p("Kasa anahtarlarını **toplu açmak** için Baron Kasası ya da Gardırop Sandığı menüsündeki **Hepsini Aç** düğmesini kullan: elindeki anahtarların hepsi (en çok 100) animasyonsuz açılır, çıkanlar özetlenir."))
    # ZENGIN:cevher-baronu
    b += sec("İlk 10 dakikan", steps([
        ("Vur", "Madene `/maden` ile git, kayaya sol tıkla ve tuşu basılı tut."),
        ("Taş damarını al", "İlk damar Taş. Paran yettikçe sol tıkla 1, sağ tıkla 10 seviye al; shift + tık paranın yettiği kadar alır."),
        ("Sırayla aç", "Kömür, Bakır, Kalay… Her damar bir öncekini ister."),
        ("Günlük Kasa'yı aç", "Spawn'a dönüp `/gunluk` yaz; anahtar istemez."),
        ("Oto Kırıcıyı hedefle", "Oto Kırıcı 1. seviye Kömür damarını ister; çalışınca senin yerine vurur."),
    ]))
    b += sec("İpuçları", ul([
        "Ambar dolunca kendiliğinden satılmaz; taşan cevher boşa gider. Konveyör alırsan cevher anında satılır.",
        "Oto Kırıcı 12 saat çalışıp durur; panosuna sol tıklayarak yeniden başlatırsın.",
        "Altın Saat'te (12:30 ve 20:30) herkes 2 kat kazanır; Hızlandırıcıyı bu saatlere sakla.",
        "Ziyaretteyken bir madenin kayasına vurursan sahibi 5 dakika x2 kazanır; günde bir kez yapabilirsin.",
    ]))
    b += sec("Sık sorulanlar", details("Oyundan çıkınca maden çalışır mı?", p("Yalnızca rütbeliler için, normal hızın %25'iyle: VIP 2, MVIP 6, PVIP 10 saate kadar.")) +
             details("Deprem yapınca neyi kaybederim?", p("Para, damarlar, Kaya, Oto Kırıcı, Ambar, Konveyör, Bütün Maden ve galeri kazı güçleri sıfırlanır. Temalar, kozmetikler, başarımlar ve koleksiyon kalır.")) +
             details("Galerinin üst katları neden kilitli?", p("Kat 1 açıktır; her üst kat 1 deprem daha ister (Kat 2 için 1, Kat 5 için 4).")) +
             details("Komutları nereden görürüm?", p("`/yardim` komut listesini açar.")))
    b += sec("Oyundan görüntüler", shot("maden-kapisi", "Maden kapısı", "Maden Kapısı: kemerin içine yürüyünce madenine gidersin.") +
             shot("damarlar", "Damarlar", "Damarlar: her cevher kendi sırasında açılır.") +
             shot("madenciler", "Madenciler", "Madenciler damarda saniye saniye üretir.") +
             shot("kaya", "Kaya ve yükseltmeler", "Kaya, Ambar ve Oto Kırıcı spawn meydanından görünür.") +
             shot("siralama", "İlk 5 heykelleri", "İlk 5 heykelleri: sıralamadaki oyuncular."))
    return b


@page("baron-prestij", "Prestij ve Başarımlar",
      "Deprem (prestij), başarımlar, koleksiyon defteri ve sıralamalar.")
def _():
    b = lead("Cevher Baronu'nda uzun vadeli hedefin her şeyi bitirip **deprem** yapmak, başarımları toplamak ve sıralamada yükselmek.")
    b += shot("deprem", "Deprem onay menüsü", "Deprem menüsü: Başlat ve Vazgeç düğmeleri; iki kez onay ister.")
    b += sec("Deprem (prestij)", p("Deprem için **20 damarın hepsi 100. seviye**, **Oto Kırıcı 5/5**, **Kaya 25/25** ve **Ambar 15/15** olmalı. Neyin eksik olduğunu `/deprem` gösterir.") + kv([
        ("Ödül", "Her deprem gelirini kalıcı olarak **1,25 ile çarpar**; çarpan en çok **x4** olur."),
        ("Sıfırlananlar", "Paran, damarlar, Kaya, Oto Kırıcı, Ambar, Konveyör, Bütün Maden ve galeri kazı güçleri."),
        ("Kalanlar", "Temalar, kozmetikler, anahtarlar, hızlandırıcı ve zaman yolculukları, kalıcı boost, başarımlar, koleksiyon, günlük seri ve istatistikler."),
    ]))
    b += table(['Prestij', 'Gelir çarpanı'], [['0', 'x1,00'], ['1', 'x1,25'], ['2', 'x1,56'], ['3', 'x1,95'], ['4', 'x2,44'], ['5', 'x3,05'], ['6', 'x3,81'], ['7 ve üstü', 'x4,00']], num=(1,))
    b += callout("warn", "Geri alınamaz", "Deprem iki kez onay ister. Onayladıktan sonra madenin sıfırdan başlar.")
    b += sec("Başarımlar", p("`/basarimlar` ile görürsün; spawn'daki **Başarım Kürsüsü** de aynı listeyi açar. Ayrıca **L** tuşundaki başarımlar ekranında dallar halinde görünür.") +
             p("Vurmak, damar açmak, kazanmak, oynamak, koleksiyon toplamak ve deprem yapmak başarım açar. Ödüller para, hızlandırıcı, zaman yolculuğu ve **Baron Kasası anahtarıdır**; kazandığın anda hesabına eklenir. Tam liste: [Başarım Listesi](../baron-basarimlar/)."))
    b += sec("Koleksiyon defteri", p("Kayaya **elle** vururken arada bir buluntu çıkar (vuruş başına 500'de 1). Toplam **16 parça** var; her **4 yeni parça** 1 hızlandırıcı verir. Defterini `/koleksiyon` ile açarsın.") +
             details("Parçalar ve nadirlikleri", table(['Parça', 'Buluntu çıktığında gelme şansı'], [['Fosil', '%12,4'], ['Salyangoz Fosili', '%12,4'], ['Eski Fener', '%10,3'], ['Paslı Kazma', '%10,3'], ['Antik Sikke', '%8,2'], ['Kuvars Kristali', '%8,2'], ['Ametist', '%7,2'], ['Taşlaşmış Kanat', '%6,2'], ['Madenci Kaskı', '%5,2'], ['Eski Maden Haritası', '%5,2'], ['Gümüş Külçe', '%4,1'], ['Derinlik İncisi', '%3,1'], ['Ejder Pulu', '%3,1'], ['Yankı Parçası', '%2,1'], ['Yıldız Taşı', '%1,5'], ["Baron'un Tacı", '%0,52']], num=(1,))))
    b += sec("Sıralamalar", table(["Liste", "Neye göre"], [
        ["Servet", "Bugüne kadar kazandığın toplam para"],
        ["Prestij", "Deprem sayısı"],
        ["Haftanın Çalışkanları", "Bu hafta oyunda geçirdiğin süre"],
        ["Haftanın Beğenilenleri", "Bu hafta aldığın beğeni"],
    ]) + p("`/siralama` hepsini gösterir; spawn'daki heykeller de sırayla ilk 5'i gösterir. Haftalık listeler **pazartesi** sıfırlanır."))
    # ZENGIN:baron-prestij
    b += sec("Deprem öncesi kontrol listesi", ul([
        "20 damarın hepsi 100. seviye mi?",
        "Oto Kırıcı 5/5, Kaya 25/25, Ambar 15/15 mi?",
        "Eksikleri `/deprem` yazarak görürsün.",
        "Hızlandırıcı ve Zaman Yolculuğu gibi kalıcı eşyalar sıfırlanmaz; ama onaydan sonra geri dönüş yoktur.",
    ]))
    b += sec("Sık sorulanlar", details("Prestij çarpanı neye uygulanır?", p("Gelirine. Her deprem çarpanı 1,25 ile çarpar; en çok x4 olur (7. depremden sonra artmaz).")) +
             details("Başarımlar sıfırlanır mı?", p("Hayır. Başarımlar, koleksiyon, günlük seri ve istatistikler depremde kalır.")) +
             details("Haftalık sıralamalar ne zaman sıfırlanır?", p("Pazartesi.")))
    return b


@page("baron-kasalar", "Günlük Kasa ve Sandıklar",
      "Her gün açılan günlük kasa, Baron Kasası, Gardırop Sandığı ve kozmetikler.")
def _():
    b = lead("Cevher Baronu'nda üç kasa var: anahtar istemeyen **Günlük Kasa**, başarım ve etkinlik anahtarıyla açılan **Baron Kasası**, kozmetik veren **Gardırop Sandığı**.")
    b += shot("kasalar", "Spawn kasa alanı", "Baron Kasası, Günlük Kasa ve Gardırop Sandığı spawn meydanında.")
    b += sec("Günlük Kasa", p("Spawn'daki Günlük Kasa'ya tıkla ya da `/gunluk` yaz. **Anahtar gerekmez**, günde bir açılır ve **gece 00:00**'da (Türkiye saati) yenilenir. İçinden şansa göre bir ödül çıkar.") +
             table(["Ödül", "Temel şans"], [
                 ["5 dakikalık üretim kadar para", "%30"], ["10 dakikalık üretim kadar para", "%22"], ["20 dakikalık üretim kadar para", "%14"],
                 ["1 Hızlandırıcı", "%12"], ["30 dakikalık üretim kadar para", "%8"], ["1 Zaman Yolculuğu " + badge("nadir", "plain"), "%6"],
                 ["1 Baron anahtarı " + badge("nadir", "plain"), "%5"], ["2 Hızlandırıcı " + badge("nadir", "plain"), "%2"],
                 ["2 Baron anahtarı " + badge("nadir", "plain"), "%0,7"], ["1 günlük üretim kadar para " + badge("nadir", "plain"), "%0,3"],
             ], num=(1,)) +
             p("**Seri:** art arda her gün açarsan nadir ödüllerin şansı gün başına %2 artar (en çok %60). Serinin **7'nin katı** günlerinde nadir şansı ayrıca 2 katına, **5'in katı** günlerinde 1,5 katına çıkar. Bir gün atlarsan seri 1. güne döner."))
    b += details("Seri arttıkça nadir ödül şansı", table(['Seri günü', 'Nadir bir ödül çıkma şansı'], [['1. gün', '%14'], ['2. gün', '%14,2'], ['5. gün', '%20,9'], ['7. gün', '%26,7'], ['14. gün', '%29,1'], ['30. gün', '%27,8'], ['35. gün', '%34,3']], num=(1,)))
    b += sec("Baron Kasası", p("Anahtarlar **başarımlardan**, **etkinliklerden**, günlük kasadan ve kasanın kendisinden gelir. Spawn'daki sandığa tıkla ya da `/kasa` yaz.") +
             table(["İçinden çıkabilecekler", "Ayrıntı"], [
                 ["Para kesesi", "50 – 5.000 vuruşluk"],
                 ["Hızlandırıcı", "1 – 10 adet"],
                 ["Zaman Yolculuğu", "1 – 10 adet"],
                 ["Kişisel x2 kazanç", "30 dakika – 3 saat"],
                 ["Herkese boost", "2x ya da 3x para, 2x hız (10 – 30 dakika)"],
                 ["Kalıcı kazanç", "+%1, +%2 ya da +%2,6 (toplamda en çok +%50)"],
                 ["Baron anahtarı", "1, 2 ya da 5 adet"],
                 ["Koleksiyon parçası", "1 adet"],
             ]) + p("**Kaya Kırma** ödülü, kayaya o kadar kez vurmanın kazandıracağı parayı verir; tutarı parantez içinde yazar.") + details("32 ödülün tamamı ve şansları", table(['Ödül', 'Şans'], [['100 Kaya Kırma', '%10'], ['50 Kaya Kırma', '%9,6'], ['Hızlandırıcı x2', '%9'], ['Zaman Yolculuğu', '%8'], ['250 Kaya Kırma', '%7'], ['500 Kaya Kırma', '%6'], ['2 Hızlandırıcı', '%6'], ['1.000 Kaya Kırma', '%4'], ['3 Hızlandırıcı', '%4'], ['2 Zaman Yolculuğu', '%4'], ['1 Baron Anahtarı', '%4'], ['x2 Kazanç (30 dk)', '%3'], ['3 Zaman Yolculuğu', '%2,5'], ['Herkese 2x Para (10 dk)', '%2,4'], ['2.500 Kaya Kırma', '%2'], ['5 Hızlandırıcı', '%2'], ['x2 Kazanç (1 saat)', '%2'], ['Koleksiyon Parçası', '%2'], ['Herkese 2x Hız (10 dk)', '%1,8'], ['2 Baron Anahtarı', '%1,5'], ['Kalıcı +%1 Kazanç', '%1,4'], ['5 Zaman Yolculuğu', '%1,2'], ['5.000 Kaya Kırma', '%1'], ['Herkese 2x Para (30 dk)', '%1'], ['10 Hızlandırıcı', '%0,8'], ['x2 Kazanç (3 saat)', '%0,8'], ['Herkese 3x Para (10 dk)', '%0,8'], ['Herkese 2x Hız (30 dk)', '%0,8'], ['10 Zaman Yolculuğu', '%0,5'], ['Kalıcı +%2 Kazanç', '%0,5'], ['5 Baron Anahtarı', '%0,3'], ['Kalıcı +%2,6 Kazanç', '%0,1']], num=(1,))))
    b += sec("Gardırop Sandığı", p("Yalnızca görünüş verir. Anahtarı **mağazadan** alınır ya da **VIP** ile gelir. Sahip olduğun kalıcı kozmetikler tekrar çıkmaz.") +
             table(["Tür", "Şans", "Süre", "Çeşit"], [
                 ["Stil efektleri ve animasyonlar (19 grup)", "%28", "Kalıcı", "108"], ["Kıyafet", "%14", "Kalıcı", "16"], ["Vuruş efekti", "%14", "Kalıcı", "16"],
                 ["Pet", "%10", "30 gün", "8"], ["Unvan", "%8", "Kalıcı", "12"], ["Silah görünümü", "%8", "30 gün", "7"], ["Kazma görünümü", "%7", "30 gün", "8"],
                 ["Maden teması", "%7", "Kalıcı", "11"], ["Binek", "%4", "30 gün", "5"],
             ], num=(1, 3)) + p("Kazandıklarını `/gardirop` (kombinler dahil), `/pet`, `/binek` ve `/tema` ile seçersin. Hepsinin listesi: [Kozmetikler](../baron-kozmetikler/)."), anchor="gardirop-sandigi")
    # ZENGIN:baron-kasalar
    b += sec("Hangi kasa ne için", table(["Kasa", "Anahtar", "Ne verir"], [
        ["Günlük Kasa", "Gerekmez; günde bir", "Para, hızlandırıcı, anahtar"],
        ["Baron Kasası", "Başarım, etkinlik, günlük kasa", "Para, boost, kalıcı kazanç, koleksiyon parçası"],
        ["Gardırop Sandığı", "Mağaza ya da VIP", "Yalnızca kozmetik"],
    ]))
    b += sec("Sık sorulanlar", details("Günlük Kasa ne zaman yenilenir?", p("Gece 00:00'da (Türkiye saati).")) +
             details("Serimi kaybeder miyim?", p("Seri, art arda her gün açmana bağlıdır; atladığın gün seri kesilir. Seri 7'nin katı günlerde nadir şansı ayrıca 2 katına çıkarır.")) +
             details("Çok anahtarı tek tek mi açacağım?", p("Hayır. Kasa menüsündeki Hepsini Aç düğmesi elindeki anahtarların hepsini (en çok 100) animasyonsuz açar.")) +
             details("Aynı kozmetik tekrar çıkar mı?", p("Hayır. Sahip olduğun kalıcı kozmetikler tekrar çıkmaz.")))
    return b


@page("baron-etkinlikler", "Cevher Baronu Etkinlikleri",
      "Altın Saat, Kaçak Köstebekler, Meteor Yağmuru ve sohbet oyunları.")
def _():
    b = lead("Saatler Türkiye saatidir. Sıradaki etkinliği `/etkinlik` ile görürsün.")
    b += shot("meteor", "Meteor Yağmuru", "Meteor Yağmuru: meydana düşen göktaşına birlikte vurulur.")
    b += sec("Program", table(["Etkinlik", "Her gün", "Ne olur"], [
        ["Altın Saat", "12:30 ve 20:30", "30 dakika herkes 2 kat kazanır"],
        ["Kaçak Köstebekler", "14:00 ve 18:00", "Spawn'da köstebek yakalama"],
        ["Meteor Yağmuru", "16:00 ve 21:00", "Meydana düşen göktaşını birlikte kırma"],
        ["Sohbet Oyunu", "25 dakikada bir", "Sohbette ilk doğru yazan kazanır"],
    ]))
    b += sec("Kaçak Köstebekler", p("Spawn'a **50 köstebek** dağılır, **5 dakikan** var. Tıklayınca yakalarsın: normal köstebek 1 puan ve 10 saniyelik üretim, **Altın Köstebek** 5 puan ve 60 saniyelik üretim."))
    b += sec("Meteor Yağmuru", p("`/spawn` yazıp ışık sütununu takip et ve göktaşına vur. **5 dakika** içinde kırılmalı; oyuncu sayısı arttıkça canı da artar.") +
             p("En az **5 darbe** vuran herkes katkısı kadar para alır. Göktaşı kırılamazsa bu pay yarıya iner."))
    b += sec("Sıralama ödülü", p("Köstebek ve kırılan meteorda, en az **4 kişi** puan aldıysa ilk üç ödüllenir. Aynı bağlantıdaki hesaplardan yalnız biri ödül alır.") + table(["Sıra", "Para", "Anahtar"], [
        ["1.", "10 dakikalık üretim", "2 Baron anahtarı"], ["2.", "5 dakikalık üretim", "1 Baron anahtarı"], ["3.", "3 dakikalık üretim", "1 Baron anahtarı"],
    ]))
    b += sec("Sohbet Oyunu", p("Oyunda en az **2 kişi** varken karışık harf, cümle yazma ya da işlem sorusu gelir; **45 saniyen** var. Ödül 2 dakikalık üretim ve 1 hızlandırıcı. Aynı kişi üst üste iki kez kazanamaz."))
    # ZENGIN:baron-etkinlikler
    b += sec("Günlük akış", table(["Saat", "Etkinlik"], [
        ["12:30", "Altın Saat (30 dk, herkes 2 kat)"], ["14:00", "Kaçak Köstebekler"], ["16:00", "Meteor Yağmuru"],
        ["18:00", "Kaçak Köstebekler"], ["20:30", "Altın Saat (30 dk, herkes 2 kat)"], ["21:00", "Meteor Yağmuru"],
    ]) + p("Aralarda 25 dakikada bir sohbet oyunu gelir."))
    b += sec("Sık sorulanlar", details("Sıradaki etkinliği nasıl görürüm?", p("`/etkinlik` yaz; spawn'daki etkinlik panosu da geri sayımı gösterir.")) +
             details("Meteorda ödül almak için ne gerekir?", p("En az 5 darbe vurmalısın. Göktaşı kırılamazsa pay yarıya iner.")) +
             details("Sıralama ödülü kimlere verilir?", p("En az 4 kişi puan aldıysa ilk üçe. Aynı bağlantıdaki hesaplardan yalnız biri ödül alır.")) +
             details("Sohbet oyunu için kaç kişi gerekir?", p("Oyunda en az 2 kişi olmalı; cevap için 45 saniyen var.")))
    return b


@page("baron-basarimlar", "Başarım Listesi",
      "Cevher Baronu'ndaki 89 başarımın tamamı: şartları ve ödülleri.")
def _():
    b = lead("Toplam **89 başarım** var. Oyunda `/basarimlar` ile ilerlemeni görürsün; ödül, şart tamamlanınca kendiliğinden gelir. Tablodaki anahtarlar Baron Kasası anahtarıdır.")
    b += sec('Elle vuruş', table(['Başarım', 'Şart', 'Ödül'], [['İlk Darbe', 'Kayaya 1 kez vur', '10 para · 1 anahtar'], ['Kaya Kıran', 'Kayaya 100 kez vur', '15 saniyelik üretim (en az 100) · 1 hızlandırıcı · 1 anahtar'], ['Nasırlı Eller', 'Kayaya 500 kez vur', '45 saniyelik üretim · 1 anahtar'], ['Taş Yürek', 'Kayaya 1.000 kez vur', '2,5 dakikalık üretim · 1 hızlandırıcı · 1 zaman yolculuğu · 1 anahtar'], ['Balyoz', 'Kayaya 5.000 kez vur', '2,5 dakikalık üretim · 1 hızlandırıcı · 1 anahtar'], ['Dağ Deviren', 'Kayaya 10.000 kez vur', '3,8 dakikalık üretim · 1 zaman yolculuğu · 1 anahtar'], ['Kaya Kurdu', 'Kayaya 25.000 kez vur', '5 dakikalık üretim · 2 hızlandırıcı · 1 anahtar'], ['Demir Bilek', 'Kayaya 50.000 kez vur', '7,5 dakikalık üretim · 2 zaman yolculuğu · 1 anahtar']]))
    b += sec('Oto Kırıcı vuruşu', table(['Başarım', 'Şart', 'Ödül'], [['Makine Çalıştı', 'Oto Kırıcı 1.000 vuruş yapsın', '45 saniyelik üretim · 1 anahtar'], ['Yorulmaz Kazma', 'Oto Kırıcı 10.000 vuruş yapsın', '3,8 dakikalık üretim · 1 hızlandırıcı · 1 anahtar'], ['Durmak Yok', 'Oto Kırıcı 50.000 vuruş yapsın', '5 dakikalık üretim · 1 hızlandırıcı · 1 anahtar'], ['Demir Yürek', 'Oto Kırıcı 250.000 vuruş yapsın', '7,5 dakikalık üretim · 1 zaman yolculuğu · 1 anahtar'], ['Sonsuz Motor', 'Oto Kırıcı 1.000.000 vuruş yapsın', '15 dakikalık üretim · 3 hızlandırıcı · 1 zaman yolculuğu · 1 anahtar']]))
    b += sec('Damar açma', table(['Başarım', 'Şart', 'Ödül'], [['İlk Damar', '1 damar aç', '150 para · 1 anahtar'], ['İki Ocaklı', '2 damar aç', '30 saniyelik üretim · 1 hızlandırıcı · 1 anahtar'], ['Yüzey Ustası', '4 damar aç', '1,2 dakikalık üretim · 1 hızlandırıcı · 1 anahtar'], ['Derine Doğru', '6 damar aç', '1,9 dakikalık üretim · 1 anahtar'], ['Mağaracı', '8 damar aç', '2,5 dakikalık üretim · 1 zaman yolculuğu · 1 anahtar'], ['Yarı Yol', '10 damar aç', '3,8 dakikalık üretim · 1 hızlandırıcı · 1 anahtar'], ['Derin Taş', '12 damar aç', '3,8 dakikalık üretim · 1 zaman yolculuğu · 1 anahtar'], ['Lav Kokusu', '14 damar aç', '5 dakikalık üretim · 1 hızlandırıcı · 1 anahtar'], ['Lav Fatihi', '16 damar aç', '6,2 dakikalık üretim · 1 zaman yolculuğu · 1 anahtar'], ['Köklere İniş', '18 damar aç', '7,5 dakikalık üretim · 2 hızlandırıcı · 1 anahtar'], ['Dünyanın Kalbi', '20 damar aç', '7,5 dakikalık üretim · 3 hızlandırıcı · 2 zaman yolculuğu · 2 anahtar']]))
    b += sec('Madenci sayısı', table(['Başarım', 'Şart', 'Ödül'], [['Ekip Başı', 'Toplam 10 madencin olsun', '1,2 dakikalık üretim · 1 hızlandırıcı · 1 anahtar'], ['Küçük Kasaba', 'Toplam 25 madencin olsun', '2,5 dakikalık üretim · 1 anahtar'], ['Maden Ordusu', 'Toplam 50 madencin olsun', '3,8 dakikalık üretim · 1 zaman yolculuğu · 1 anahtar'], ['Sendika Başkanı', 'Toplam 75 madencin olsun', '5 dakikalık üretim · 1 hızlandırıcı · 1 anahtar'], ['Cevher Baronu', 'Toplam 100 madencin olsun', '7,5 dakikalık üretim · 2 hızlandırıcı · 1 zaman yolculuğu · 1 anahtar']]))
    b += sec('Damar seviyesi', table(['Başarım', 'Şart', 'Ödül'], [['Çırak', 'Bir damarı 10. seviye yap', '15 saniyelik üretim · 1 anahtar'], ['Kalfa', 'Bir damarı 25. seviye yap', '1,2 dakikalık üretim · 1 anahtar'], ['Usta', 'Bir damarı 50. seviye yap', '2,5 dakikalık üretim · 1 hızlandırıcı · 1 anahtar'], ['Baş Usta', 'Bir damarı 75. seviye yap', '3,8 dakikalık üretim · 1 anahtar'], ['Efsane Usta', 'Bir damarı 100. seviye yap', '5 dakikalık üretim · 1 zaman yolculuğu · 1 anahtar']]))
    b += sec('Toplam kazanç', table(['Başarım', 'Şart', 'Ödül'], [['İlk Birikim', 'Toplam 10.00K kazan', '15 saniyelik üretim · 1 anahtar'], ['Milyoner', 'Toplam 1.00M kazan', '1,2 dakikalık üretim · 1 anahtar'], ['Zengin', 'Toplam 100.0M kazan', '2,5 dakikalık üretim · 1 anahtar'], ['Kasa Dolu', 'Toplam 10.00B kazan', '2,5 dakikalık üretim · 1 hızlandırıcı · 1 anahtar'], ['Trilyoner', 'Toplam 1.00T kazan', '3,8 dakikalık üretim · 2 hızlandırıcı · 1 anahtar'], ['Hazine Bekçisi', 'Toplam 100.0T kazan', '3,8 dakikalık üretim · 1 zaman yolculuğu · 1 anahtar'], ['Altın Dağı', 'Toplam 10.00aa kazan', '5 dakikalık üretim · 2 hızlandırıcı · 1 anahtar'], ['Paranın Sonu', 'Toplam 1.00ab kazan', '7,5 dakikalık üretim · 2 hızlandırıcı · 1 zaman yolculuğu · 1 anahtar']]))
    b += sec('Kaya seviyesi', table(['Başarım', 'Şart', 'Ödül'], [['Keskin Kazma', 'Kayayı 1. seviye yap', '15 saniyelik üretim · 1 anahtar'], ['Bilenmiş Uç', 'Kayayı 5. seviye yap', '1,2 dakikalık üretim · 1 anahtar'], ['Çelik Kazma', 'Kayayı 10. seviye yap', '2,5 dakikalık üretim · 1 hızlandırıcı · 1 anahtar'], ['Elmas Uç', 'Kayayı 15. seviye yap', '3,8 dakikalık üretim · 1 anahtar'], ['Usta İşi', 'Kayayı 20. seviye yap', '5 dakikalık üretim · 1 hızlandırıcı · 1 anahtar'], ['Kusursuz Kazma', 'Kayayı 25. seviye yap', '7,5 dakikalık üretim · 1 zaman yolculuğu · 1 anahtar']]))
    b += sec('Oto Kırıcı seviyesi', table(['Başarım', 'Şart', 'Ödül'], [['Kurulum', 'Oto Kırıcıyı 1. seviye yap', '30 saniyelik üretim · 1 anahtar'], ['İkinci Vites', 'Oto Kırıcıyı 2. seviye yap', '1,2 dakikalık üretim · 1 anahtar'], ['Üçüncü Vites', 'Oto Kırıcıyı 3. seviye yap', '2,5 dakikalık üretim · 1 hızlandırıcı · 1 anahtar'], ['Tam Gaz', 'Oto Kırıcıyı 4. seviye yap', '3,8 dakikalık üretim · 1 anahtar'], ['Son Model', 'Oto Kırıcıyı 5. seviye yap', '7,5 dakikalık üretim · 1 zaman yolculuğu · 1 anahtar']]))
    b += sec('Bütün Maden', table(['Başarım', 'Şart', 'Ödül'], [['Bütünsel Bakış', 'Bütün Madeni 1. seviye yap', '45 saniyelik üretim · 1 anahtar'], ['Verim Artışı', 'Bütün Madeni 3. seviye yap', '2,5 dakikalık üretim · 1 anahtar'], ['Fabrika Düzeni', 'Bütün Madeni 5. seviye yap', '3,8 dakikalık üretim · 1 hızlandırıcı · 1 anahtar'], ['Sanayi Devi', 'Bütün Madeni 8. seviye yap', '5 dakikalık üretim · 1 hızlandırıcı · 1 anahtar'], ['Tam Verim', 'Bütün Madeni 10. seviye yap', '7,5 dakikalık üretim · 2 zaman yolculuğu · 1 anahtar']]))
    b += sec('Koleksiyon', table(['Başarım', 'Şart', 'Ödül'], [['Meraklı', '1 farklı parça bul', '15 saniyelik üretim · 1 anahtar'], ['Toplayıcı', '4 farklı parça bul', '1,2 dakikalık üretim · 1 hızlandırıcı · 1 anahtar'], ['Arkeolog', '8 farklı parça bul', '2,5 dakikalık üretim · 1 hızlandırıcı · 1 anahtar'], ['Müze Müdürü', '12 farklı parça bul', '3,8 dakikalık üretim · 1 zaman yolculuğu · 1 anahtar'], ['Eksiksiz Defter', '16 farklı parça bul', '7,5 dakikalık üretim · 3 hızlandırıcı · 1 zaman yolculuğu · 1 anahtar']]))
    b += sec('Oynama süresi', table(['Başarım', 'Şart', 'Ödül'], [['Isınma Turu', '30 dakika oyunda kal', '30 saniyelik üretim · 1 anahtar'], ['Vardiya', '1 saat oyunda kal', '1,2 dakikalık üretim · 1 hızlandırıcı · 1 anahtar'], ['Mesaiye Devam', '5 saat oyunda kal', '2,5 dakikalık üretim · 1 hızlandırıcı · 1 anahtar'], ['Kıdemli', '10 saat oyunda kal', '5 dakikalık üretim · 2 zaman yolculuğu · 1 anahtar'], ['Madenin Demirbaşı', '25 saat oyunda kal', '5 dakikalık üretim · 1 hızlandırıcı · 1 anahtar'], ['Ömür Törpüsü', '50 saat oyunda kal', '6,2 dakikalık üretim · 1 zaman yolculuğu · 1 anahtar'], ['Taş Devri', '100 saat oyunda kal', '7,5 dakikalık üretim · 2 hızlandırıcı · 1 anahtar'], ['Madenle Bir', '200 saat oyunda kal', '15 dakikalık üretim · 3 hızlandırıcı · 2 zaman yolculuğu · 1 anahtar']]))
    b += sec('Deprem', table(['Başarım', 'Şart', 'Ödül'], [['Sarsılmaz', '1 kez deprem yap', '5 hızlandırıcı · 3 zaman yolculuğu · 2 anahtar'], ['Artçı Sarsıntı', '2 kez deprem yap', '5 hızlandırıcı · 2 zaman yolculuğu · 1 anahtar'], ['Fay Hattı', '3 kez deprem yap', '6 hızlandırıcı · 2 zaman yolculuğu · 2 anahtar'], ['Yer Kabuğu', '5 kez deprem yap', '8 hızlandırıcı · 3 zaman yolculuğu · 2 anahtar'], ['Kıyamet Ustası', '10 kez deprem yap', '12 hızlandırıcı · 5 zaman yolculuğu · 3 anahtar']]))
    b += sec('Çevrimdışı kazanç', table(['Başarım', 'Şart', 'Ödül'], [['Uyurken Kazanan', 'Çevrimdışıyken 1.00M kazan', '1,2 dakikalık üretim · 1 anahtar'], ['Gece Vardiyası', 'Çevrimdışıyken 1.00B kazan', '3,8 dakikalık üretim · 1 hızlandırıcı · 1 anahtar'], ['Rüyada Servet', 'Çevrimdışıyken 1.00T kazan', '7,5 dakikalık üretim · 1 zaman yolculuğu · 1 anahtar']]))
    b += sec('Av ve boss', table(['Başarım', 'Şart', 'Ödül'], [['İlk Av', '1 boss yen', '2,5 dakikalık üretim · 1 anahtar'], ['Boss Avcısı', '25 boss yen', '5 dakikalık üretim · 1 hızlandırıcı · 1 anahtar'], ['Yeraltı Efsanesi', '100 boss yen', '10 dakikalık üretim · 2 hızlandırıcı · 1 zaman yolculuğu · 2 anahtar'], ['Kusursuz Savaş', 'Hiç kalp kaybetmeden 1 boss yen', '3,8 dakikalık üretim · 1 anahtar'], ['Dokunulmaz', 'Hiç kalp kaybetmeden 10 boss yen', '7,5 dakikalık üretim · 1 hızlandırıcı · 1 zaman yolculuğu · 1 anahtar'], ['Her Kattan Boss', '5 katın bossunu da yen', '15 dakikalık üretim · 3 hızlandırıcı · 2 zaman yolculuğu · 2 anahtar'], ['Pet Sahibi', '1 çarpan peti edin', '2,5 dakikalık üretim · 1 anahtar'], ['Tam Kadro', '5 çarpan peti edin', '15 dakikalık üretim · 2 hızlandırıcı · 2 zaman yolculuğu · 2 anahtar'], ['Sadık Dost', 'Bir peti 10. seviyeye çıkar', '5 dakikalık üretim · 1 hızlandırıcı · 1 anahtar'], ['Pet Ustası', 'Bir peti 30. seviyeye çıkar', '15 dakikalık üretim · 3 hızlandırıcı · 2 zaman yolculuğu · 2 anahtar']]))
    # ZENGIN:baron-basarimlar
    b += sec("Sık sorulanlar", details("Ödülü nasıl alırım?", p("Şart tamamlanınca ödül kendiliğinden gelir; ayrıca almana gerek yok.")) +
             details("Başarımlar nerede görünür?", p("`/basarimlar`, spawn'daki Başarım Kürsüsü ve L tuşundaki başarımlar ekranında.")) +
             details("Depremde başarımlarım gider mi?", p("Hayır, kalır.")) +
             details("Tablodaki anahtar hangisi?", p("Baron Kasası anahtarı."))
    )
    return b


@page("baron-kozmetikler", "Cevher Baronu Kozmetikleri",
      "Gardırop Sandığından çıkan kıyafet, efekt, unvan, pet, binek, kazma, silah, tema, 19 gruplık stil efektleri ve emote animasyonlarının tam listesi.")
def _():
    b = lead("Hepsi yalnızca görünüştür, kazancını değiştirmez. [Gardırop Sandığı](../baron-kasalar/#gardirop-sandigi)ndan çıkar. Yüzdeler hiçbirine sahip değilkenki şanstır; kalıcı bir kozmetiği kazandıkça o çekilişten düşer ve diğerlerinin şansı artar.")
    b += shot("gardirop", "Gardırop menüsü", "Gardırop: her bölümde sahip olduklarını seçersin.") + shot("emote", "Emote animasyonu", "Emote oynatan bir madenci.")
    b += sec("Dolap ve kombin", p("`/gardirop` ile açılan dolap koleksiyon menüsüdür: her bölümde kaç parçaya sahip olduğunu (x/y) görürsün. Dolabın altındaki **Kombin 1-3** düğmeleri seçili kozmetiklerini üç yuvaya kaydeder: boşsa ya da **Shift** ile tıklarsan kaydeder, doluysa tıklayınca giyer. Sahip olmadığın parça atlanır."))
    b += sec('Kıyafetler', p('Kalıcı. Madencinin üstündeki görünüm.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Korsan', '%1,4'], ['Ninja', '%1,3'], ['Noel Baba', '%1,1'], ['Aşçı', '%1,4'], ['İtfaiyeci', '%1,3'], ['Kovboy', '%1,3'], ['Şövalye', '%0,98'], ['Viking', '%0,98'], ['Büyücü', '%0,84'], ['Balkabağı', '%0,84'], ['Astronot', '%0,7'], ['Robot', '%0,7'], ['Melek', '%0,42'], ['Şeytan', '%0,42'], ['Kral', '%0,28'], ['Altın Baron', '%0,14']], num=(1,)))
    b += sec('Vuruş efektleri', p('Kalıcı. Kayaya vururken çıkan parçacıklar.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Nota', '%1,4'], ['Kar Tanesi', '%1,4'], ['Zümrüt Işığı', '%1,4'], ['Alev', '%1,2'], ['Büyü Harfleri', '%1,2'], ['Elektrik', '%1,1'], ['Kalp', '%0,96'], ['Işık Huzmesi', '%0,96'], ['Lav Damlası', '%0,96'], ['Kiraz Yaprağı', '%0,82'], ['Cadı Tozu', '%0,82'], ['Parıltı', '%0,55'], ['Portal', '%0,41'], ['Ruh Ateşi', '%0,41'], ['Sculk Ruhu', '%0,27'], ['Totem Patlaması', '%0,14']], num=(1,)))
    b += sec('Unvanlar', p('Kalıcı. Adının yanında görünür.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Kazmacı', '%1,1'], ['Köstebek', '%1'], ['Taş Ustası', '%0,96'], ['Gece Vardiyası', '%0,88'], ['Kristal Avcısı', '%0,8'], ['Lav Dalgıcı', '%0,72'], ['Altın El', '%0,64'], ['Derinlik Efendisi', '%0,56'], ['Sarsılmaz', '%0,48'], ['Servet Sahibi', '%0,4'], ['Patron', '%0,24'], ['Efsane Baron', '%0,12']], num=(1,)))
    b += sec('Petler', p('30 gün. Arkandan gelir; `/pet` ile seçilir.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Kedi', '%1,8'], ['Köpek', '%1,8'], ['Penguen', '%1,6'], ['Madenci Köstebek', '%1,4'], ['Slime Kral', '%1,4'], ['Baykuş', '%1,1'], ['Taş Golem', '%0,7'], ['Yavru Ejder', '%0,35']], num=(1,)))
    b += sec('Binekler', p('30 gün. Listede aşağı indikçe hızlanır; `/binek` ile binip inersin.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Binek Domuz', '%1,2'], ['Doru At', '%1,1'], ['Maden Vagonu', '%0,75'], ['Boz Kurt', '%0,62'], ['Kızıl Ejder', '%0,25']], num=(1,)))
    b += sec('Kazma görünümleri', p('30 gün. Madenci Kazmasının görünüşünü değiştirir.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Buzul', '%1,3'], ['Zümrüt', '%1,3'], ['Şeker', '%1,3'], ['Magma', '%1'], ['Kemik', '%1'], ['Galaksi', '%0,51'], ['Ejder', '%0,39'], ['Altın Baron', '%0,19']], num=(1,)))
    b += sec('Silah görünümleri', p('30 gün. [Av Salonu](../baron-av-salonu/#silah)nda ve boss savaşında elindeki silahın görünüşünü, sesini ve geri tepmesini değiştirir; hepsinin gücü varsayılan Damar Tüfeği ile aynıdır. `/gardirop` içindeki **Silahlar** sayfasından seçilir.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Gece Tabancası', '%2'], ['Altıpatlar', '%1,6'], ['Hafif Makineli', '%1,4'], ['Pompalı Tüfek', '%1,2'], ['Taarruz Tüfeği', '%0,99'], ['Keskin Nişancı', '%0,59'], ['Altın Tabanca', '%0,3']], num=(1,)))
    b += sec('Maden temaları', p('Kalıcı. Kaya ve maden blokları değişir; `/tema` ile seçilir.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Kar Dağı', '%0,64'], ['Volkan', '%0,64'], ['Kristal Mağara', '%0,64'], ['Çöl Kanyonu', '%0,64'], ['Terk Edilmiş Maden', '%0,64'], ['Derin Karanlık', '%0,64'], ['Nether Ocağı', '%0,64'], ['Meteor Krateri', '%0,64'], ['Demir Fabrikası', '%0,64'], ['Elmas Derinliği', '%0,64'], ['Zümrüt Ormanı', '%0,64']], num=(1,)))
    b += sec("Stil efektleri", p("Kalıcı. Gardırop Sandığının en büyük bölümü: çıkan ödüllerin **%28**'i bu 19 gruptan biridir (toplam 108 kozmetik). Her grupta tek bir stil seçilir. Efektler parçacık ve sesten oluşur; **emote ve animasyon** grupları ise karakterini oynatır. Hiçbiri kazancı değiştirmez."))
    b += sec('Yürüyüş İzleri', p('Madende yürürken arkanda kalır.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Kalp İzi', '%0,33'], ['Nota İzi', '%0,37'], ['Kar İzi', '%0,37'], ['Ateş İzi', '%0,29'], ['Büyü İzi', '%0,29'], ['Kıvılcım İzi', '%0,25'], ['Kiraz İzi', '%0,21'], ['Ruh İzi', '%0,12'], ['Totem İzi', '%0,062']], num=(1,)))
    b += sec('Vuruş Sesleri', p('Kayaya vurunca çıkan ses.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Kristal Sesi', '%0,37'], ['Davul Sesi', '%0,37'], ['Zil Sesi', '%0,33'], ['Çan Sesi', '%0,29'], ['Ksilofon Sesi', '%0,29'], ['Bas Sesi', '%0,25'], ['Demirci Sesi', '%0,16'], ['Ejder Sesi', '%0,062']], num=(1,)))
    b += sec('Beğeni Efektleri', p('Birini beğenince madeninde görünür.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Kalp Yağmuru', '%0,37'], ['Havai Fişek', '%0,29'], ['Konfeti', '%0,29'], ['Yıldız Sağanağı', '%0,16'], ['Totem Gösterisi', '%0,062']], num=(1,)))
    b += sec('Kazanç Yazısı', p('Vuruşta çıkan +para yazısının rengi.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Altın Yazı', '%0,37'], ['Mercan Yazı', '%0,37'], ['Gökyüzü Yazı', '%0,33'], ['Mor Yazı', '%0,29'], ['Kar Yazı', '%0,29'], ['Gökkuşağı Yazı', '%0,082']], num=(1,)))
    b += sec('Kombo Efektleri', p('Hızlı vuruş serisinde çıkar.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Kıvılcım Kombosu', '%0,37'], ['Alev Kombosu', '%0,29'], ['Kalp Kombosu', '%0,29'], ['Yıldız Kombosu', '%0,16'], ['Totem Kombosu', '%0,062']], num=(1,)))
    b += sec('Giriş / Çıkış', p('Oyuna girerken ve çıkarken gösteri.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Kıvılcım Girişi', '%0,37'], ['Duman Perdesi', '%0,33'], ['Şimşek Girişi', '%0,12'], ['Havai Fişek Girişi', '%0,16'], ['Ruh Girişi', '%0,12']], num=(1,)))
    b += sec('Ziyaretçi Karşılaması', p('Madenine biri gelince çıkan karşılama.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Sıcak Karşılama', '%0,37'], ['Kraliyet Karşılaması', '%0,21'], ['Madenci Selamı', '%0,33'], ['Kutlama', '%0,16']], num=(1,)))
    b += sec('Aura', p('Etrafında dönen parçacıklar.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Ateş Aurası', '%0,33'], ['Büyü Aurası', '%0,33'], ['Kar Aurası', '%0,33'], ['Ruh Aurası', '%0,16'], ['Yıldız Aurası', '%0,12'], ['Altın Aura', '%0,062']], num=(1,)))
    b += sec('Baş Üstü Bulutu', p('Başının üstünde küçük bir gösteri.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Yağmur Bulutu', '%0,37'], ['Kar Bulutu', '%0,37'], ['Kalp Bulutu', '%0,29'], ['Nota Bulutu', '%0,29'], ['Yıldız Bulutu', '%0,12']], num=(1,)))
    b += sec('Işık Halkası', p('Ayaklarının altında renkli halka.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Altın Halka', '%0,37'], ['Mercan Halka', '%0,37'], ['Gökyüzü Halka', '%0,33'], ['Zümrüt Halka', '%0,29'], ['Mor Halka', '%0,21']], num=(1,)))
    b += sec('Bekleme Efekti', p('Bir süre kıpırdamayınca çıkar.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Kalpli Bekleme', '%0,33'], ['Notalı Bekleme', '%0,33'], ['Dumanlı Bekleme', '%0,29'], ['Kıvılcımlı Bekleme', '%0,16']], num=(1,)))
    b += sec('Deprem Gösterisi', p('Deprem atınca çıkan gösteri.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Havai Fişek Şöleni', '%0,33'], ['Yıldırım Fırtınası', '%0,21'], ['Totem Yağmuru', '%0,12'], ['Ruh Fırtınası', '%0,12']], num=(1,)))
    b += sec('Kaya Patlaması', p('Kayaya vurunca ekstra patlama.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Ateş Patlaması', '%0,33'], ['Kristal Patlaması', '%0,33'], ['Altın Patlaması', '%0,21'], ['Sihir Patlaması', '%0,25'], ['Yıldız Patlaması', '%0,12']], num=(1,)))
    b += sec('Işınlanma Efekti', p('Madene ışınlanırken çıkar.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Portal', '%0,33'], ['Duman', '%0,33'], ['Işık Huzmesi', '%0,25'], ['Kıvılcım', '%0,25']], num=(1,)))
    b += sec('Başarım Sesi', p('Başarım kazanınca çalan ses.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Arp Sesi', '%0,37'], ['Gong', '%0,29'], ['Fanfar', '%0,21'], ['Kristal Çınlaması', '%0,21']], num=(1,)))
    b += sec("Emote'lar", p('Karakterin üstünde oynar: `/emote <ad>` yazarak ya da menüden tıklayarak.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Çay İçme', '%0,37'], ['El Sallama', '%0,41'], ['Dans', '%0,33'], ['Robot Dansı', '%0,21'], ['Disko Dansı', '%0,16'], ['Alkış', '%0,37'], ['Selam', '%0,33'], ['Reverans', '%0,29'], ['Kalp', '%0,33'], ['Zafer', '%0,25'], ['Ağlama', '%0,29'], ['Gülme', '%0,33'], ['Düşünme', '%0,33'], ['Yorgunluk', '%0,29'], ['Kazma Çevirme', '%0,21'], ['Kazma Sallama', '%0,21'], ['Baron Pozu', '%0,082'], ['Yemek Yeme', '%0,33']], num=(1,)))
    b += sec('AFK Animasyonu', p('Bir süre kıpırdamayınca karakterin oynar.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Oturma', '%0,37'], ['Uyuma', '%0,33'], ['Kamp Ateşi', '%0,25'], ['Kitap Okuma', '%0,25'], ['Balık Tutma', '%0,21'], ['Yıldız İzleme', '%0,16'], ['Oturarak Çay', '%0,21']], num=(1,)))
    b += sec('Giriş Animasyonu', p('Oyuna girerken oynar.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Gökten Düşme', '%0,21'], ['Portaldan Çıkma', '%0,16']], num=(1,)))
    b += sec('Çıkış Animasyonu', p('Oyundan çıkarken oynar.') + table(['Ad', 'Sandıktan çıkma şansı'], [['Uçup Gitme', '%0,21'], ['Işınlanma Işığı', '%0,16']], num=(1,)))
    # ZENGIN:baron-kozmetikler
    b += sec("Sık sorulanlar", details("Kozmetikler kazancımı artırır mı?", p("Hayır. Hepsi yalnızca görünüştür.")) +
             details("Süreli kozmetik bitince ne olur?", p("Pet, binek, kazma ve silah görünümleri 30 gün geçerlidir; diğer kozmetikler kalıcıdır.")) +
             details("Seçimleri nasıl kaydederim?", p("`/gardirop` altındaki Kombin 1-3 düğmeleri seçili kozmetiklerini kaydeder, sonra tek tıkla yüklersin.")) +
             details("Nereden seçerim?", p("`/gardirop`, `/pet`, `/binek` ve `/tema`.")))
    return b


@page("baron-av-salonu", "Av Salonu ve Bosslar",
      "3. depremden sonra açılan Av Salonu: yaratık avı, Boss Anahtarı, 5 boss, çarpan petleri ve günlük av kontratı.")
def _():
    b = lead("Av Salonu madenin altındaki savaş katlarıdır. Yaratık keserek **Boss Anahtarı** biriktirir, bossu yenip **çarpan peti** kazanırsın. Petler bütün kazancını kalıcı olarak artırır ve depremde silinmez.")
    b += shot("av-portali", "Av Salonu portalı", "Madendeki Av Salonu portalı: içeri akan erimiş damar.")
    b += sec("Nasıl girilir?", p("Madendeki erimiş damar portalına yürü: seni doğrudan **Kat 1**'e alır. Üst kata, salonun sonunda **Boss Kapısı**'nın yanındaki kat kapısından yürüyerek geçersin: Kat 1'den 2'ye, 2'den 3'e. Alt kata dönüş kapısı da çıkışın yanındadır. Kat kilidi deprem sayına bağlıdır; `/avsalon` menüsünde hangi katların açık olduğunu görürsün.") + table(["Kat", "Salon", "Boss", "Açılır"], [
        ["1", "Çimen Ocağı", "Kaya Kurdu", "3. deprem"], ["2", "Yosunlu Kaya", "Pas Devi", "4. deprem"], ["3", "Derin Taş", "Prizma Ana", "5. deprem"],
        ["4", "Kızıl Kaya", "Karanlık Vekil", "6. deprem"], ["5", "Kristal Salon", "Cevher Golemi", "7. deprem"],
    ], num=(0,)))
    b += sec("Silah", p("Salona ya da boss arenasına girince eline **Damar Tüfeği** verilir, çıkınca geri alınır. Mermi gerçekten uçar: uzaktaki hareketli yaratığın biraz önüne nişan al.") +
             table(["Tuş", "Ne yapar"], [["Sağ tık (basılı tutabilirsin)", "Ateş eder"], ["Sol tık ya da Q", "Şarjör değiştirir (yaklaşık 1 saniye)"]]) +
             p("Şarjörde **12 mermi** vardır; bitince kendiliğinden değişir. Kalan mermini ekranın altında görürsün.") +
             shot("silahlar", "Silah görünümleri", "Damar Tüfeği ve Gardırop Sandığından çıkan 7 silah görünümü.") +
             p("Silahın görünüşünü [Gardırop Sandığı](../baron-kozmetikler/)ndan çıkan 7 silahla değiştirebilirsin. Hepsinin gücü aynıdır."), anchor="silah")
    b += sec("Salonda av", p("Yaratıklar dalga dalga, gruplar halinde **her yönden** gelir; onları yalnız sen görürsün. Uzağa kaçmak kurtarmaz: geride kalan yaratık yeniden çevrende belirir.") +
             table(["Dalga", "Yaratık (petsiz)"], [["1", "20"], ["2", "25"], ["3", "30"], ["5", "40"], ["7", "50"], ["10", "65"], ["13 ve sonrası", "80 (en çok)"]], num=(1,)) +
             p("Her dalgada yaratıklar biraz hızlanır, 4. dalgadan sonra dayanıklılıkları da artar. Her **5. dalgada** elit gelir. Pet seviyen yükseldikçe dalgalar biraz kalabalıklaşır. Aynı anda salonda en çok 30 yaratık olur.") +
             p("**3 kalbin** var: vuruş yiyince bir, elit vurursa iki kalp gider. 15 saniye vurulmazsan ya da dalgayı bitirirsen bir kalp dolar. Kalplerin biterse madenine dönersin.") +
             p("Çıkmak için güneydeki taş kemerin önündeki maden girişine yürü.") + table(["Yaratık", "Anahtar puanı"], [["Sürü", "1"], ["Hızlı", "3"], ["Elit", "5"]], num=(1,)) +
             p("**500 puan = 1 Boss Anahtarı.** Her katın anahtarı ayrıdır, en çok **5** biriktirirsin."))
    b += sec("Boss savaşı", p("Kuzeydeki **Boss Kapısı**'nda eğil: 1 anahtar harcanır ve arenaya girersin. Bossun saldırılarını yerdeki işaretlerden oku; burada da 3 kalbin var. Kapıya yürürsen savaştan kaçmış sayılırsın ve anahtar geri gelmez.") +
             table(["Kat", "Boss canı", "Düşen pet", "Pet bonusu (Sv. 30)"], [
                 ["1", "300", "Kaya Kurdu yavrusu", "+%15"], ["2", "345", "Pas Devi yavrusu", "+%25"], ["3", "397", "Prizma kedisi", "+%35"],
                 ["4", "456", "Gölge Fener", "+%45"], ["5", "525", "Mini Golem", "+%60"]], num=(1,)))
    b += sec("Çarpan petleri", p("Her boss kesişinde petin düşme şansı **%20**, en geç **25. kesişte** garanti. Pet zaten sendeyse kesiş XP verir: 100 XP, hiç kalp kaybetmeden kazanırsan 150 XP, pet tekrar düşerse +300 XP.") +
             p("Petler en çok **30. seviyeye** çıkar. Beş pet de 30. seviyedeyken kazancın **x2,80** olur. Pet seviyesi salonda yaratık kesmeyi de kolaylaştırır: ilk dalgalarda sürü yaratığı petsiz 3 mermide ölür, 13. seviyeden sonra tek mermide. 10. seviyede mermin yakındaki yaratıklara da vurur (süpürme), 23. seviyede zincir vuruşu açılır.") +
             p("`/avpet` menüsünden petlerini, XP'lerini ve toplam çarpanını görürsün. Seçtiğin petler başının etrafında uçar: oyuncu 1, VIP 2, MVIP 3, PVIP 5 pet gösterebilir. Bu yalnızca görünüştür, çarpana bütün petlerin sayılır."))
    b += sec("Günlük Av Kontratı", p("Her gün yenilenir (Türkiye saatiyle gece yarısı). `/avpet` menüsünün üstünde görünür.") + table(["Görev", "Ödül"], [
        ["Salonda 250 yaratık kes ve herhangi bir katta 1 boss yen", "10 dakikalık üretim, 1 hızlandırıcı, 1 Boss Anahtarı (son girdiğin kat)"]]))
    b += sec("Av başarımları", table(["Başarım", "Şart"], [
        ["İlk Av", "1 boss yen"], ["Boss Avcısı", "25 boss yen"], ["Yeraltı Efsanesi", "100 boss yen"], ["Kusursuz Savaş", "Hiç kalp kaybetmeden 1 boss yen"],
        ["Dokunulmaz", "Hiç kalp kaybetmeden 10 boss yen"], ["Her Kattan Boss", "5 katın bossunu da yen"], ["Pet Sahibi", "1 pet edin"],
        ["Tam Kadro", "5 pet edin"], ["Sadık Dost", "Bir peti 10. seviyeye çıkar"], ["Pet Ustası", "Bir peti 30. seviyeye çıkar"]]))
    b += sec("Sık sorulanlar", details("Silah neden envanterimde yok?", p("Silah yalnızca Av Salonunda ve boss arenasında elinde olur. Çıkınca kendiliğinden gider, girince dolu şarjörle geri gelir.")) +
             details("Depremde petlerim gider mi?", p("Hayır. Petler, seviyeleri ve anahtarların depremden etkilenmez.")) +
             details("Başkası benim yaratıklarımı görür mü?", p("Hayır. Salondaki yaratıkları ve bossu yalnız sen görürsün.")) +
             details("Anahtar stoğum doluysa ne olur?", p("Çubuk dolu bekler; bir anahtar harcayınca dolmaya devam eder.")) +
             details("Bossta yenilirsem?", p("Anahtar harcanmış olur; salona dönersin ve yeni anahtarla tekrar deneyebilirsin.")))
    return b


@page("baron-gorevler", "Baron Günlük Görevleri",
      "Her gün sana özel kolay, orta ve zor maden görevi; para, x2 boost ve Baron Kasası anahtarı kazandırır.")
def _():
    b = lead("`/quests` yazınca **sana özel** maden görevlerin açılır: bir kolay, bir orta, bir zor. Herkesin görevi farklı olabilir ve her gece yenilenir. `/gorevler` menüsünün sağ altındaki **Maden Görevleri** kitabından da girilir. Görevi bitirdiğin anda ödülün verilir.")
    b += stats([("1 + 1 + 1", "Günlük görev"), ("30 dk x2", "Üçünü bitirme ödülü"), ("/quests", "Menü")])
    b += sec("Görevler ve ödüller", table(["Zorluk", "Her gün biri düşer", "Ödül"], [
        [badge("Kolay", "easy"), "Elle 300 vuruş · 5 yükseltme · 15 dakika oyna", "500 taş kırma parası"],
        [badge("Orta", "medium"), "Elle 1.500 vuruş · 20 yükseltme · 45 dakika oyna", "1.500 taş kırma parası + 10 dk x2"],
        [badge("Zor", "hard"), "Elle 4.000 vuruş · 50 yükseltme · 90 dakika oyna · 1 yeni buluntu", "4.000 taş kırma parası + 1 Baron Kasası anahtarı"],
        ["Üçünü de bitir", "—", "30 dakika sana özel x2"],
    ]))
    b += callout("info", "“Taş kırma parası” ne demek?", "Ödül sabit bir sayı değildir: o kadar kez elle vursaydın ne kazanacaksan onu alırsın. Madenin geliştikçe ödül de büyür.")
    b += sec("Av Salonu görevi", p("**3. depreme** ulaşıp [Av Salonu](../baron-av-salonu/)'nu açtıysan her gün dördüncü bir görev daha gelir: 150 yaratık kes, 1 boss kes ya da hasar almadan 1 boss kes. Ödülü 4.000 taş kırma parası + 1 Baron Kasası anahtarıdır."))
    b += sec("Mistik Görevler ve Gizemli Kutular", p("`/gorevler` menüsündeki ortak görevler **Mistik Puan** verir. Puanla **Lobi**'deki Gizemli Kutular'dan Baron ödülü alabilirsin; ödül Baron'a girdiğinde verilir.") + table(["Kutu", "Fiyat", "Baron için neler çıkabilir"], [
        ["Sıradan", "100 puan", "300 ya da 600 taş kırma parası, Baron Kasası anahtarı, 15 dk x2"],
        ["Nadir", "300 puan", "1.500 taş kırma parası, Baron Kasası anahtarı, 1 saat x2, herkese 15 dk x2"],
        ["Efsanevi", "800 puan", "5.000 taş kırma parası, 3 Baron Kasası anahtarı, 3 saat x2, herkese 1 saat x2"],
    ]))
    return b
