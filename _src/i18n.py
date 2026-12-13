# -*- coding: utf-8 -*-
"""Dört dilli içerik (tr, en, ru, de). Metinleri burada düzenleyin."""

LANGS = ["tr", "en", "ru", "de"]
PREFIX = {"tr": "", "en": "en/", "ru": "ru/", "de": "de/"}
HTML_LANG = {"tr": "tr", "en": "en", "ru": "ru", "de": "de"}
OG_LOCALE = {"tr": "tr_TR", "en": "en_US", "ru": "ru_RU", "de": "de_DE"}
LANG_NAMES = {"tr": "Türkçe", "en": "English", "ru": "Русский", "de": "Deutsch"}


def T(tr, en, ru, de):
    return {"tr": tr, "en": en, "ru": ru, "de": de}


# ---------------------------------------------------------------- arayüz metinleri
U = {
    "skip": T("İçeriğe geç", "Skip to content", "Перейти к содержимому", "Zum Inhalt springen"),
    "call": T("Hemen Ara", "Call Now", "Позвонить", "Jetzt anrufen"),
    "call_short": T("Telefon Et", "Call", "Позвонить", "Anrufen"),
    "wa_req": T("WhatsApp Servis Talebi", "WhatsApp Service Request", "Заявка через WhatsApp", "Serviceanfrage per WhatsApp"),
    "services": T("Hizmetlerimiz", "Our Services", "Наши услуги", "Unsere Leistungen"),
    "corporate_btn": T("Kurumsal Servis", "Corporate Service", "Для бизнеса", "Gewerbeservice"),
    "menu": T("Menü", "Menu", "Меню", "Menü"),
    "close": T("Kapat", "Close", "Закрыть", "Schließen"),
    "language": T("Dil", "Language", "Язык", "Sprache"),
    "home": T("Ana Sayfa", "Home", "Главная", "Startseite"),
    "more": T("Detaylar", "Details", "Подробнее", "Details"),
    "hours_label": T("Çalışma saatleri", "Working hours", "Часы работы", "Öffnungszeiten"),
    "address_label": T("Adres", "Address", "Адрес", "Adresse"),
    "phone_label": T("Telefon", "Phone", "Телефон", "Telefon"),
    "email_label": T("E-posta", "Email", "Эл. почта", "E-Mail"),
    "whatsapp_label": T("WhatsApp", "WhatsApp", "WhatsApp", "WhatsApp"),
    "social_label": T("Sosyal medya", "Social media", "Социальные сети", "Soziale Medien"),
    "map_title": T("Kemer Klima Google Harita konumu", "Kemer Klima location on Google Maps", "Расположение Kemer Klima на Google Картах", "Standort von Kemer Klima auf Google Maps"),
    "open_maps": T("Google Haritalar'da aç", "Open in Google Maps", "Открыть в Google Картах", "In Google Maps öffnen"),
    "breadcrumb": T("Sayfa yolu", "Breadcrumb", "Навигационная цепочка", "Brotkrumen-Navigation"),
    "related": T("İlgili hizmetler", "Related services", "Связанные услуги", "Verwandte Leistungen"),
    "what_we_do": T("Kapsamdaki işlemler", "What we cover", "Что входит в услугу", "Leistungsumfang"),
    "request_cta_title": T("Servis talebi oluşturun", "Request service", "Оставьте заявку", "Service anfragen"),
    "request_cta_text": T(
        "Arıza veya işlem bilgisini formla iletin; mesaj WhatsApp'ta hazır gelir.",
        "Send the fault or job details through the form; the message arrives ready in WhatsApp.",
        "Опишите неисправность или задачу в форме — сообщение откроется в WhatsApp уже готовым.",
        "Schildern Sie Störung oder Auftrag im Formular – die Nachricht öffnet sich fertig in WhatsApp."),
    "footer_services": T("Hizmetler", "Services", "Услуги", "Leistungen"),
    "footer_company": T("Kemer Klima", "Kemer Klima", "Kemer Klima", "Kemer Klima"),
    "footer_legal": T("Yasal", "Legal", "Правовая информация", "Rechtliches"),
    "rights": T("Tüm hakları saklıdır.", "All rights reserved.", "Все права защищены.", "Alle Rechte vorbehalten."),
    "map_aria": T("Harita", "Map", "Карта", "Karte"),
    # çerez
    "cc_text_ga": T(
        "Ziyaret istatistikleri için analitik çerezler kullanmak istiyoruz. Reddetmeniz sitenin çalışmasını etkilemez.",
        "We would like to use analytics cookies for visit statistics. Declining does not affect how the site works.",
        "Мы хотели бы использовать аналитические cookie для статистики посещений. Отказ не влияет на работу сайта.",
        "Wir möchten Analyse-Cookies für Besuchsstatistiken verwenden. Eine Ablehnung beeinträchtigt die Website nicht."),
    "cc_text_min": T(
        "Bu site yalnızca dil tercihinizi ve bu bildirim seçiminizi tarayıcınızda saklar.",
        "This site only stores your language preference and this notice choice in your browser.",
        "Сайт хранит в вашем браузере только выбранный язык и ваш выбор по этому уведомлению.",
        "Diese Website speichert in Ihrem Browser nur Ihre Spracheinstellung und Ihre Auswahl zu diesem Hinweis."),
    "cc_accept": T("Kabul et", "Accept", "Принять", "Akzeptieren"),
    "cc_reject": T("Reddet", "Decline", "Отклонить", "Ablehnen"),
    "cc_ok": T("Tamam", "OK", "Понятно", "Verstanden"),
    "cc_more": T("Çerez politikası", "Cookie policy", "Политика cookie", "Cookie-Richtlinie"),
}

