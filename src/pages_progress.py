from lib import *

PAGES = []


def page(slug, title, desc):
    def deco(fn):
        PAGES.append({"slug": slug, "title": title, "desc": desc, "body": fn()})
        return fn
    return deco


@page("gunluk-gorevler", "Günlük Görevler",
      "Sana özel 3 ada görevi ve ortak Mistik Görevler; Shard, Kırmızı Shard ve Mistik Puan kazandırır.")
def _():
    b = lead("`/quests` (takma adlar: `/dailyquests`, `/dquests`) **sana özel** günlük görevlerini açar: bir kolay, bir orta, bir zor. Herkesin görevi farklı olabilir. Görevler her gece yenilenir. Aynı menüye spawndaki görev NPC'sinden ya da `/gorevler` menüsünün sağ altındaki **Ada Görevleri** kitabından da girilir. Görevi bitirdiğin anda ödülün verilir.")
    b += stats([("1 + 1 + 1", "Ada görevi"), ("+5.000", "Üçünü bitirme ödülü"), ("/gorevler", "Mistik Görevler")])
    b += sec("Ödüller", table(["Zorluk", "Shard", "Kırmızı Shard"], [
        [f"{badge('Kolay', 'easy')}", "1.000", "2"],
        [f"{badge('Orta', 'medium')}", "2.500", "5"],
        [f"{badge('Zor', 'hard')}", "7.500", "7"],
        ["Üçünü de bitir", "5.000", "—"],
    ], num=(1, 2)) + p("Üç görevi de bitirirsen günde **16.000 Shard** ve **14 Kırmızı Shard** kazanırsın."))
    b += sec("Kolay görevler", ul([
        "15 creeper, 25 zombi, 20 örümcek ya da 5 domuz öldür",
        "8 sandık, 24 tuğla, 1 pasta ya da 8 ekmek üret",
        "8 inek sağ, 12 koyun kırk",
        "20 meşe fidanı dik, 64 toprak yerleştir",
        "32 meşe kütüğü kır, 15 elma topla",
        "Jeneratöründe 1 demir cevheri kır",
    ]))
    b += sec("Orta görevler", ul([
        "10 enderman, 6 phantom, 3 cadı ya da 10 iskelet öldür",
        "3 kömür bloğu ya da 6 altın elma üret",
        "Fırında 48 altın ya da 96 demir külçesi erit",
        "32 nether kuvarsı, 64 netherrack kaz; jeneratöründe ancient debris kır",
        "3 balon balığı ye",
    ]))
    b += sec("Zor görevler", ul([
        "Nether jeneratöründe 8 ancient debris kaz",
        "Bir wither yap ve öldür",
        "4 end kristali üret",
        "End jeneratöründe 10 zümrüt ya da 10 elmas cevheri kaz",
        "1 elmas bloğu ya da 1 zümrüt bloğu yerleştir",
    ]))
    b += callout("tip", "Jeneratör görevleri", "“Jeneratöründe …” yazan görevler [Cevher Üreteci](../cevher-ureteci/) ister. Üretecini yükseltmeden ancient debris ve End cevherleri çıkmaz. Nether ve End blokları Nether/End jeneratörlerinden de çıkar.")
    b += callout("info", "Kırmızı Shard nedir?", "Kırmızı Shard, demirhanede silah dövmek için kullanılan birimdir. Ayrıntı: [Para Birimleri](../para-birimleri/).")
    b += callout("info", "Neler sayılmaz?", "Kendi koyduğun bloğu kırmak ve bir oyuncunun yere attığı eşyayı toplamak göreve sayılmaz. Yaratıcı ve izleyici modundayken görev ilerlemez.")
    # ZENGIN:gunluk-gorevler
    b += sec("Mistik Görevler", p("`/gorevler` (ya da `/mistik`) Skyblock, Cevher Baronu ve Lobi'de **ortak** görev listesidir. Her gün **5 günlük** görev (2 Skyblock, 2 Baron, 1 Lobi) ve ayrıca **3 haftalık** görev vardır. Günlükler her gece, haftalıklar pazartesi yenilenir. Ödül **Mistik Puan**'dır. Boss görevleri yalnızca [Av Salonu](../baron-av-salonu/) açık olan oyunculara görünür.") + table(["Örnek görev", "Puan"], [
        ["Skyblock'ta 20 dakika oyna", "25"],
        ["Mesleklerinde 300 işlem yap", "35"],
        ["Zindanda 3 kat bitir", "50"],
        ["Bir düello yap", "25"],
        ["Sunucuya oy ver", "30"],
        ["Mesleklerinde 3.000 işlem yap (haftalık)", "200"],
        ["5 farklı gün görev bitir (haftalık)", "250"],
    ], num=(1,)))
    b += sec("Gizemli Kutular", p("Mistik Puan, **Lobi**'deki Gizemli Kutular'da harcanır (`/lobi`). Kutudan Skyblock ödülü çıkarsa Skyblock'a girdiğinde, Baron ödülü çıkarsa Baron'a girdiğinde verilir. Kutuya **sağ tıklayınca** içindekiler ve şansları görünür.") + table(["Kutu", "Fiyat", "Skyblock'tan neler çıkabilir"], [
        ["Sıradan", "100 puan", "5.000 Shard, AFK anahtarı, 32 pişmiş et, 8 elmas, 15 dk meslek boostu"],
        ["Nadir", "300 puan", "25.000 Shard, Tomurcuk anahtarı, 32 elmas, 8 altın elma, meslek boostu"],
        ["Efsanevi", "800 puan", "100.000 Shard, Çiçek anahtarı, netherite, büyülü altın elma, uzun meslek boostu"],
    ]))
    b += sec("Günlük rutin", steps([
        ("Görevleri aç", "`/quests` yaz. Bir kolay, bir orta, bir zor görev görürsün."),
        ("Jeneratör görevlerine dikkat", "Üreteç seviyen yetmiyorsa o görevi önce planla; Nether ve End blokları sadece jeneratörden çıkar."),
        ("Üçünü bitir", "Günde toplam 16.000 Shard ve 14 Kırmızı Shard kazanırsın."),
        ("Yarın tekrar gel", "Görevler her gece yenilenir."),
    ]))
    b += sec("Sık sorulanlar", details("Haftada ne kadar kazanırım?", p("Her gün üçünü de bitirirsen 7 günde 112.000 Shard ve 98 Kırmızı Shard.")) +
             details("Zor görevi yapamıyorum.", p("Jeneratör görevleri Cevher Üreteci yükseltmesi ister; üretecini yükseltmeden ancient debris ve End cevherleri çıkmaz.")) +
             details("Kırmızı Shard ne işe yarar?", p("Demirhanede silah dövmek için kullanılır.")))
    return b


