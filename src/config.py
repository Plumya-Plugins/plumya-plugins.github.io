"""Site genel ayarları. Bilgisi olmayan alanları None bırak — ilgili kutu sayfada görünmez."""

SITE_NAME = "Plumya Skyblock"
SITE_TAGLINE = "Skyblock · Zindanlar · Dövme · Etkinlikler"
BASE_URL = "https://wiki.plumya.net"      # CNAME ile aynı olmalı

SERVER_IP = None                          # örn: "play.plumya.net"  (sunucu şu an whitelist ile çalışıyor)
STORE_URL = "https://plumya.net"          # rütbe / Skyblock Pass / kredi satın alma
STORE_LABEL = "plumya.net"
DISCORD_URL = None                        # örn: "https://discord.plumya.net"

from changelog import CHANGELOG
LAST_UPDATE = CHANGELOG[0]["date"]          # sitenin altındaki ve ana sayfadaki "Son güncelleme"
SERVER_VERSION = "Minecraft 1.21.4 - 26.3"