# ---------------------------------------------------------------- form
FORM = {
    "title": T("Servis talep formu", "Service request form", "Форма заявки на обслуживание", "Serviceanfrage-Formular"),
    "intro": T(
        "Formu doldurun; WhatsApp'ta mesajınız hazır gelsin.",
        "Fill in the form and your message will be ready in WhatsApp.",
        "Заполните форму — сообщение будет подготовлено в WhatsApp.",
        "Füllen Sie das Formular aus – Ihre Nachricht liegt dann fertig in WhatsApp bereit."),
    "name": T("Adı ve soyadı", "Full name", "Имя и фамилия", "Vor- und Nachname"),
    "phone": T("Telefon numarası", "Phone number", "Номер телефона", "Telefonnummer"),
    "category": T("Hizmet kategorisi", "Service category", "Категория услуги", "Leistungskategorie"),
    "issue": T("Arıza veya işlem türü", "Fault or job type", "Тип неисправности или работы", "Art der Störung oder Arbeit"),
    "desc": T("Arıza açıklaması", "Fault description", "Описание неисправности", "Beschreibung der Störung"),
    "hood": T("Mahalle", "Neighbourhood", "Район (махалле)", "Stadtteil (Mahalle)"),
    "address": T("Açık adres", "Full address", "Точный адрес", "Genaue Adresse"),
    "date": T("Tercih edilen servis tarihi", "Preferred service date", "Желаемая дата визита", "Gewünschter Servicetermin"),
    "note": T("Ek açıklama (isteğe bağlı)", "Additional notes (optional)", "Дополнительно (необязательно)", "Zusätzliche Hinweise (optional)"),
    "choose": T("Seçiniz", "Select", "Выберите", "Bitte wählen"),
    "consent": T(
        "Bilgilerimin servis talebimi iletmek amacıyla WhatsApp mesajı olarak hazırlanmasını kabul ediyorum.",
        "I agree that my details are prepared as a WhatsApp message to send my service request.",
        "Я согласен(на), чтобы мои данные были подготовлены в виде сообщения WhatsApp для передачи заявки.",
        "Ich bin damit einverstanden, dass meine Angaben zur Übermittlung meiner Anfrage als WhatsApp-Nachricht vorbereitet werden."),
    "consent_link": T("KVKK Aydınlatma Metni", "KVKK notice", "Уведомление KVKK", "KVKK-Hinweis"),
    "submit": T("WhatsApp'ta mesajı hazırla", "Prepare message in WhatsApp", "Подготовить сообщение в WhatsApp", "Nachricht in WhatsApp vorbereiten"),
    "hint": T(
        "Butona bastığınızda WhatsApp açılır ve mesaj hazır gelir. Mesaj otomatik gönderilmez; göndermek için WhatsApp'ta Gönder'e basmanız gerekir. Fotoğraf veya video göndermek isterseniz WhatsApp sohbetinde ataç simgesiyle dosya ekleyebilirsiniz.",
        "WhatsApp opens with the message ready. It is not sent automatically; you need to press Send in WhatsApp. To share photos or videos, attach files in the WhatsApp chat with the paperclip icon.",
        "WhatsApp откроется с готовым сообщением. Оно не отправляется автоматически — нажмите «Отправить» в WhatsApp. Фото и видео можно прикрепить в чате WhatsApp значком скрепки.",
        "WhatsApp öffnet sich mit der fertigen Nachricht. Sie wird nicht automatisch gesendet – tippen Sie in WhatsApp auf Senden. Fotos oder Videos können Sie im WhatsApp-Chat über die Büroklammer anhängen."),
    "err_required": T("Bu alan zorunludur.", "This field is required.", "Обязательное поле.", "Dieses Feld ist erforderlich."),
    "err_phone": T("Geçerli bir telefon numarası girin (en az 10 rakam).", "Enter a valid phone number (at least 10 digits).", "Введите корректный номер телефона (не менее 10 цифр).", "Geben Sie eine gültige Telefonnummer ein (mindestens 10 Ziffern)."),
    "err_short": T("Lütfen en az 5 karakterle açıklayın.", "Please describe it in at least 5 characters.", "Опишите не менее чем в 5 символах.", "Bitte beschreiben Sie es mit mindestens 5 Zeichen."),
    "err_consent": T("Devam etmek için onay kutusunu işaretleyin.", "Tick the checkbox to continue.", "Отметьте флажок, чтобы продолжить.", "Setzen Sie das Häkchen, um fortzufahren."),
    "err_summary": T("Lütfen işaretli alanları düzeltin.", "Please correct the highlighted fields.", "Исправьте отмеченные поля.", "Bitte korrigieren Sie die markierten Felder."),
    "opened": T("WhatsApp açılıyor. Mesajı göndermek için WhatsApp'ta Gönder'e basın.",
                "Opening WhatsApp. Press Send in WhatsApp to deliver the message.",
                "Открываем WhatsApp. Нажмите «Отправить» в WhatsApp, чтобы отправить сообщение.",
                "WhatsApp wird geöffnet. Tippen Sie dort auf Senden, um die Nachricht abzuschicken."),
    "popup_blocked": T("WhatsApp açılmadı mı? Bu bağlantıya dokunun:", "WhatsApp did not open? Tap this link:", "WhatsApp не открылся? Нажмите на ссылку:", "WhatsApp hat sich nicht geöffnet? Tippen Sie auf diesen Link:"),
}