@page("meslekler", "Meslekler",
      "5 meslek, seviye sistemi ve kazanç. Aynı anda bir meslek seçersin.")
def _():
    b = lead("`/meslek` ile meslek seçersin. Aynı anda **1 meslek** yapabilirsin (VIP **2**, MVIP **3**, PVIP **4**). Mesleğinin işini yaptıkça **Shard** ve **tecrübe** kazanırsın.")
    b += sec("Meslekler", table(["Meslek", "Neyi yapınca kazanırsın"], [
        ["Çiftçi", "Ekin hasat etmek, hayvan yetiştirmek"],
        ["Madenci", "Taş ve cevher kazmak"],
        ["Oduncu", "Odun kesmek"],
        ["Balıkçı", "Balık tutmak"],
        ["Avcı", "Yaratık öldürmek"],
    ]))
    b += sec("Seviye ve kazanç", kv([
        ("En yüksek seviye", "**100**"),
        ("Seviye atlama", "Her seviye bir öncekinden daha çok tecrübe ister."),
        ("Para bonusu", "Kazandığın işin piyasa değerinin yaklaşık **%5 ile %15** kadarı, seviyeyle artar."),
        ("Saatlik sınır", "Her meslekte saatte kazanabileceğin para sınırlıdır; seviye arttıkça sınır yükselir."),
        ("Can bonusu", "Seviye atladıkça en fazla **+20 can** (10 kalp) kazanırsın."),
        ("AFK", "AFK iken kazanç ve tecrübe gelmez."),
    ]))
    b += callout("info", "Ödüller", "10, 25, 50, 75 ve 100. seviyelerde Shard ve anahtar ödülü alırsın. 100. seviyede ustalık unvanı kazanırsın.")
    b += p("Sıralamayı `/meslek` menüsünden görebilirsin. Eski `/jobs` ve `/skills` komutları da aynı menüyü açar.")
    # ZENGIN:meslekler
    b += sec("Nasıl ilerlersin", steps([
        ("Mesleğini seç", "`/meslek` menüsünden beş meslekten birini seç. İstediğin zaman değiştirebilirsin; açık slotun kadar meslek aktif olur."),
        ("İşini yap", "Çiftçiysen ekin hasat et, madenciysen taş ve cevher kaz. Her doğru iş tecrübe ve para kazandırır."),
        ("Seviye atla", "Seviye arttıkça Shard bonusun büyür. 100. seviye en yüksektir."),
        ("Ödülleri al", "10, 25, 50, 75 ve 100. seviyelerde Shard ve anahtar ödülü gelir."),
    ]))
    b += sec("Rütbeye göre meslek sayısı", table(["Rütbe", "Aynı anda meslek"], [["Rütbesiz", "1"], ["VIP", "2"], ["MVIP", "3"], ["PVIP", "4"]], num=(1,)) + p("Daha çok meslek açmak aynı işlerden daha çok kazanç demektir, ama her mesleğin saatlik para sınırı ayrıdır."))
    b += sec("İpuçları", ul([
        "AFK iken kazanç ve tecrübe gelmez; oyunda hareket etmeden beklemek işe yaramaz.",
        "Can bonusu seviyeyle birlikte gelir; en fazla +20 can (10 kalp) kazanırsın.",
        "Rütbeyle gelen ek meslek slotları için [Rütbeler](../rutbeler/) sayfasına bak.",
    ]))
    b += sec("Sık sorulanlar", details("Eski /jobs ve /skills komutları ne oldu?", p("Aynı `/meslek` menüsünü açarlar. Meslekler ve beceriler tek sistemde birleşti.")) +
             details("En iyi meslek hangisi?", p("Yaptığın işe bağlı. Zaten çiftçilik yapıyorsan Çiftçi, madende vakit geçiriyorsan Madenci en doğal seçimdir.")))
    return b


