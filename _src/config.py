# -*- coding: utf-8 -*-
"""KEMER KLİMA – merkezi yapılandırma.
Telefon, adres, çalışma saatleri, sosyal medya, mahalleler ve yorumlar buradan yönetilir.
Değişiklikten sonra:  python3 _src/build.py
"""

SITE = {
    "name": "Kemer Klima",
    "domain": "https://www.kemerklima.com",
    "phone_display": "+90 551 948 99 60",
    "phone_tel": "+905519489960",
    "wa_number": "905519489960",
    "email": "info@kemerklima.com",
    "street": "Merkez Mahallesi, 477. Sokak No:3",
    "postal": "07980",
    "district": "Kemer",
    "city": "Antalya",
    "country": "TR",
    "hours": "08:00–22:00",
    "experience_years": 10,
    # Google Haritalar iframe adresi (src)
    "map_src": "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d15237.551241326828!2d30.533264039551835!3d36.59506976466408!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x14c3b782f6492f7d%3A0xf909065e8e9fb511!2sKemer%20Klima!5e0!3m2!1str!2str!4v1797118650836!5m2!1str!2str",
    # Google Haritalar işletme profili (embed'deki kimlikten türetildi)
    "maps_cid": str(int("f909065e8e9fb511", 16)),
    # Boş bırakılırsa ilgili özellik kapalı kalır
    "google_analytics_id": "",          # örn. "G-XXXXXXXXXX"  (yalnızca çerez onayıyla yüklenir)
    "search_console_verification": "",  # Search Console HTML etiketi "content" değeri
}

SOCIAL = [
    ("instagram", "Instagram", "https://www.instagram.com/kemer_klima/"),
    ("facebook", "Facebook", "https://www.facebook.com/klimakemer/"),
    ("youtube", "YouTube", "https://www.youtube.com/@KemerKlima"),
    ("linkedin", "LinkedIn", "http://www.linkedin.com/in/kemerklima"),
    ("tiktok", "TikTok", "https://www.tiktok.com/@kemerklima"),
    ("x", "X", "https://x.com/KlimaKemer"),
]

# slug, görünen ad (tr, en, ru, de), tür: coast | center | other
HOODS = [
    ("arslanbucak", ("Arslanbucak", "Arslanbucak", "Арсланбуджак", "Arslanbucak"), "other"),
    ("beldibi", ("Beldibi", "Beldibi", "Бельдиби", "Beldibi"), "coast"),
    ("beycik", ("Beycik", "Beycik", "Бейджик", "Beycik"), "other"),
    ("camyuva", ("Çamyuva", "Çamyuva", "Чамъюва", "Çamyuva"), "coast"),
    ("goynuk", ("Göynük", "Göynük", "Гёйнюк", "Göynük"), "coast"),
    ("kiris", ("Kiriş", "Kiriş", "Кириш", "Kiriş"), "coast"),
    ("kuzdere", ("Kuzdere", "Kuzdere", "Куздере", "Kuzdere"), "other"),
    ("merkez", ("Merkez", "Merkez (Kemer centre)", "Меркез (центр Кемера)", "Merkez (Kemer-Zentrum)"), "center"),
    ("ovacik", ("Ovacık", "Ovacık", "Оваджик", "Ovacık"), "other"),
    ("tekirova", ("Tekirova", "Tekirova", "Текирова", "Tekirova"), "coast"),
    ("ulupinar", ("Ulupınar", "Ulupınar", "Улупынар", "Ulupınar"), "other"),
    ("yeni-mahalle", ("Yeni Mahalle", "Yeni Mahalle", "Йени Махалле", "Yeni Mahalle"), "other"),
]

# Gerçek Google yorumlarını buraya ekleyin. Liste boşken yorum bölümü sitede GÖRÜNMEZ.
# Örnek:  {"name": "Ad S.", "rating": 5, "text": "Yorum metni", "date": "2026-11-02"}
# Yorum metinlerini yalnızca yorum sahibinin yazdığı dilde, değiştirmeden ekleyin.
REVIEWS = []

# ---- Yasal yetki/sertifika gerektirebilecek hizmetler (ör. soğutucu gaz kontrolü/şarjı)
# Yalnızca işletme gerekli yetkiyi doğruladıktan sonra True yapın. False iken bu maddeler
# sitede listelenmez ve form seçeneklerinde yer almaz.
PROMOTE_AUTHORIZED_SERVICES = False

# Çalışma günleri (schema.org için). İşletme gün bilgisini doğrulayıp güncelleyin.
OPEN_DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
OPEN_FROM, OPEN_TO = "08:00", "22:00"

# Harita iframe merkezinden alınan yaklaşık koordinat (schema.org geo)
GEO = (36.59507, 30.53326)

# Ticari unvan (KVKK / gizlilik metinleri için). Boşsa "Kemer Klima" kullanılır.
LEGAL_ENTITY = ""