# WhatsApp mesaj şablonu (kullanıcının seçtiği dilde)
MSG = {
    "intro": T("Merhaba, Kemer Klima web sitesinden servis talebi oluşturuyorum.",
               "Hello, I am sending a service request from the Kemer Klima website.",
               "Здравствуйте! Отправляю заявку на обслуживание с сайта Kemer Klima.",
               "Guten Tag, ich sende eine Serviceanfrage über die Website von Kemer Klima."),
    "corp": T("Talep türü: Kurumsal servis", "Request type: Corporate service", "Тип заявки: сервис для бизнеса", "Art der Anfrage: Gewerbeservice"),
    "name": T("Ad soyad", "Name", "Имя", "Name"),
    "phone": T("Telefon", "Phone", "Телефон", "Telefon"),
    "category": T("Hizmet", "Service", "Услуга", "Leistung"),
    "issue": T("İşlem türü", "Job type", "Тип работы", "Art der Arbeit"),
    "desc": T("Açıklama", "Description", "Описание", "Beschreibung"),
    "hood": T("Mahalle", "Neighbourhood", "Район", "Stadtteil"),
    "address": T("Adres", "Address", "Адрес", "Adresse"),
    "date": T("Tercih edilen tarih", "Preferred date", "Желаемая дата", "Wunschtermin"),
    "note": T("Ek not", "Note", "Примечание", "Hinweis"),
    "outro": T("Teşekkürler.", "Thank you.", "Спасибо.", "Vielen Dank."),
}

