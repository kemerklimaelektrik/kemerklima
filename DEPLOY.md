# Kemer Klima – Yayına alma (GitHub Pages + kemerklima.com)

## 1. Depoyu GitHub'a yükleyin
1. github.com'da yeni bir depo açın (ör. `kemerklima`, Public).
2. Bu klasörün **tüm içeriğini** (`index.html`, `assets/`, `en/`, `ru/`, `de/`, `_src/`, `CNAME`, `.nojekyll` … dahil) depoya yükleyin (web arayüzünden "Add file > Upload files" ya da `git push`).
   `.nojekyll` ve `CNAME` dosyaları gizli/özel dosyalardır; mutlaka yüklenmelidir.

## 2. GitHub Pages'i açın
Depo > **Settings > Pages** > Source: **Deploy from a branch** > Branch: `main` / `/ (root)` > Save.
Custom domain alanına `www.kemerklima.com` yazın (CNAME dosyası zaten bunu içerir) ve **Enforce HTTPS** kutusunu, kullanılabilir olunca işaretleyin.

## 3. DNS ayarları (alan adı sağlayıcınızda)
Google Sites'a ait eski kayıtları (ghs.googlehosted.com vb.) silin, sonra:

| Tür | Ad | Değer |
|---|---|---|
| CNAME | `www` | `KULLANICIADINIZ.github.io` |
| A | `@` | 185.199.108.153 |
| A | `@` | 185.199.109.153 |
| A | `@` | 185.199.110.153 |
| A | `@` | 185.199.111.153 |
| AAAA (isteğe bağlı) | `@` | 2606:50c0:8000::153 / 8001::153 / 8002::153 / 8003::153 |

Apex (kemerklima.com) kayıtları sayesinde GitHub, kemerklima.com'u otomatik olarak www.kemerklima.com'a yönlendirir.
DNS yayılması birkaç dakika–24 saat sürebilir. Sonra Settings > Pages'te "DNS check successful" görünür ve SSL sertifikası otomatik verilir (ücretsiz).

## 4. İçerik güncelleme
Python 3 kuruluyken depo kökünde:
```
pip install pillow
python3 _src/build.py
```
Ardından değişen dosyaları GitHub'a gönderin.
- Telefon, adres, saatler, sosyal medya, mahalleler, yorumlar, Analytics kimliği: `_src/config.py`
- Metinler (4 dil): `_src/i18n.py`, `_src/content_pages.py`, `_src/content_services.py`
- Logo: `_src/static/assets/img/logo.png` (ve og-image.png, favicon-48.png, apple-touch-icon.png)

## 5. Yayın sonrası
- Google Search Console'da `https://www.kemerklima.com` mülkünü ekleyin; doğrulama kodunu `config.py` > `search_console_verification` alanına yazıp yeniden derleyin; `sitemap.xml` adresini gönderin.
- Google Analytics kullanacaksanız `google_analytics_id` alanına `G-XXXX` yazın (yalnızca çerez onayıyla yüklenir).
- Gerçek Google yorumlarını `config.py` > `REVIEWS` listesine ekleyin; liste boşken sitede yalnızca "Google'da yorumları gör" bağlantısı görünür.

## 6. Yayından önce işletmenin onaylaması gerekenler
- **Gaz kontrolü / gaz şarjı** gibi yetki gerektirebilecek hizmetler `PROMOTE_AUTHORIZED_SERVICES = False` olduğu için sitede gösterilmiyor. Gerekli belge/yetki doğrulanınca `True` yapıp yeniden derleyin. Elektrik tesisatı ve kombi işlerinin yasal yetki gereklilikleri de gözden geçirilmeli.
- Çalışma günleri (`OPEN_DAYS`, şu an 7 gün), mahalle tanıtım cümleleri (`content_pages.py > HOOD_LOCAL`) ve yasal metinler (KVKK, gizlilik, çerez) şablondur; ticari unvanınızı `LEGAL_ENTITY`'ye yazın ve bir hukukçuya okutun.
- Eksik görseller: gerçek fotoğraflar (hero/hizmet), şeffaf arka planlı logo. Şu an vektör çizimler ve verilen logo kullanılıyor.
