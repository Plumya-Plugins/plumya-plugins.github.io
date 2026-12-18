"""Son değişiklikler. EN YENİ EN ÜSTTE yazılır.

Her değişiklikte buraya bir satır ekle ve `python3 build.py` çalıştır:
  - ana sayfadaki "Son Değişiklikler" kutusu ilk 5 kaydı gösterir,
  - sitenin altındaki "Son güncelleme" tarihi ilk kaydın tarihinden alınır.
"""

CHANGELOG = [
    {"date": "18 Aralık 2026", "title": "Wiki Ana Sayfası Yenilendi", "desc": "Sunucu seçimi yatay kartlara geçti; Cevher Baronu sayfalarına ipuçları ve sık sorulanlar eklendi", "href": "baron/",
     "ekle": ["Sunucu seçimi artık yatay ve temaya uygun", "Cevher Baronu rehberlerine ilk 10 dakika, ipuçları ve sık sorulanlar"]},
    {"date": "18 Aralık 2026", "title": "Wiki'de Sunucu Seçimi ve Detaylı Anlatımlar", "desc": "Skyblock ve Cevher Baronu için ayrı wiki girişi; Skyblock sayfalarının hepsi adım adım anlatım, örnek hesap ve sık sorulan sorularla genişledi", "href": "ucus/",
     "ekle": ["Ana sayfada sunucu seçimi: Skyblock ya da Cevher Baronu", "Madencilik Şansı, Maden, Meteor, Kitler, Rütbeler, Meslekler, Kasalar ve daha fazlası detaylandı", "Tüm Skyblock rehber sayfalarına adımlar, tablolar, ipuçları ve sık sorulanlar eklendi"]},
    {"date": "18 Aralık 2026", "title": "Cevher Baronu Rehberi", "desc": "Yeni maden imparatorluğu oyunu: damarlar, galeriler, prestij, kasalar, kozmetikler ve etkinlikler", "href": "cevher-baronu/",
     "ekle": ["Cevher Baronu için 6 yeni wiki sayfası", "Galeriler, ambar, Oto Kırıcı ve ziyaretçi defteri anlatıldı", "108 yeni kozmetik: efektler, sesler, emote ve animasyonlar"]},
    {"date": "13 Aralık 2026", "title": "Etkinlik Saatleri Güncellendi", "desc": "Wiki'deki etkinlik günleri ve saatleri güncel programa göre düzeltildi; güncel program oyunda /takvim", "href": "etkinlik-takvimi/",
     "ekle": ["Meteor: Pazartesi ve Perşembe 21:00", "Ejderha: Salı ve Cuma 20:00", "Ada Etkinliği: Çarşamba ve Cumartesi 18:00", "Mezat: Cumartesi 21:00", "Piyango: Pazar 21:00", "Altın Tavşan: haftada bir, 19:00-23:00 arası, 50.000 Shard ve ek ödül", "Mezat ve Altın Tavşan ödül listeleri yenilendi"]},
    {"date": "13 Aralık 2026", "title": "Düello Sistemi", "desc": "1'e 1 PvP: 9 tip, kuralları sen seç, Shard ya da eşya bahsi koy; /duello", "href": "duello/",
     "ekle": ["/duello veya /1v1 ile meydan oku", "9 PvP tipi, 1/3/5 tur, 6 arena", "Shard, Kırmızı Shard, Ruh Küpü ve eşya bahsi (%5 kesinti)", "Kendi kit dizilişin, maç izleme", "Spawnda galibiyet ve seri sıralaması", "Sohbette ipucu duyuruları (/duyuru kapat ile kapanır)"]},
    {"date": "12 Aralık 2026", "title": "Spawn Müziği ve Ücretsiz VIP", "desc": "Spawn, orman ve madende müzik; /vipol ile 1 haftalık VIP", "href": "komutlar/",
     "ekle": ["Spawn, orman ve madende müzik (telefonda da)", "/muzik veya /ayarlar ile aç/kapat", "/vipol ile herkese bir kez 1 haftalık VIP"]},
    {"date": "12 Aralık 2026", "title": "Yeni Meslek Sistemi", "desc": "Meslekler ve beceriler tek sistemde birleşti: 5 meslek, 100 seviye, seviye ödülleri; /meslek ile aç", "href": "meslekler/",
     "ekle": ["Tek /meslek menüsü: Çiftçi, Madenci, Oduncu, Balıkçı, Avcı", "100 seviye; 10, 25, 50, 75, 100'de Shard ve anahtar ödülü", "Seviye atladıkça +20 can", "VIP 2, MVIP 3, PVIP 4 meslek yapabilir", "İşin piyasa değerinin %5-%15'i kadar para bonusu"],
     "cikar": ["Beceriler sayfası ve /skills menüsü kalktı", "Eski 12 meslek yerine 5 meslek", "Çoklu meslek cezası kalktı", "Liman Demir I'deki '4 meslek' ayrıcalığı kalktı"]},
    {"date": "5 Aralık 2026", "title": "Uçuş Sistemi", "desc": "/fly ile adalarda uçuş; süre mağazası, hız ve efektler", "href": "ucus/"},
    {"date": "5 Aralık 2026", "title": "Hile İncelemesi ve Ağaç Kesme", "desc": "Tekrar izleyip oy ver; ağacı dibinden baltayla devir", "href": "rapor/"},
    {"date": "5 Aralık 2026", "title": "Yeni Sürüm Desteği", "desc": "Sunucuya artık Java 1.21.4 - 26.3 arası sürümlerle girilebiliyor", "href": "giris-kayit/"},
    {"date": "5 Aralık 2026", "title": "Yeni Zindanlar ve Dev Patronlar", "desc": "Üç zindanın katları baştan yapıldı; Buz Ejderhası, Kadim Hidra ve Cehennem Ejderi geldi; üst katlara yürüyerek devam edilir", "href": "zindanlar/"},
    {"date": "5 Aralık 2026", "title": "Liman ve Ada Gemisi", "desc": "Adandaki gemiyle kendi limanına yelken aç; liman rütbeleri, 3x3 çalışan istasyonlar, yeni ada kuruluş gösterisi", "href": "liman/"},
    {"date": "5 Aralık 2026", "title": "Maden ve Farm Çapaları", "desc": "Farm portalından madene girip cevher kaz; çiftlik bölgesine özel gelişen çapalar", "href": "maden/"},
    {"date": "4 Aralık 2026", "title": "Etkinlik Takvimi", "desc": "Spawn panosu ve /takvim menüsü; Ada Etkinliği saati 20:00 yerine 18:00", "href": "etkinlik-takvimi/"},
    {"date": "30 Kasım 2026", "title": "Kayrak Taşı", "desc": "Spawn'da dev kayalara vur; canı bitince en çok hasar veren ilk 3 oyuncu ödül alır, kaya farklı bir renkle yeniden doğar", "href": "kayrak-tasi/"},
    {"date": "27 Kasım 2026", "title": "Sonsuz Zindan Kulesi", "desc": "Zindan artık sonu olmayan bir kule: Zindan Anahtarı ile giriş, her 10 seviyede Taş Golem, çekirdek ödülleri ve /dungeon top sıralaması", "href": "zindanlar/"},
    {"date": "21 Kasım 2026", "title": "Lonca Bayrağı", "desc": "Lonca pelerininin yerine, loncanın flamasından gelen ve oyuncuyu takip eden bayrak geldi; /bayrak ile aç/kapat", "href": "lonca/"},
    {"date": "20 Kasım 2026", "title": "Rapor Sistemi ve Hile Koruması", "desc": "/rapor ile menüden oyuncu raporla; hile ve makro koruması, kurallar sayfası", "href": "rapor/"},
    {"date": "20 Kasım 2026", "title": "Parti Menüsü", "desc": "/party artık kendi menüsüyle açılıyor: üyeler, davet, isim verme", "href": "parti/"},
    {"date": "19 Kasım 2026", "title": "Zindan Yaratıkları ve Mezat Spawner'ları", "desc": "Özel modelli zindan yaratıkları, kanat kanat oda listesi; mezatta Blaze, Enderman ve Demir Golem spawner'ı", "href": "zindanlar/"},
    {"date": "19 Kasım 2026", "title": "Lonca Sistemi", "desc": "Lonca komutları, 20 seviye ve puan kazanma", "href": "lonca/"},
    {"date": "18 Kasım 2026", "title": "Shard Oyunları", "desc": "Haftalık Piyango, Kapalı Kutu Mezatı, Altın Tavşan Avı ve Para Ağacı", "href": "piyango/"},
    {"date": "18 Kasım 2026", "title": "Giriş ve Kayıt", "desc": "Sohbetle kayıt, giriş ve şifre kuralları", "href": "giris-kayit/"},
    {"date": "18 Kasım 2026", "title": "AFK ve Farm Marketi", "desc": "Ay Jetonu, yeni AFK fiyatları ve coin bozdurma", "href": "afk/"},
    {"date": "17 Kasım 2026", "title": "Piyasa ve Satış Menüsü", "desc": "Dinamik fiyatlar, /sell ve /sat menüsü, SmartSpawner", "href": "piyasa/"},
    {"date": "17 Kasım 2026", "title": "Shard ve Kırmızı Shard", "desc": "Para birimleri sunucudaki adlarıyla düzeltildi", "href": "para-birimleri/"},
]