ISSUES = [
    T("Arıza", "Fault / breakdown", "Неисправность", "Störung"),
    T("Bakım", "Maintenance", "Обслуживание", "Wartung"),
    T("Montaj / kurulum", "Installation", "Монтаж / установка", "Montage / Installation"),
    T("Demontaj / söküm", "Removal", "Демонтаж", "Demontage"),
    T("Kontrol / keşif", "Inspection / assessment", "Осмотр / оценка", "Prüfung / Begutachtung"),
    T("Diğer", "Other", "Другое", "Sonstiges"),
]

FORM_CATEGORIES = [
    T("Klima tamiri", "Air conditioner repair", "Ремонт кондиционера", "Klimaanlagen-Reparatur"),
    T("Klima bakımı", "Air conditioner maintenance", "Обслуживание кондиционера", "Klimaanlagen-Wartung"),
    T("Klima montajı", "Air conditioner installation", "Монтаж кондиционера", "Klimaanlagen-Montage"),
    T("Klima gaz dolumu", "Air conditioner refrigerant refill", "Заправка кондиционера хладагентом", "Klimaanlage Kältemittel nachfüllen"),
    T("Elektrik tamiri", "Electrical repair", "Ремонт электрики", "Elektro-Reparatur"),
    T("Elektrik tesisatı", "Electrical installation", "Электромонтаж", "Elektroinstallation"),
    T("Kombi tamiri", "Boiler repair", "Ремонт котла", "Heizkessel-Reparatur"),
    T("Kombi bakımı", "Boiler maintenance", "Обслуживание котла", "Heizkessel-Wartung"),
    T("Petek temizliği", "Radiator cleaning", "Промывка радиаторов", "Heizkörperreinigung"),
    T("Endüstriyel klima servisi", "Industrial air conditioning service", "Сервис промышленных кондиционеров", "Industrieller Klimaservice"),
    T("Endüstriyel mutfak servisi", "Industrial kitchen service", "Сервис промышленного кухонного оборудования", "Großküchen-Service"),
    T("Havalandırma servisi", "Ventilation service", "Сервис вентиляции", "Lüftungsservice"),
    T("Diğer teknik servis", "Other technical service", "Другой технический сервис", "Sonstiger technischer Service"),
]

