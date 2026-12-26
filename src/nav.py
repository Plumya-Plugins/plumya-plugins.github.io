"""Menü sırası. Sayfa eklerken slug'ı buraya da yaz; bölümün hangi sunucuya ait olduğunu SERVER'a ekle."""

NAV = [
    ("Başlangıç", ["baslangic", "komutlar", "menu-ve-warplar", "afk"]),
    ("Cevher Baronu", ["cevher-baronu", "baron-gorevler", "baron-prestij", "baron-basarimlar", "baron-av-salonu", "baron-kasalar", "baron-kozmetikler", "baron-etkinlikler"]),
    ("BoxPvP", ["boxpvp", "boxpvp-madenler", "boxpvp-ekipman", "boxpvp-savas", "boxpvp-rutbeler", "boxpvp-lonca", "boxpvp-kasalar", "boxpvp-market", "boxpvp-gorevler"]),
    ("Prison", ["prison", "prison-madenler", "prison-kazma", "prison-surprizler", "prison-kasalar"]),
    ("Ada", ["ada", "ucus", "liman", "domuz", "ada-yukseltmeleri", "cevher-ureteci", "ada-reklamlari", "ciftci", "skyblock-pass"]),
    ("Gelişim", ["gunluk-gorevler", "meslekler", "madencilik-sansi", "maden", "orman"]),
    ("Ekonomi", ["para-birimleri", "ruh-kupu", "magazalar", "piyasa", "teslimat", "acik-artirma-takas"]),
    ("Zindan & Ekipman", ["zindanlar", "demirci", "ozel-esyalar", "buyuler", "kasalar", "kitler"]),
    ("Etkinlikler", ["etkinlik-takvimi", "meteor", "ejderha", "piyango", "mezat", "altin-tavsan", "para-agaci", "kayrak-tasi"]),
    ("Topluluk", ["rutbeler", "oy", "sohbet", "duello", "lonca", "parti", "minionlar-spawnerlar", "cift-bolgesi"]),
    ("Genel", ["giris-kayit", "kurallar", "sss", "rapor"]),
]

# Her bölüm hangi sunucunun wiki'sinde görünür: skyblock, baron ya da ortak (ikisinde de).
SERVER = {
    "Başlangıç": "skyblock", "Cevher Baronu": "baron", "BoxPvP": "boxpvp", "Prison": "prison", "Ada": "skyblock", "Gelişim": "skyblock", "Ekonomi": "skyblock",
    "Zindan & Ekipman": "skyblock", "Etkinlikler": "skyblock", "Topluluk": "skyblock", "Genel": "ortak",
}

SERVERS = [
    ("skyblock", "Skyblock", "skyblock/"),
    ("boxpvp", "BoxPvP", "box/"),
    ("prison", "Prison", "prison-sunucu/"),
    ("baron", "Cevher Baronu", "baron/"),
]


def server_of(section):
    return SERVER.get(section, "ortak")