@page("madencilik-sansi", "Madencilik Şansı",
      "Blok kırarken şansa bağlı kazanılan ekstra Kırmızı Shard.")
def _():
    b = lead("Taş ve cevher kırarken küçük bir şansla **+1 Kırmızı Shard** düşer. Ekranda “Şanslı buluş: +1” yazısı çıkar. Oyuncunun kendi koyduğu bloklar sayılmaz.")
    b += table(["Blok", "Şans"], [
        ["Taş, Netherrack, Nether altını cevheri, End taşı", "%1"],
        ["Kömür, Demir, Lapis, Redstone, Nether kuvarsı", "%2"],
        ["Elmas cevheri", "%7"],
        ["Ancient Debris", "%10"],
        ["Zümrüt cevheri", "%15"],
    ], num=(1,))
    b += callout("tip", None, "Cevheri yüksek oranda veren bir [Cevher Üreteci](../cevher-ureteci/) hem Shard hem Kırmızı Shard getirir.")
    # ZENGIN:madencilik-sansi
    b += sec("Nasıl çalışır", steps([
        ("Bloğu kır", "Tablodaki bloklardan birini kır. Kendi koyduğun bloklar sayılmaz; yalnızca doğal bloklar ve üreteçten çıkanlar şans atar."),
        ("Şans atılır", "Her kırışta bir kez, bloğun yüzdesi kadar şansla zar atılır. Tutarsa +1 Kırmızı Shard düşer, tutmazsa bir şey olmaz."),
        ("Haber gelir", "Ekranın altında “Şanslı buluş: +1” yazısı çıkar. Bir kırışta en fazla +1 düşer."),
        ("Bakiyene eklenir", "Kırmızı Shard doğrudan hesabına yazılır. Harcama yeri Demirhane'dir ([Demirci](../demirci/))."),
    ]))
    b += sec("Ortalama ne kadar kazanırsın", p("Şans yüzdesi, her 100 kırışta ortalama kaç Kırmızı Shard düşeceğini gösterir. Bu bir ortalamadır; kısa sürede az ya da çok çıkabilir.") + table(["Blok", "100 blokta ortalama", "1.000 blokta ortalama"], [
        ["Taş, Netherrack, Nether altını cevheri, End taşı", "1", "10"],
        ["Kömür, Demir, Lapis, Redstone, Nether kuvarsı", "2", "20"],
        ["Elmas cevheri", "7", "70"],
        ["Ancient Debris", "10", "100"],
        ["Zümrüt cevheri", "15", "150"],
    ], num=(1, 2)) + p("Çok taş kırarak da çok cevher kırarak da ilerlersin. Zümrüt ve Ancient Debris az bulunur ama bulduğunda en iyi şans oradadır."))
    b += sec("İpuçları", ul([
        "Taş sayısı çok olduğu için en hızlı birikim üreteçte taş kırmaktır. Üreteci yükseltirsen cevher oranı da artar ([Cevher Üreteci](../cevher-ureteci/)).",
        "Kendi koyduğun bloğu kırıp tekrar koyarak şans kasamazsın; bunlar sayılmaz.",
        "Kırmızı Shard ayrı bir para birimidir. Shard ile karıştırma: [Para Birimleri](../para-birimleri/).",
    ]))
    b += sec("Sık sorulanlar", details("Şanslı buluşta birden fazla Kırmızı Shard düşer mi?", p("Hayır. Her kırışta en fazla +1 düşer.")) +
             details("Hangi blok en çok Kırmızı Shard getirir?", p("Yüzdesi en yüksek olan **Zümrüt cevheri** (%15). Ardından Ancient Debris (%10) ve Elmas cevheri (%7) gelir.")) +
             details("Kırmızı Shard başka nereden gelir?", p("Günlük görevler, Skyblock Pass ve Ejderha etkinliği de verir. Tam liste: [Para Birimleri](../para-birimleri/).")))
    return b