# ---------------------------------------------------------------- ana sayfa
HOME = {
    "h1_tag": T("Antalya Kemer Klima, Elektrik, Kombi ve Teknik Servis Hizmetleri",
                "Air Conditioning, Electrical, Boiler and Technical Services in Kemer, Antalya",
                "Кондиционеры, электрика, котлы и технический сервис в Кемере, Анталья",
                "Klima-, Elektro-, Heizkessel- und Technikservice in Kemer, Antalya"),
    "sub": T("Kemer ve çevresinde klima tamiri, klima bakımı, elektrik arızaları, kombi servisi ve endüstriyel teknik servis çözümleri.",
             "Air conditioner repair and maintenance, electrical faults, boiler service and industrial technical solutions in Kemer and the surrounding area.",
             "Ремонт и обслуживание кондиционеров, устранение неисправностей электрики, сервис котлов и промышленные технические решения в Кемере и окрестностях.",
             "Klimaanlagen-Reparatur und -Wartung, Elektrostörungen, Heizkessel-Service und industrielle Technik-Lösungen in Kemer und Umgebung."),
    "facts": [
        T("10 yılı aşkın deneyim", "Over 10 years of experience", "Более 10 лет опыта", "Über 10 Jahre Erfahrung"),
        T("Tüm marka ve model klimalar", "All air conditioner brands and models", "Кондиционеры всех марок и моделей", "Klimaanlagen aller Marken und Modelle"),
        T("Ev ve iş yerlerine servis", "Service for homes and businesses", "Обслуживание квартир, домов и офисов", "Service für Wohnungen und Betriebe"),
        T("Otel ve endüstriyel işletmelere servis", "Service for hotels and industrial facilities", "Обслуживание отелей и промышленных объектов", "Service für Hotels und Industriebetriebe"),
        T("08:00–22:00 hizmet saatleri", "Service hours 08:00–22:00", "Часы работы 08:00–22:00", "Servicezeiten 08:00–22:00"),
    ],
    "about_h": T("Hakkımızda", "About us", "О нас", "Über uns"),
    "about_p": [
        T("Kemer Klima, Antalya Kemer'de 10 yılı aşkın süredir evlere, iş yerlerine, otellere, restoranlara ve endüstriyel işletmelere klima, elektrik, kombi ve teknik servis hizmeti sunar. Tüm marka ve model klimalar için tamir, bakım ve montaj taleplerinizi 08:00–22:00 saatleri arasında alırız.",
          "Kemer Klima has provided air conditioning, electrical, boiler and technical services in Kemer, Antalya for over 10 years, serving homes, workplaces, hotels, restaurants and industrial businesses. We take repair, maintenance and installation requests for all air conditioner brands and models between 08:00 and 22:00.",
          "Kemer Klima уже более 10 лет оказывает услуги по кондиционированию, электрике, котлам и техническому обслуживанию в Кемере (Анталья): для квартир, офисов, отелей, ресторанов и промышленных предприятий. Заявки на ремонт, обслуживание и монтаж кондиционеров всех марок и моделей принимаются с 08:00 до 22:00.",
          "Kemer Klima bietet seit über 10 Jahren Klima-, Elektro-, Heizkessel- und Technikservice in Kemer, Antalya – für Wohnungen, Betriebe, Hotels, Restaurants und Industrieunternehmen. Anfragen für Reparatur, Wartung und Montage von Klimaanlagen aller Marken und Modelle nehmen wir zwischen 08:00 und 22:00 Uhr entgegen."),
        T("Talebinizi telefonla, WhatsApp ile veya sitemizdeki servis formuyla iletebilirsiniz.",
          "You can send your request by phone, WhatsApp or the service form on this website.",
          "Оставить заявку можно по телефону, в WhatsApp или через форму на сайте.",
          "Ihre Anfrage können Sie per Telefon, WhatsApp oder über das Serviceformular auf dieser Website senden."),
    ],
    "cats_h": T("Hizmet kategorileri", "Service categories", "Категории услуг", "Leistungsbereiche"),
    "featured_h": T("Öne çıkan hizmetler", "Featured services", "Популярные услуги", "Häufig gefragte Leistungen"),
    "why_h": T("Neden Kemer Klima?", "Why Kemer Klima?", "Почему Kemer Klima?", "Warum Kemer Klima?"),
    "why": [
        (T("Kemer'de on yılı aşkın saha deneyimi", "Over ten years in the field in Kemer", "Более десяти лет практики в Кемере", "Über zehn Jahre Praxis in Kemer"),
         T("Klima, elektrik ve kombi arızalarında yılların deneyimiyle çalışırız.", "We work with years of experience on air conditioner, electrical and boiler faults.", "Работаем с многолетним опытом по кондиционерам, электрике и котлам.", "Wir arbeiten mit langjähriger Erfahrung bei Klima-, Elektro- und Heizkesselstörungen.")),
        (T("Tüm marka ve model klimalar", "All brands and models", "Все марки и модели", "Alle Marken und Modelle"),
         T("Hangi marka veya modelde olursa olsun klimanız için servis talebi alırız.", "We accept service requests for your air conditioner whatever the brand or model.", "Принимаем заявки на сервис кондиционеров любой марки и модели.", "Wir nehmen Serviceanfragen für Ihre Klimaanlage unabhängig von Marke und Modell an.")),
        (T("Evden otele her ölçekte servis", "Service at every scale, from homes to hotels", "Сервис любого масштаба — от квартиры до отеля", "Service in jeder Größe – vom Zuhause bis zum Hotel"),
         T("Bireysel müşterilere ve otel, restoran, ticari ve endüstriyel işletmelere hizmet veririz.", "We serve private customers as well as hotels, restaurants, commercial and industrial businesses.", "Обслуживаем частных клиентов, а также отели, рестораны, коммерческие и промышленные предприятия.", "Wir betreuen Privatkunden sowie Hotels, Restaurants, Gewerbe- und Industriebetriebe.")),
        (T("WhatsApp ile kolay talep", "Easy requests via WhatsApp", "Простая заявка через WhatsApp", "Einfache Anfrage per WhatsApp"),
         T("Arıza bilgisini baştan iletin, fotoğraf ve videoyu WhatsApp sohbetinden ekleyin.", "Send the fault details up front and add photos or videos in the WhatsApp chat.", "Сразу опишите неисправность, а фото и видео добавьте в чате WhatsApp.", "Übermitteln Sie die Störungsdaten vorab und ergänzen Sie Fotos oder Videos im WhatsApp-Chat.")),
    ],
    "corp_h": T("Oteller, Restoranlar ve İşletmeler İçin Teknik Servis", "Technical Service for Hotels, Restaurants and Businesses", "Технический сервис для отелей, ресторанов и бизнеса", "Technischer Service für Hotels, Restaurants und Betriebe"),
    "corp_p": T("Otel klima sistemleri, endüstriyel soğutma, endüstriyel mutfak ekipmanları, havalandırma ve periyodik bakım için ayrı bir kurumsal servis talebi oluşturabilirsiniz.",
                "Submit a separate corporate request for hotel air conditioning, industrial cooling, industrial kitchen equipment, ventilation and periodic maintenance.",
                "Оставьте отдельную корпоративную заявку: кондиционирование отелей, промышленное охлаждение, кухонное оборудование, вентиляция и периодическое обслуживание.",
                "Stellen Sie eine separate Gewerbeanfrage für Hotelklimatisierung, Industriekühlung, Großküchengeräte, Lüftung und regelmäßige Wartung."),
    "corp_wa": T("Kurumsal WhatsApp Talebi", "Corporate WhatsApp Request", "Корпоративная заявка в WhatsApp", "Gewerbeanfrage per WhatsApp"),
    "regions_h": T("Hizmet bölgeleri", "Service areas", "Зоны обслуживания", "Servicegebiete"),
    "regions_p": T("Kemer merkez ve çevresindeki 12 mahallede servis talebi alıyoruz.",
                   "We take service requests in Kemer centre and 12 surrounding neighbourhoods.",
                   "Принимаем заявки в центре Кемера и в 12 окрестных районах (махалле).",
                   "Wir nehmen Serviceanfragen im Zentrum von Kemer und in 12 umliegenden Stadtteilen entgegen."),
    "reviews_h": T("Müşteri yorumları", "Customer reviews", "Отзывы клиентов", "Kundenbewertungen"),
    "reviews_src": T("Google yorumları", "Google reviews", "Отзывы Google", "Google-Bewertungen"),
    "faq_h": T("Sık sorulan sorular", "Frequently asked questions", "Частые вопросы", "Häufig gestellte Fragen"),
    "contact_h": T("İletişim", "Contact", "Контакты", "Kontakt"),
}

FAQ = [
    (T("Hangi bölgelere servis veriyorsunuz?", "Which areas do you serve?", "В каких районах вы работаете?", "Welche Gebiete bedienen Sie?"),
     T("Kemer merkez ve çevresindeki 12 mahalleye servis talebi alıyoruz: Arslanbucak, Beldibi, Beycik, Çamyuva, Göynük, Kiriş, Kuzdere, Merkez, Ovacık, Tekirova, Ulupınar ve Yeni Mahalle.",
       "We take service requests for Kemer centre and 12 surrounding neighbourhoods: Arslanbucak, Beldibi, Beycik, Çamyuva, Göynük, Kiriş, Kuzdere, Merkez, Ovacık, Tekirova, Ulupınar and Yeni Mahalle.",
       "Мы принимаем заявки в центре Кемера и в 12 окрестных районах: Арсланбуджак, Бельдиби, Бейджик, Чамъюва, Гёйнюк, Кириш, Куздере, Центр Кемера, Оваджик, Текирова, Улупынар и Йени Махалле.",
       "Wir nehmen Serviceanfragen für das Zentrum von Kemer und 12 umliegende Stadtteile an: Arslanbucak, Beldibi, Beycik, Çamyuva, Göynük, Kiriş, Kuzdere, Merkez, Ovacık, Tekirova, Ulupınar und Yeni Mahalle.")),
    (T("Hangi klima markalarına bakıyorsunuz?", "Which air conditioner brands do you service?", "Кондиционеры каких марок вы обслуживаете?", "Welche Klimamarken servicen Sie?"),
     T("Tüm marka ve model klimalar için servis talebi alıyoruz.", "We take service requests for all air conditioner brands and models.", "Мы принимаем заявки на сервис кондиционеров всех марок и моделей.", "Wir nehmen Serviceanfragen für Klimaanlagen aller Marken und Modelle an.")),
    (T("Çalışma saatleriniz nedir?", "What are your working hours?", "Каков ваш график работы?", "Wie sind Ihre Öffnungszeiten?"),
     T("Hizmet saatlerimiz 08:00–22:00 arasındadır.", "Our service hours are 08:00–22:00.", "Наши часы работы — с 08:00 до 22:00.", "Unsere Servicezeiten sind 08:00–22:00 Uhr.")),
    (T("Servis talebini nasıl iletebilirim?", "How can I request service?", "Как оставить заявку?", "Wie kann ich Service anfragen?"),
     T("Bizi arayabilir, WhatsApp'tan yazabilir veya sitedeki servis talep formunu doldurabilirsiniz. Form, bilgilerinizi WhatsApp'ta hazır bir mesaja dönüştürür; mesajı siz gönderirsiniz.",
       "You can call us, write on WhatsApp or fill in the service request form on this site. The form turns your details into a ready WhatsApp message, which you send yourself.",
       "Позвоните, напишите в WhatsApp или заполните форму заявки на сайте. Форма превращает ваши данные в готовое сообщение WhatsApp — отправляете его вы сами.",
       "Sie können uns anrufen, per WhatsApp schreiben oder das Serviceformular auf dieser Seite ausfüllen. Das Formular erstellt aus Ihren Angaben eine fertige WhatsApp-Nachricht, die Sie selbst absenden.")),
    (T("Fotoğraf veya video gönderebilir miyim?", "Can I send photos or videos?", "Можно ли отправить фото или видео?", "Kann ich Fotos oder Videos senden?"),
     T("Evet. WhatsApp sohbeti açıldıktan sonra ataç simgesiyle arızanın fotoğraf veya videosunu ekleyebilirsiniz.",
       "Yes. Once the WhatsApp chat opens, use the paperclip icon to attach photos or videos of the fault.",
       "Да. Когда откроется чат WhatsApp, прикрепите фото или видео неисправности значком скрепки.",
       "Ja. Sobald der WhatsApp-Chat geöffnet ist, können Sie über die Büroklammer Fotos oder Videos der Störung anhängen.")),
    (T("Otel ve işletmelere servis veriyor musunuz?", "Do you serve hotels and businesses?", "Обслуживаете ли вы отели и бизнес?", "Betreuen Sie Hotels und Betriebe?"),
     T("Evet. Oteller, restoranlar, ticari ve endüstriyel işletmeler için ayrı bir kurumsal servis talebi sayfamız var.",
       "Yes. We have a dedicated corporate service page for hotels, restaurants, commercial and industrial businesses.",
       "Да. Для отелей, ресторанов, коммерческих и промышленных предприятий есть отдельная страница корпоративного сервиса.",
       "Ja. Für Hotels, Restaurants sowie Gewerbe- und Industriebetriebe gibt es eine eigene Seite für Gewerbeservice.")),
    (T("Fiyat bilgisini nasıl alabilirim?", "How can I get price information?", "Как узнать стоимость?", "Wie erhalte ich Preisinformationen?"),
     T("Fiyat; arızanın türüne, cihaza ve yapılacak işleme göre değişir. Talebinizde detay paylaşırsanız size dönüş yapılır.",
       "Pricing depends on the type of fault, the device and the work needed. Share the details in your request and we will get back to you.",
       "Стоимость зависит от типа неисправности, устройства и объёма работ. Опишите детали в заявке — мы свяжемся с вами.",
       "Der Preis hängt von Art der Störung, Gerät und Arbeitsumfang ab. Teilen Sie uns die Details in Ihrer Anfrage mit, wir melden uns bei Ihnen.")),
]
