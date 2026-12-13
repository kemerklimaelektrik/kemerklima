# -*- coding: utf-8 -*-
"""Kemer Klima statik site üreticisi.

Kullanım (depo kökünden):   python3 _src/build.py
Çıktı: depo kökündeki index.html, en/, ru/, de/, assets/, sitemap*.xml, robots.txt, CNAME ...
İçerik: config.py, i18n.py, content_services.py, content_pages.py
"""
import hashlib, html, json, math, os, shutil, sys
from datetime import date
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.dirname(HERE)

import config as C
from i18n import LANGS, PREFIX, HTML_LANG, OG_LOCALE, LANG_NAMES, U, FORM, MSG, ISSUES, FORM_CATEGORIES, HOME, FAQ
from content_services import CATS, DETAILS, CORPORATE
from content_pages import (SLUGS, AREA_SLUG, NAME, DESC, NAV, UX, HOOD_LOCAL, TYPE_P, AREA_SERVICE_ORDER, LEGAL, GA_TEXT)

SITE = C.SITE
DOMAIN = SITE["domain"].rstrip("/")
TODAY = date.today().isoformat()
E = lambda s: html.escape(str(s), quote=True)
PRESERVE = {"_src", ".git", ".github", "README.md", "DEPLOY.md", ".gitignore"}

# ------------------------------------------------------------------ yardımcılar
HOODS = [(h[0], h[1], h[2]) for h in C.HOODS]
HOOD_BY = {h[0]: h for h in HOODS}
PAGE_N_MERKEZ = {"tr": "Kemer Merkez", "en": "Merkez", "ru": "Меркез", "de": "Merkez"}
FORM_CAT_KEYS = ["ac_repair", "ac_maint", "ac_install", "ac_gas", "el_repair", "el_install", "boiler_repair",
                 "boiler_maint", "radiator", "ind_ac", "ind_kitchen", "ventilation", "other"]
AUTH_FORM_KEYS = {"ac_gas"}
CAT_PRESET = {"ac": "ac_repair", "ac_repair": "ac_repair", "ac_maint": "ac_maint", "ac_install": "ac_install",
              "electrical": "el_repair", "electrical_repair": "el_repair", "boiler": "boiler_repair",
              "boiler_repair": "boiler_repair", "boiler_maint": "boiler_maint", "industrial": "ind_ac"}
ICONS = {"snow": "snow", "bolt": "lightning-charge-fill", "fire": "fire", "gear": "gear-fill", "wind": "wind",
         "tools": "tools", "thermo": "thermometer-half"}
BUBBLE = {"ac": "", "electrical": "o", "boiler": "o", "industrial": "n"}
STAT = {
    "years": ("yıl deneyim", "years of experience", "лет опыта", "Jahre Erfahrung"),
    "hoods": ("mahallede servis", "neighbourhoods served", "района обслуживания", "Stadtteile im Service"),
    "hours": ("hizmet saatleri", "service hours", "часы работы", "Servicezeiten"),
}
LD_NAME_HOME = {
    "tr": "Kemer Klima Servisi, Elektrik, Kombi ve Endüstriyel Teknik Servis | Kemer Klima",
    "en": "Kemer Klima – AC, Electrical, Boiler & Technical Service in Kemer, Antalya",
    "ru": "Kemer Klima – кондиционеры, электрика, котлы и техсервис в Кемере, Анталья",
    "de": "Kemer Klima – Klima, Elektro, Heizkessel & Technikservice in Kemer, Antalya",
}
H1_BRAND = {"tr": "KEMER KLİMA", "en": "KEMER KLIMA", "ru": "KEMER KLIMA", "de": "KEMER KLIMA"}
MAP_OPEN_Q = "Kemer Klima, " + SITE["street"] + ", " + SITE["postal"] + " Kemer Antalya"
MAPS_LINK = "https://www.google.com/maps/search/?api=1&query=" + quote(MAP_OPEN_Q)
MAPS_REVIEWS = "https://www.google.com/maps?cid=" + SITE["maps_cid"]
PHONE_TEL = "tel:" + SITE["phone_tel"]


def hood_name(lang, slug):
    return HOOD_BY[slug][1][LANGS.index(lang)]


def page_n(lang, slug):
    return PAGE_N_MERKEZ[lang] if slug == "merkez" else hood_name(lang, slug)


def slug_of(lang, key, hood=None):
    if key == "area":
        a = AREA_SLUG[lang]
        return a[0] if hood == "merkez" else a[1].format(s=hood)
    return SLUGS[key][lang]


def path_of(lang, key, hood=None):
    s = slug_of(lang, key, hood)
    return "/" + PREFIX[lang] + (s + "/" if s else "")


def url_of(lang, key, hood=None):
    return DOMAIN + path_of(lang, key, hood)


def all_pages():
    keys = ["home", "about", "ac", "ac_repair", "ac_maint", "ac_install", "electrical", "electrical_repair", "boiler",
            "boiler_repair", "boiler_maint", "industrial", "corporate", "areas", "contact", "faq", "privacy", "kvkk", "cookies"]
    return [(k, None) for k in keys] + [("area", h[0]) for h in HOODS]


def cat_items(cat):
    return [i["t"] for i in cat["items"] if C.PROMOTE_AUTHORIZED_SERVICES or not i["auth"]]


def wa_link(lang, extra=""):
    return "https://wa.me/" + SITE["wa_number"] + "?text=" + quote(MSG["intro"][lang] + extra)


# ------------------------------------------------------------------ ikonlar
ICON_DIR = os.path.join(HERE, "icons")
ICON_DATA = {}
for fn in os.listdir(ICON_DIR):
    if fn.endswith(".svg"):
        raw = open(os.path.join(ICON_DIR, fn), encoding="utf-8").read()
        ICON_DATA[fn[:-4]] = raw[raw.index(">") + 1: raw.rindex("</svg>")].strip()


def ic(name, extra=""):
    return f'<svg class="ic {extra}" aria-hidden="true" focusable="false"><use href="#i-{name}"/></svg>'


def sprite(body):
    used = sorted(set(x for x in ICON_DATA if f"#i-{x}" in body) | {"x-lg", "list"})
    syms = "".join(f'<symbol id="i-{n}" viewBox="0 0 16 16">{ICON_DATA[n]}</symbol>' for n in used)
    return f'<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>{syms}</defs></svg>'


def star_pts(cx, cy, R, r):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rad = R if i % 2 == 0 else r
        pts.append(f"{cx + rad * math.cos(a):.2f},{cy + rad * math.sin(a):.2f}")
    return " ".join(pts)


FLAGS = {
    "tr": f'<svg class="flag" viewBox="0 0 20 14" aria-hidden="true"><rect width="20" height="14" fill="#e30a17"/><circle cx="7.4" cy="7" r="3.6" fill="#fff"/><circle cx="8.4" cy="7" r="2.9" fill="#e30a17"/><polygon points="{star_pts(11.6, 7, 1.7, .7)}" fill="#fff"/></svg>',
    "en": '<svg class="flag" viewBox="0 0 20 14" aria-hidden="true"><rect width="20" height="14" fill="#012169"/><path d="M0 0L20 14M20 0L0 14" stroke="#fff" stroke-width="2.8"/><path d="M0 0L20 14M20 0L0 14" stroke="#c8102e" stroke-width="1"/><path d="M10 0V14M0 7H20" stroke="#fff" stroke-width="4.6"/><path d="M10 0V14M0 7H20" stroke="#c8102e" stroke-width="2.6"/></svg>',
    "ru": '<svg class="flag" viewBox="0 0 20 14" aria-hidden="true"><rect width="20" height="14" fill="#fff"/><rect y="4.67" width="20" height="4.67" fill="#0039a6"/><rect y="9.33" width="20" height="4.67" fill="#d52b1e"/></svg>',
    "de": '<svg class="flag" viewBox="0 0 20 14" aria-hidden="true"><rect width="20" height="4.67" fill="#000"/><rect y="4.67" width="20" height="4.67" fill="#dd0000"/><rect y="9.33" width="20" height="4.67" fill="#ffce00"/></svg>',
}

# ------------------------------------------------------------------ parçalar
def btn_call(lang, cls="btn btn-primary", short=False):
    t = U["call_short" if short else "call"][lang]
    return f'<a class="{cls}" href="{PHONE_TEL}" data-ev="call">{ic("telephone-fill")}<span>{E(t)}</span></a>'


def btn_wa(lang, text=None, cat="", hood="", corp=False, cls="btn btn-wa"):
    t = text or U["wa_req"][lang]
    extra = f"\n{MSG['corp'][lang]}" if corp else ""
    return (f'<a class="{cls}" href="{wa_link(lang, extra)}" target="_blank" rel="noopener" data-wa-open '
            f'data-cat="{E(cat)}" data-hood="{E(hood)}" data-corp="{1 if corp else 0}">{ic("whatsapp")}<span>{E(t)}</span></a>')


def social_html(cls=""):
    items = []
    names = {"instagram": "instagram", "facebook": "facebook", "youtube": "youtube", "linkedin": "linkedin", "tiktok": "tiktok", "x": "twitter-x"}
    for key, label, url in C.SOCIAL:
        items.append(f'<li><a href="{E(url)}" target="_blank" rel="noopener noreferrer me" aria-label="{E(label)}" title="{E(label)}">{ic(names[key])}</a></li>')
    return f'<ul class="social {cls}">' + "".join(items) + "</ul>"


def crumbs_html(lang, trail):
    li = []
    for i, (label, href) in enumerate(trail):
        if i == len(trail) - 1:
            li.append(f'<li aria-current="page">{E(label)}</li>')
        else:
            li.append(f'<li><a href="{href}">{E(label)}</a></li>')
    return f'<nav class="crumbs" aria-label="{E(U["breadcrumb"][lang])}"><ol>' + "".join(li) + "</ol></nav>"


def page_hero(lang, trail, h1, lead="", wide=False):
    return (f'<section class="page-hero{" wide" if wide else ""}"><div class="wrap">{crumbs_html(lang, trail)}'
            f'<h1>{E(h1)}</h1>{f"<p>{E(lead)}</p>" if lead else ""}</div></section>')


def cta_band(lang, hood="", cat="", corp=False):
    h = UX["cta_h"][lang]
    return (f'<section class="section" style="padding-top:0"><div class="wrap"><div class="cta-band rv"><div style="position:relative;z-index:1"><h2>{E(h)}</h2><p>{E(UX["cta_p"][lang])}</p></div>'
            f'<div class="btns">{btn_call(lang)}{btn_wa(lang, cat=cat, hood=hood, corp=corp)}</div></div></div></section>')


def steps_html(lang):
    li = "".join(f"<li class=\"rv\"><h3>{E(t[lang])}</h3><p>{E(p[lang])}</p></li>" for t, p in UX["steps"])
    return f'<section class="section alt"><div class="wrap"><div class="sec-head"><h2>{E(UX["steps_h"][lang])}</h2></div><ol class="steps">{li}</ol></div></section>'


def faq_html(lang, items):
    out = "".join(f'<details class="rv"><summary>{E(q[lang])}</summary><div class="ans"><p>{E(a[lang])}</p></div></details>' for q, a in items)
    return f'<div class="faq">{out}</div>'


def area_chips(lang, current=None):
    li = "".join(f'<li><a href="{path_of(lang, "area", h[0])}">{ic("geo-alt-fill")}{E(page_n(lang, h[0]) if h[0] == "merkez" else hood_name(lang, h[0]))}</a></li>' for h in HOODS if h[0] != current)
    return f'<ul class="chips">{li}</ul>'


def check_list(items, lang, cols=False):
    li = "".join(f'<li>{ic("check-circle-fill")}<span>{E(t[lang])}</span></li>' for t in items)
    return f'<ul class="checks{" cols" if cols else ""}">{li}</ul>'


def map_html(lang):
    return (f'<div class="map"><iframe src="{SITE["map_src"]}" title="{E(U["map_title"][lang])}" loading="lazy" allowfullscreen '
            f'referrerpolicy="strict-origin-when-cross-origin"></iframe></div>')


def contact_list(lang):
    rows = [
        ("telephone-fill", U["phone_label"][lang], f'<a href="{PHONE_TEL}">{E(SITE["phone_display"])}</a>', ""),
        ("whatsapp", U["whatsapp_label"][lang], f'<a href="https://wa.me/{SITE["wa_number"]}" target="_blank" rel="noopener">{E(SITE["phone_display"])}</a>', "o"),
        ("envelope-fill", U["email_label"][lang], f'<a href="mailto:{SITE["email"]}">{E(SITE["email"])}</a>', ""),
        ("geo-alt-fill", U["address_label"][lang], f'<a href="{MAPS_LINK}" target="_blank" rel="noopener">{E(SITE["street"])}<br>{E(SITE["postal"])} {E(SITE["district"])} / {E(SITE["city"])} / Türkiye</a>', "n"),
        ("clock", U["hours_label"][lang], f'<span style="font-weight:800;color:var(--navy)">{E(SITE["hours"])}</span>', "o"),
    ]
    li = "".join(f'<li><span class="bubble {b}">{ic(i)}</span><div><b>{E(lbl)}</b>{val}</div></li>' for i, lbl, val, b in rows)
    return f'<ul class="contact-list">{li}</ul>'


def service_cards(lang, keys, cls="g3"):
    out = []
    for k in keys:
        if k == "corporate":
            title, short, icn, b = NAME["corporate"][lang], CORPORATE["intro"][lang].split(". ")[0] + ".", "buildings", "n"
        elif k in DETAILS:
            d = DETAILS[k]
            title, short, icn, b = NAME[k][lang], d["short"][lang], ICONS[d["icon"]], BUBBLE[d["cat"]]
        else:
            cc = next(x for x in CATS if x["key"] == k)
            title, short, icn, b = NAME[k][lang], cc["short"][lang], ICONS[cc["icon"]], BUBBLE[k]
        out.append(f'<a class="card rv" href="{path_of(lang, k)}"><span class="bubble {b}">{ic(icn)}</span><h3>{E(title)}</h3><p>{E(short)}</p>'
                   f'<span class="more">{E(U["more"][lang])} {ic("arrow-right")}</span></a>')
    return f'<div class="grid {cls}">' + "".join(out) + "</div>"


# ------------------------------------------------------------------ form
def form_html(lang, mode):
    F = FORM
    pre = mode + "-"
    cats = "".join(f'<option value="{k}">{E(t[lang])}</option>' for k, t in zip(FORM_CAT_KEYS, FORM_CATEGORIES)
                   if C.PROMOTE_AUTHORIZED_SERVICES or k not in AUTH_FORM_KEYS)
    issues = "".join(f'<option value="{i}">{E(t[lang])}</option>' for i, t in enumerate(ISSUES))
    hoods = "".join(f'<option value="{h[0]}">{E(h[1][LANGS.index(lang)])}</option>' for h in HOODS)

    def fld(name, label, control, req=True):
        return (f'<div class="field"><label for="{pre}{name}">{E(label)}{" <span class=\"req\" aria-hidden=\"true\">*</span>" if req else ""}</label>'
                f'{control}<div class="err" role="alert"></div></div>')

    sel = lambda name, opts: f'<select id="{pre}{name}" name="{name}"><option value="">{E(F["choose"][lang])}</option>{opts}</select>'
    return f'''<form class="kform" data-kform="{mode}" novalidate>
<p class="corp-badge note" hidden>{ic("buildings")}<span>{E(MSG["corp"][lang])}</span></p>
<input type="hidden" name="corp" value="0">
<div class="hp" aria-hidden="true"><label>Website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
<div class="row">{fld("name", F["name"][lang], f'<input id="{pre}name" name="name" type="text" autocomplete="name" maxlength="80" required>')}
{fld("phone", F["phone"][lang], f'<input id="{pre}phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" maxlength="24" placeholder="+90 5xx xxx xx xx" required>')}</div>
<div class="row">{fld("category", F["category"][lang], sel("category", cats))}{fld("issue", F["issue"][lang], sel("issue", issues))}</div>
{fld("desc", F["desc"][lang], f'<textarea id="{pre}desc" name="desc" maxlength="600" required></textarea>')}
<div class="row">{fld("hood", F["hood"][lang], sel("hood", hoods))}{fld("date", F["date"][lang], f'<input id="{pre}date" name="date" type="date">', False)}</div>
{fld("address", F["address"][lang], f'<input id="{pre}address" name="address" type="text" autocomplete="street-address" maxlength="200" required>')}
{fld("note", F["note"][lang], f'<textarea id="{pre}note" name="note" maxlength="600" style="min-height:76px"></textarea>', False)}
<div class="field"><div class="check"><input type="checkbox" id="{pre}consent" name="consent"><label for="{pre}consent">{E(F["consent"][lang])} (<a href="{path_of(lang, "kvkk")}" target="_blank" rel="noopener">{E(F["consent_link"][lang])}</a>)</label></div><div class="err" role="alert"></div></div>
<p class="form-hint">{ic("paperclip")}<span>{E(F["hint"][lang])}</span></p>
<div class="form-status" role="status" aria-live="polite"></div>
<button class="btn btn-wa" type="submit">{ic("whatsapp")}<span>{E(F["submit"][lang])}</span></button>
</form>'''


def dialog_html(lang):
    return (f'<dialog id="wa-dialog" class="wa-dialog" aria-labelledby="wa-title"><div class="dlg-head"><div><h2 id="wa-title">{E(FORM["title"][lang])}</h2>'
            f'<p>{E(FORM["intro"][lang])}</p></div><button class="dlg-x" type="button" data-close aria-label="{E(U["close"][lang])}">{ic("x-lg")}</button></div>'
            f'<div class="dlg-body">{form_html(lang, "dialog")}</div></dialog>')


# ------------------------------------------------------------------ hero çizimi
def hero_art():
    star = lambda x, y, n, ex="": f'<use href="#i-{n}" x="{x}" y="{y}" width="34" height="34" fill="#fff" {ex}/>'
    waves = "".join(f'<path class="flow" d="M{x} 262 q-16 22 0 44 t0 44 t0 44" fill="none" stroke="#bfe6fb" stroke-width="5" stroke-linecap="round" opacity=".85" style="animation-delay:{i*.25}s"/>' for i, x in enumerate([128, 194, 260, 326, 392]))
    return f'''<svg viewBox="0 0 520 460" role="img" aria-label="Kemer Klima – klima, elektrik, kombi" focusable="false">
<defs><linearGradient id="hg1" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#19d3dc"/><stop offset="1" stop-color="#00a9b4"/></linearGradient></defs>
<circle cx="260" cy="230" r="205" fill="rgba(255,255,255,.05)"/><circle cx="260" cy="230" r="150" fill="none" stroke="rgba(255,255,255,.14)" stroke-dasharray="3 9"/>
<g class="spin" opacity=".12"><use href="#i-snow" x="150" y="120" width="220" height="220" fill="#fff"/></g>
<g class="float"><rect x="56" y="96" width="408" height="130" rx="24" fill="url(#hg1)"/><rect x="56" y="156" width="408" height="30" fill="#272d3a"/><rect x="56" y="196" width="408" height="3" fill="rgba(255,255,255,.7)"/><rect x="82" y="205" width="356" height="8" rx="4" fill="rgba(255,255,255,.9)"/><rect x="392" y="116" width="40" height="7" rx="3.5" fill="#fff"/><circle cx="92" cy="124" r="6" fill="#ffb15e"/></g>
<g class="float">{waves}</g>
<g class="float2"><circle cx="70" cy="330" r="34" fill="rgba(255,255,255,.12)" stroke="rgba(255,255,255,.35)"/>{star(53, 313, "snow")}</g>
<g class="float"><circle cx="456" cy="310" r="34" fill="#ff7a1a"/>{star(439, 293, "lightning-charge-fill")}</g>
<g class="float2"><circle cx="96" cy="410" r="30" fill="rgba(255,255,255,.12)" stroke="rgba(255,255,255,.35)"/>{star(80, 394, "fire")}</g>
<g class="float"><circle cx="430" cy="410" r="30" fill="rgba(255,255,255,.12)" stroke="rgba(255,255,255,.35)"/>{star(414, 394, "gear-fill")}</g>
<g class="float2"><rect x="196" y="396" width="132" height="38" rx="19" fill="#fff"/><text x="262" y="421" text-anchor="middle" font-family="Manrope,Arial,sans-serif" font-weight="800" font-size="16" fill="#0a1f44">08:00–22:00</text></g>
</svg>'''


# ------------------------------------------------------------------ SEO
def business_ld(lang):
    ld = {
        "@context": "https://schema.org", "@type": ["HVACBusiness", "LocalBusiness"], "@id": DOMAIN + "/#business",
        "name": SITE["name"], "url": DOMAIN + path_of(lang, "home"),
        "image": DOMAIN + "/assets/img/og-image.png", "logo": DOMAIN + "/assets/img/logo.png",
        "telephone": SITE["phone_tel"], "email": SITE["email"],
        "description": HOME["sub"][lang],
        "address": {"@type": "PostalAddress", "streetAddress": SITE["street"], "addressLocality": SITE["district"],
                    "addressRegion": SITE["city"], "postalCode": SITE["postal"], "addressCountry": SITE["country"]},
        "geo": {"@type": "GeoCoordinates", "latitude": C.GEO[0], "longitude": C.GEO[1]},
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": C.OPEN_DAYS, "opens": C.OPEN_FROM, "closes": C.OPEN_TO}],
        "areaServed": [{"@type": "Place", "name": hood_name("tr", h[0]) + ", Kemer, Antalya"} for h in HOODS],
        "knowsLanguage": ["tr", "en", "ru", "de"],
        "hasMap": MAPS_LINK,
        "sameAs": [u for _, _, u in C.SOCIAL],
    }
    return ld


def jsonld(*objs):
    return "".join(f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False, separators=(",", ":"))}</script>' for o in objs)


def faq_ld(lang, items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q[lang], "acceptedAnswer": {"@type": "Answer", "text": a[lang]}} for q, a in items]}


def breadcrumb_ld(lang, trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + p} for i, (n, p) in enumerate(trail)]}


def service_ld(lang, name, desc, url, area=None):
    return {"@context": "https://schema.org", "@type": "Service", "name": name, "description": desc, "url": url,
            "provider": {"@id": DOMAIN + "/#business"}, "serviceType": name,
            "areaServed": {"@type": "Place", "name": (area + ", " if area else "") + "Kemer, Antalya"}}


# ------------------------------------------------------------------ sayfa gövdeleri
def body_home(lang):
    H = HOME
    cats = ""
    for c in CATS:
        items = cat_items(c)[:5]
        li = "".join(f'<li>{ic("check-circle-fill")}<span>{E(t[lang])}</span></li>' for t in items)
        cats += (f'<a class="card cat-card rv" href="{path_of(lang, c["key"])}"><span class="bubble {BUBBLE[c["key"]]}">{ic(ICONS[c["icon"]])}</span>'
                 f'<h3>{E(c["name"][lang])}</h3><p>{E(c["short"][lang])}</p><ul class="items">{li}</ul><span class="more">{E(U["more"][lang])} {ic("arrow-right")}</span></a>')
    stats = "".join(f'<div class="panel rv" style="text-align:center;padding:22px 14px"><div style="font-size:2.1rem;font-weight:800;color:var(--navy);line-height:1">{v}</div>'
                    f'<div style="color:var(--muted);font-weight:600;font-size:.88rem;margin-top:6px">{E(STAT[k][LANGS.index(lang)])}</div></div>'
                    for k, v in (("years", "10+"), ("hoods", "12"), ("hours", "08–22")))
    why = "".join(f'<div class="feat rv"><span class="bubble {"o" if i % 2 else ""}">{ic(n)}</span><div><h3>{E(t[lang])}</h3><p>{E(p[lang])}</p></div></div>'
                  for i, ((t, p), n) in enumerate(zip(H["why"], ["patch-check-fill", "gear-fill", "buildings", "whatsapp"])))
    facts = "".join(f'<li>{ic("check-circle-fill")}<span>{E(f[lang])}</span></li>' for f in H["facts"])
    areas = "".join(f'<li><a href="{path_of(lang, "area", h[0])}">{ic("geo-alt-fill")}<span>{E(hood_name(lang, h[0]))}</span></a></li>' for h in HOODS)
    reviews = ""
    if C.REVIEWS:
        cards = "".join(f'<figure class="card review rv"><div class="stars" aria-label="{r["rating"]}/5">{"".join(ic("star-fill") for _ in range(int(r["rating"])))}</div>'
                        f'<blockquote>{E(r["text"])}</blockquote><figcaption><cite>{E(r["name"])}</cite></figcaption></figure>' for r in C.REVIEWS)
        reviews = f'<div class="reviews">{cards}</div>'
    else:
        reviews = ""
    rev_link = f'<p class="rv"><a class="btn btn-outline" href="{MAPS_REVIEWS}" target="_blank" rel="noopener">{ic("star-fill")}<span>{E(UX["reviews_open"][lang])}</span></a></p>'
    return f'''<section class="hero"><div class="wrap"><div>
<span class="eyebrow">{ic("geo-alt-fill")} Kemer · Antalya</span>
<h1>{H1_BRAND[lang]}<span class="tag" style="display:block">{E(H["h1_tag"][lang])}</span></h1>
<p class="sub">{E(H["sub"][lang])}</p>
<div class="hero-btns">{btn_call(lang)}{btn_wa(lang)}<a class="btn btn-ghost" href="#hizmetler">{E(U["services"][lang])}</a><a class="btn btn-ghost" href="{path_of(lang, "corporate")}">{E(U["corporate_btn"][lang])}</a></div>
<ul class="facts">{facts}</ul></div>
<div class="hero-art">{hero_art()}</div></div></section>

<section class="section"><div class="wrap two"><div class="rv"><span class="kicker">Kemer Klima</span><h2>{E(H["about_h"][lang])}</h2>{"".join(f"<p>{E(p[lang])}</p>" for p in H["about_p"])}
<a class="btn btn-outline btn-sm" href="{path_of(lang, "about")}">{E(U["more"][lang])} {ic("arrow-right")}</a></div><div class="grid g3" style="gap:14px">{stats}</div></div></section>

<section class="section alt" id="hizmetler"><div class="wrap"><div class="sec-head"><span class="kicker">{E(U["services"][lang])}</span><h2>{E(H["cats_h"][lang])}</h2></div><div class="grid g4">{cats}</div></div></section>

<section class="section"><div class="wrap"><div class="sec-head"><h2>{E(H["featured_h"][lang])}</h2></div>{service_cards(lang, ["ac_repair", "ac_maint", "ac_install", "electrical_repair", "boiler_repair", "boiler_maint"])}</div></section>

<section class="section alt"><div class="wrap"><div class="sec-head"><h2>{E(H["why_h"][lang])}</h2></div><div class="grid g2" style="gap:28px 40px">{why}</div></div></section>

<section class="section dark"><div class="wrap two" style="align-items:center"><div class="rv"><span class="kicker" style="color:#ffb15e">{E(U["corporate_btn"][lang])}</span><h2>{E(H["corp_h"][lang])}</h2><p style="color:#cfe0f5">{E(H["corp_p"][lang])}</p>
<div class="hero-btns" style="margin-top:20px">{btn_wa(lang, H["corp_wa"][lang], corp=True)}<a class="btn btn-ghost" href="{path_of(lang, "corporate")}">{E(U["more"][lang])}</a></div></div>
<div class="rv">{check_list(CORPORATE["items"][:6], lang)}</div></div></section>

<section class="section"><div class="wrap"><div class="sec-head"><h2>{E(H["regions_h"][lang])}</h2><p>{E(H["regions_p"][lang])}</p></div><ul class="area-grid">{areas}</ul></div></section>

<section class="section alt"><div class="wrap"><div class="sec-head"><span class="kicker">{E(H["reviews_src"][lang])}</span><h2>{E(H["reviews_h"][lang])}</h2><p>{E(UX["no_reviews_cta"][lang]) if not C.REVIEWS else ""}</p></div>{reviews}{rev_link}</div></section>

<section class="section"><div class="wrap two"><div><div class="sec-head"><h2>{E(H["faq_h"][lang])}</h2></div>{faq_html(lang, FAQ[:5])}<p style="margin-top:20px"><a class="btn btn-outline btn-sm" href="{path_of(lang, "faq")}">{E(NAME["faq"][lang])} {ic("arrow-right")}</a></p></div>
<div id="iletisim"><div class="sec-head"><h2>{E(H["contact_h"][lang])}</h2></div><div class="panel">{contact_list(lang)}<div class="hero-btns" style="margin-bottom:0">{btn_call(lang)}{btn_wa(lang)}</div></div></div></div></section>

<section class="section alt" style="padding-top:clamp(30px,5vw,50px)"><div class="wrap">{map_html(lang)}<p style="margin:12px 0 0"><a href="{MAPS_LINK}" target="_blank" rel="noopener">{E(U["open_maps"][lang])} {ic("box-arrow-up-right")}</a></p></div></section>'''


def body_about(lang, trail):
    H = HOME
    why = "".join(f'<div class="feat rv"><span class="bubble {"o" if i % 2 else ""}">{ic(n)}</span><div><h3>{E(t[lang])}</h3><p>{E(p[lang])}</p></div></div>'
                  for i, ((t, p), n) in enumerate(zip(H["why"], ["patch-check-fill", "gear-fill", "buildings", "whatsapp"])))
    return (page_hero(lang, trail, NAME["about"][lang], H["sub"][lang]) +
            f'<section class="section"><div class="wrap prose">{"".join(f"<p>{E(p[lang])}</p>" for p in H["about_p"])}<p>{E(UX["about_p3"][lang])}</p></div></section>'
            f'<section class="section alt"><div class="wrap"><div class="sec-head"><h2>{E(H["why_h"][lang])}</h2></div><div class="grid g2" style="gap:28px 40px">{why}</div></div></section>'
            + steps_html(lang) + cta_band(lang))


def body_category(lang, key, trail):
    c = next(x for x in CATS if x["key"] == key)
    dets = [k for k, d in DETAILS.items() if d["cat"] == key]
    if key == "industrial":
        dets = ["corporate"]
    intro = "".join(f"<p>{E(p[lang])}</p>" for p in c["intro"])
    cards = service_cards(lang, dets, "g3") if dets else ""
    cards_sec = f'<section class="section alt"><div class="wrap"><div class="sec-head"><h2>{E(UX["all_services"][lang])}</h2></div>{cards}</div></section>' if dets else ""
    return (page_hero(lang, trail, NAME[key][lang], DESC[key][lang], wide=True) +
            f'<section class="section"><div class="wrap two"><div class="prose rv">{intro}<div class="hero-btns" style="margin-top:20px">{btn_call(lang, "btn btn-primary")}{btn_wa(lang, cat=CAT_PRESET.get(key, ""))}</div></div>'
            f'<div class="rv"><h2 style="font-size:1.35rem">{E(U["what_we_do"][lang])}</h2>{check_list(cat_items(c), lang)}</div></div></section>'
            + cards_sec + steps_html(lang) +
            f'<section class="section"><div class="wrap"><div class="sec-head"><h2>{E(UX["areas_h"][lang])}</h2></div>{area_chips(lang)}</div></section>' + cta_band(lang, cat=CAT_PRESET.get(key, "")))


def body_detail(lang, key, trail):
    d = DETAILS[key]
    related = [k for k, x in DETAILS.items() if x["cat"] == d["cat"] and k != key] + [d["cat"]]
    rel = "".join(f'<li><a href="{path_of(lang, k)}">{ic("arrow-right")}{E(NAME[k][lang])}</a></li>' for k in related)
    return (page_hero(lang, trail, NAME[key][lang], d["short"][lang], wide=True) +
            f'<section class="section"><div class="wrap two"><div class="prose rv"><p style="font-size:1.1rem">{E(d["intro"][lang])}</p><h2>{E(d["list_h"][lang])}</h2>{check_list(d["list"], lang)}'
            f'<div class="note" style="margin-top:22px">{ic("shield-check")}<span>{E(d["extra"][lang])}</span></div></div>'
            f'<div class="rv"><div class="panel"><h3>{E(U["request_cta_title"][lang])}</h3><p style="color:var(--muted)">{E(U["request_cta_text"][lang])}</p>'
            f'<div style="display:grid;gap:10px">{btn_call(lang)}{btn_wa(lang, cat=CAT_PRESET.get(key, ""))}</div></div>'
            f'<div class="panel" style="margin-top:18px"><h3>{E(U["related"][lang])}</h3><ul class="chips" style="display:grid;gap:8px">{rel}</ul></div></div></div></section>'
            + steps_html(lang) +
            f'<section class="section"><div class="wrap"><div class="sec-head"><h2>{E(UX["areas_h"][lang])}</h2></div>{area_chips(lang)}</div></section>' + cta_band(lang, cat=CAT_PRESET.get(key, "")))


def body_corporate(lang, trail):
    cards = "".join(f'<div class="card rv"><span class="bubble {"n" if i % 2 else ""}">{ic(n)}</span><h3>{E(t[lang])}</h3></div>'
                    for i, (t, n) in enumerate(zip(CORPORATE["items"], ["buildings", "snow", "snow", "tools", "lightning-charge-fill", "wind", "clock", "gear-fill"])))
    return (page_hero(lang, trail, NAME["corporate"][lang], CORPORATE["intro"][lang], wide=True) +
            f'<section class="section"><div class="wrap"><div class="grid g4">{cards}</div></div></section>'
            f'<section class="section alt"><div class="wrap two"><div class="rv"><h2>{E(CORPORATE["plan_h"][lang])}</h2><p>{E(CORPORATE["plan_p"][lang])}</p>'
            f'<div class="hero-btns">{btn_wa(lang, HOME["corp_wa"][lang], corp=True)}{btn_call(lang)}</div></div><div class="rv">{check_list(CORPORATE["items"], lang)}</div></div></section>'
            + steps_html(lang) + cta_band(lang, corp=True))


def body_areas(lang, trail):
    areas = "".join(f'<li><a href="{path_of(lang, "area", h[0])}">{ic("geo-alt-fill")}<span>{E(hood_name(lang, h[0]))}</span></a></li>' for h in HOODS)
    return (page_hero(lang, trail, NAME["areas"][lang], HOME["regions_p"][lang]) +
            f'<section class="section"><div class="wrap"><ul class="area-grid">{areas}</ul><p class="prose" style="margin-top:28px;color:var(--muted)">{E(FAQ[0][1][lang])}</p></div></section>' + cta_band(lang))


def body_area(lang, hood, trail):
    n = page_n(lang, hood)
    typ = HOOD_BY[hood][2]
    keys = AREA_SERVICE_ORDER[typ]
    return (page_hero(lang, trail, UX["area_h1"][lang].format(n=n) if hood != "merkez" else merkez_txt(lang)["h1"], HOOD_LOCAL[hood][lang], wide=True) +
            f'<section class="section"><div class="wrap two"><div class="prose rv"><p style="font-size:1.08rem">{E(TYPE_P[typ][lang].format(n=n))}</p>'
            f'<h2>{E(UX["area_customers_h"][lang])}</h2>{check_list(UX["area_customers"], lang, cols=True)}</div>'
            f'<div class="rv"><div class="panel"><h3>{E(UX["area_wa"][lang].format(n=n))}</h3><p style="color:var(--muted)">{E(U["request_cta_text"][lang])}</p>'
            f'<div style="display:grid;gap:10px">{btn_call(lang)}{btn_wa(lang, UX["area_wa"][lang].format(n=n), hood=hood)}</div>'
            f'<p style="margin:14px 0 0;color:var(--muted);font-size:.9rem">{ic("clock")} {E(SITE["hours"])}</p></div></div></div></section>'
            f'<section class="section alt"><div class="wrap"><div class="sec-head"><h2>{E(UX["area_services_h"][lang].format(n=n))}</h2></div>{service_cards(lang, keys)}</div></section>'
            f'<section class="section"><div class="wrap two"><div><div class="sec-head"><h2>{E(HOME["faq_h"][lang])}</h2></div>{faq_html(lang, [(q, a) for q, a in [(T_fmt(q, n), T_fmt(a, n)) for q, a in UX["area_faq"]]])}</div>'
            f'<div><div class="sec-head"><h2>{E(UX["other_areas"][lang])}</h2></div>{area_chips(lang, hood)}</div></div></section>' + cta_band(lang, hood=hood))


def T_fmt(t, n):
    return {l: v.format(n=n) for l, v in t.items()}


def merkez_txt(lang):
    return {
        "tr": {"h1": "Kemer Merkez Klima, Elektrik ve Kombi Servisi", "title": "Kemer Merkez Klima Servisi, Elektrik ve Kombi | Kemer Klima",
               "desc": "Kemer merkezde klima tamiri, bakımı, montajı, elektrik ve kombi servisi için Kemer Klima'ya ulaşın. 08:00–22:00, telefon ve WhatsApp."},
        "en": {"h1": "Air Conditioning, Electrical and Boiler Service in Kemer Centre", "title": "Kemer Centre AC Repair, Electrical and Boiler Service | Kemer Klima",
               "desc": "Contact Kemer Klima for AC repair, maintenance, installation, electrical and boiler service in Kemer centre. 08:00–22:00, phone and WhatsApp."},
        "ru": {"h1": "Кондиционеры, электрика и котлы: сервис в центре Кемера", "title": "Центр Кемера: кондиционеры, электрика, котлы | Kemer Klima",
               "desc": "Kemer Klima: ремонт, обслуживание и монтаж кондиционеров, электрика и котлы в центре Кемера. 08:00–22:00, телефон и WhatsApp."},
        "de": {"h1": "Klima-, Elektro- und Heizkessel-Service im Zentrum von Kemer", "title": "Kemer Zentrum: Klima, Elektro, Heizkessel | Kemer Klima",
               "desc": "Kemer Klima für Klima-Reparatur, Wartung, Montage, Elektro- und Heizkessel-Service im Zentrum von Kemer. 08:00–22:00, Telefon und WhatsApp."},
    }[lang]


def body_contact(lang, trail):
    return (page_hero(lang, trail, NAME["contact"][lang], DESC["contact"][lang]) +
            f'<section class="section"><div class="wrap two"><div class="rv"><div class="panel">{contact_list(lang)}<div class="hero-btns" style="margin:0 0 18px">{btn_call(lang)}{btn_wa(lang)}</div>'
            f'<h3 style="font-size:1rem">{E(U["social_label"][lang])}</h3>{social_html("dark")}</div></div>'
            f'<div class="rv" id="servis-formu"><div class="panel"><h2 style="font-size:1.5rem">{E(FORM["title"][lang])}</h2><p style="color:var(--muted)">{E(FORM["intro"][lang])}</p>{form_html(lang, "inline")}</div></div></div></section>'
            f'<section class="section alt" style="padding-top:clamp(30px,5vw,50px)"><div class="wrap">{map_html(lang)}<p style="margin:12px 0 0"><a href="{MAPS_LINK}" target="_blank" rel="noopener">{E(U["open_maps"][lang])} {ic("box-arrow-up-right")}</a></p></div></section>')


def body_faq(lang, trail):
    return (page_hero(lang, trail, NAME["faq"][lang], DESC["faq"][lang]) +
            f'<section class="section"><div class="wrap">{faq_html(lang, FAQ)}</div></section>' + cta_band(lang))


def body_legal(lang, key, trail):
    secs = []
    for h, t in LEGAL["kvkk" if key == "kvkk" else key]:
        txt = t[lang]
        if txt == "__GA_ON__":
            txt = GA_TEXT[bool(SITE["google_analytics_id"])][lang]
        secs.append(f'<h2>{E(h[lang])}</h2><p>{E(txt)}</p>')
    ent = f"<p><strong>{E(C.LEGAL_ENTITY)}</strong></p>" if C.LEGAL_ENTITY else ""
    return (page_hero(lang, trail, NAME[key][lang], DESC[key][lang]) +
            f'<section class="section"><div class="wrap prose">{ent}{"".join(secs)}<p style="color:var(--muted);margin-top:2em">{E(UX["updated"][lang])}: {TODAY}</p></div></section>')


# ------------------------------------------------------------------ sayfa çatısı
def nav_html(lang, key, hood):
    cur = lambda k: ' aria-current="page"' if key == k and not hood else ""
    svc_keys = [c["key"] for c in CATS]
    dd = "".join(f'<a href="{path_of(lang, c["key"])}"{cur(c["key"])}>{ic(ICONS[c["icon"]])}{E(c["name"][lang])}</a>' for c in CATS)
    in_svc = key in svc_keys or key in DETAILS
    return (f'<nav class="nav" id="nav" aria-label="{E(U["menu"][lang])}">'
            f'<a href="{path_of(lang, "home")}"{cur("home")}>{E(NAV["home"][lang])}</a>'
            f'<a href="{path_of(lang, "about")}"{cur("about")}>{E(NAV["about"][lang])}</a>'
            f'<div class="dd{" " if in_svc else ""}"><button type="button" aria-haspopup="true" aria-expanded="false">{E(NAV["services"][lang])} {ic("chevron-down")}</button><div class="dd-menu">{dd}</div></div>'
            f'<a href="{path_of(lang, "corporate")}"{cur("corporate")}>{E(NAV["corporate"][lang])}</a>'
            f'<a href="{path_of(lang, "areas")}"{" aria-current=page" if key in ("areas", "area") else ""}>{E(NAV["areas"][lang])}</a>'
            f'<a href="{path_of(lang, "faq")}"{cur("faq")}>{E(NAV["faq"][lang])}</a>'
            f'<a href="{path_of(lang, "contact")}"{cur("contact")}>{E(NAV["contact"][lang])}</a></nav>')


def lang_links(key, hood, cur):
    desk = "".join(f'<a href="{path_of(l, key, hood)}" hreflang="{HTML_LANG[l]}" lang="{HTML_LANG[l]}" data-lang="{l}"{" aria-current=true" if l == cur else ""}>{FLAGS[l]}<span>{LANG_NAMES[l]}</span></a>' for l in LANGS)
    mob = "".join(f'<li><a href="{path_of(l, key, hood)}" hreflang="{HTML_LANG[l]}" lang="{HTML_LANG[l]}" data-lang="{l}"{" aria-current=true" if l == cur else ""}>{FLAGS[l]}<span>{LANG_NAMES[l]}</span></a></li>' for l in LANGS)
    return desk, mob


def header_html(lang, key, hood):
    desk, mob = lang_links(key, hood, lang)
    return f'''<div class="topbar"><div class="wrap"><div class="tb-info"><a href="{PHONE_TEL}">{ic("telephone-fill")}{E(SITE["phone_display"])}</a><span>{ic("clock")}{E(SITE["hours"])}</span></div><div class="langs" role="group" aria-label="{E(U["language"][lang])}">{desk}</div></div></div>
<header class="site-header"><div class="wrap"><a class="brand" href="{path_of(lang, "home")}" aria-label="Kemer Klima – {E(NAV["home"][lang])}"><img src="/assets/img/logo.png" width="373" height="259" alt="Kemer Klima logo" fetchpriority="high"></a>
{nav_html(lang, key, hood)}
<div class="hd-actions"><a class="btn btn-primary btn-sm btn-call" href="{PHONE_TEL}">{ic("telephone-fill")}<span>{E(U["call"][lang])}</span></a>
<div class="lang-m"><button type="button" aria-haspopup="true" aria-expanded="false" aria-label="{E(U["language"][lang])}">{FLAGS[lang]}<span>{lang.upper()}</span>{ic("chevron-down")}</button><ul>{mob}</ul></div>
<button class="menu-btn" id="menu-btn" type="button" aria-expanded="false" aria-controls="nav" aria-label="{E(U["menu"][lang])}">{ic("list")}</button></div></div></header>'''


def footer_html(lang):
    svc = "".join(f'<li><a href="{path_of(lang, c["key"])}">{E(c["name"][lang])}</a></li>' for c in CATS) + f'<li><a href="{path_of(lang, "corporate")}">{E(NAV["corporate"][lang])}</a></li>'
    comp = "".join(f'<li><a href="{path_of(lang, k)}">{E(NAME[k][lang])}</a></li>' for k in ("about", "areas", "faq", "contact"))
    legal = "".join(f'<a href="{path_of(lang, k)}">{E(NAME[k][lang])}</a>' for k in ("privacy", "kvkk", "cookies"))
    return f'''<footer class="footer"><div class="wrap"><div class="top">
<div><span class="logo-card"><img src="/assets/img/logo.png" width="373" height="259" alt="Kemer Klima" loading="lazy"></span><p class="about">{E(HOME["sub"][lang])}</p>{social_html()}</div>
<div><h4>{E(U["footer_services"][lang])}</h4><ul>{svc}</ul></div>
<div><h4>{E(U["footer_company"][lang])}</h4><ul>{comp}</ul></div>
<div><h4>{E(NAV["contact"][lang])}</h4><div class="ci">
<div>{ic("geo-alt-fill")}<span>{E(SITE["street"])}<br>{E(SITE["postal"])} {E(SITE["district"])} / {E(SITE["city"])} / Türkiye</span></div>
<div>{ic("telephone-fill")}<a href="{PHONE_TEL}">{E(SITE["phone_display"])}</a></div>
<div>{ic("whatsapp")}<a href="https://wa.me/{SITE["wa_number"]}" target="_blank" rel="noopener">WhatsApp</a></div>
<div>{ic("envelope-fill")}<a href="mailto:{SITE["email"]}">{E(SITE["email"])}</a></div>
<div>{ic("clock")}<span>{E(SITE["hours"])}</span></div></div></div></div>
<div class="bottom"><span>© {date.today().year} Kemer Klima. {E(U["rights"][lang])}</span><div class="legal">{legal}<button type="button" data-cc-open>{E(UX["cc_settings"][lang])}</button></div></div></div></footer>'''


def cookie_html(lang):
    ga = bool(SITE["google_analytics_id"])
    text = U["cc_text_ga" if ga else "cc_text_min"][lang]
    btns = (f'<button class="btn btn-primary btn-sm" data-cc="yes">{E(U["cc_accept"][lang])}</button><button class="btn btn-outline btn-sm" data-cc="no">{E(U["cc_reject"][lang])}</button>' if ga
            else f'<button class="btn btn-primary btn-sm" data-cc="ok">{E(U["cc_ok"][lang])}</button>')
    return f'<div class="cc" id="cc" role="dialog" aria-live="polite" aria-label="Cookie"><p>{E(text)} <a href="{path_of(lang, "cookies")}">{E(U["cc_more"][lang])}</a></p><div class="btns">{btns}</div></div>'


def mbar_html(lang, key=None, hood=None):
    return f'<div class="mbar">{btn_call(lang, "btn btn-primary", short=True)}{btn_wa(lang, cat=CAT_PRESET.get(key, ""), hood=hood or "", corp=(key == "corporate"))}</div>'


# ------------------------------------------------------------------ meta
def page_meta(lang, key, hood):
    home = path_of(lang, "home")
    homecrumb = (NAV["home"][lang], home)
    if key == "home":
        return dict(title=LD_NAME_HOME[lang], desc=HOME["sub"][lang], trail=[homecrumb], h1=None)
    if key == "area":
        n = page_n(lang, hood)
        if hood == "merkez":
            m = merkez_txt(lang)
            title, desc, h1 = m["title"], m["desc"], m["h1"]
        else:
            title, desc, h1 = UX["area_title"][lang].format(n=n), UX["area_desc"][lang].format(n=n), UX["area_h1"][lang].format(n=n)
        trail = [homecrumb, (NAME["areas"][lang], path_of(lang, "areas")), (n, path_of(lang, key, hood))]
        return dict(title=title, desc=desc, trail=trail, h1=h1)
    name = NAME[key][lang]
    trail = [homecrumb]
    if key in DETAILS:
        ck = DETAILS[key]["cat"]
        trail.append((NAME[ck][lang], path_of(lang, ck)))
    trail.append((name, path_of(lang, key)))
    desc = CORPORATE["meta"][lang] if key == "corporate" else DESC[key][lang]
    return dict(title=f"{name} | Kemer Klima", desc=desc, trail=trail, h1=name)


ASSET_V = {}


def asset_ver(rel):
    if rel not in ASSET_V:
        ASSET_V[rel] = hashlib.md5(open(os.path.join(HERE, "static", rel), "rb").read()).hexdigest()[:8]
    return ASSET_V[rel]


def render(lang, key, hood=None):
    m = page_meta(lang, key, hood)
    trail = m["trail"]
    if key == "home":
        body = body_home(lang)
    elif key == "about":
        body = body_about(lang, trail)
    elif key in ("ac", "electrical", "boiler", "industrial"):
        body = body_category(lang, key, trail)
    elif key in DETAILS:
        body = body_detail(lang, key, trail)
    elif key == "corporate":
        body = body_corporate(lang, trail)
    elif key == "areas":
        body = body_areas(lang, trail)
    elif key == "area":
        body = body_area(lang, hood, trail)
    elif key == "contact":
        body = body_contact(lang, trail)
    elif key == "faq":
        body = body_faq(lang, trail)
    else:
        body = body_legal(lang, key, trail)

    canon = url_of(lang, key, hood)
    alts = "".join(f'<link rel="alternate" hreflang="{HTML_LANG[l]}" href="{url_of(l, key, hood)}">' for l in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{url_of("tr", key, hood)}">'
    og_alt = "".join(f'<meta property="og:locale:alternate" content="{OG_LOCALE[l]}">' for l in LANGS if l != lang)
    lds = []
    if key in ("home", "contact", "areas", "area"):
        lds.append(business_ld(lang))
    if key != "home":
        lds.append(breadcrumb_ld(lang, trail))
    if key in ("ac", "electrical", "boiler", "industrial", "corporate") or key in DETAILS:
        lds.append(service_ld(lang, m["h1"], m["desc"], canon))
    if key == "area":
        lds.append(service_ld(lang, m["h1"], m["desc"], canon, page_n(lang, hood)))
        lds.append(faq_ld(lang, [(T_fmt(q, page_n(lang, hood)), T_fmt(a, page_n(lang, hood))) for q, a in UX["area_faq"]]))
    if key == "faq":
        lds.append(faq_ld(lang, FAQ))
    if key == "home":
        lds.append(faq_ld(lang, FAQ[:5]))
        lds.append({"@context": "https://schema.org", "@type": "WebSite", "name": "Kemer Klima", "url": canon, "inLanguage": HTML_LANG[lang]})
    verify = f'<meta name="google-site-verification" content="{E(SITE["search_console_verification"])}">' if SITE["search_console_verification"] else ""
    font = "manrope-cyrillic-wght-normal.woff2" if lang == "ru" else "manrope-latin-wght-normal.woff2"
    title = E(m["title"])
    desc = E(m["desc"])
    dlg = "" if key == "contact" else dialog_html(lang)
    inner = f'''<a class="skip" href="#main">{E(U["skip"][lang])}</a>
{header_html(lang, key, hood)}
<main id="main">{body}</main>
{footer_html(lang)}
{mbar_html(lang, key, hood)}
{dlg}
{cookie_html(lang)}'''
    page = f'''<!doctype html>
<html lang="{HTML_LANG[lang]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
{alts}
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#0a1f44">
{verify}
<meta property="og:type" content="website"><meta property="og:site_name" content="Kemer Klima"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{DOMAIN}/assets/img/og-image.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Kemer Klima"><meta property="og:locale" content="{OG_LOCALE[lang]}">{og_alt}
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="{DOMAIN}/assets/img/og-image.png">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="48x48" href="/assets/img/favicon-48.png"><link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/{font}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/style.css?v={asset_ver("assets/css/style.css")}">
{jsonld(*lds)}
</head>
<body data-home="{1 if key == "home" else 0}">
@@SPRITE@@
{inner}
<script src="/assets/js/data-{lang}.js?v={DATA_VER[lang]}"></script>
<script src="/assets/js/app.js?v={asset_ver("assets/js/app.js")}" defer></script>
</body>
</html>
'''
    return page.replace("@@SPRITE@@", sprite(page))


# ------------------------------------------------------------------ çıktı
def data_js(lang):
    F = FORM
    d = {"lang": lang, "wa": SITE["wa_number"], "ga": SITE["google_analytics_id"],
         "form": {k: F[k][lang] for k in ("err_required", "err_phone", "err_short", "err_consent", "err_summary", "opened", "popup_blocked")},
         "msg": {k: v[lang] for k, v in MSG.items()}}
    return "window.KK=" + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + ";"


def write(path, content, mode="w"):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    if "b" in mode:
        open(full, mode).write(content)
    else:
        open(full, mode, encoding="utf-8").write(content)


def sitemap(lang):
    out = ['<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for key, hood in all_pages():
        pr = "1.0" if key == "home" else ("0.8" if key in ("ac", "electrical", "boiler", "industrial", "corporate", "contact") or key in DETAILS else "0.6")
        out.append(f"<url><loc>{url_of(lang, key, hood)}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority>")
        for l in LANGS:
            out.append(f'<xhtml:link rel="alternate" hreflang="{HTML_LANG[l]}" href="{url_of(l, key, hood)}"/>')
        out.append(f'<xhtml:link rel="alternate" hreflang="x-default" href="{url_of("tr", key, hood)}"/></url>')
    out.append("</urlset>\n")
    return "\n".join(out)


def build_404():
    links = "".join(f'<li><a href="/{PREFIX[l]}">{FLAGS[l]} {LANG_NAMES[l]}</a></li>' for l in LANGS)
    msgs = "".join(f'<p lang="{l}"><strong>{E(UX["nf_title"][l])}</strong> – {E(UX["nf_text"][l])}</p>' for l in LANGS)
    page = f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>404 | Kemer Klima</title><meta name="robots" content="noindex">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="stylesheet" href="/assets/css/style.css?v={asset_ver("assets/css/style.css")}"></head>
<body><main style="min-height:100vh;display:grid;place-items:center;padding:30px"><div class="panel" style="max-width:560px;text-align:center"><img src="/assets/img/logo.png" width="187" height="130" alt="Kemer Klima" style="margin:0 auto 12px"><h1 style="font-size:2.4rem">404</h1>{msgs}
<ul class="chips" style="justify-content:center;margin-top:16px">{links}</ul></div></main></body></html>'''
    return page.replace("<body>", "<body>" + sprite(page), 1)


def main():
    # eski çıktıyı temizle
    for name in os.listdir(ROOT):
        if name in PRESERVE:
            continue
        p = os.path.join(ROOT, name)
        shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    shutil.copytree(os.path.join(HERE, "static", "assets"), os.path.join(ROOT, "assets"))
    for l in LANGS:
        write(f"assets/js/data-{l}.js", data_js(l))
    # favicon.ico
    from PIL import Image
    Image.open(os.path.join(HERE, "static", "assets", "img", "favicon-48.png")).convert("RGBA").save(os.path.join(ROOT, "favicon.ico"), sizes=[(48, 48), (32, 32), (16, 16)])
    n = 0
    for lang in LANGS:
        for key, hood in all_pages():
            s = slug_of(lang, key, hood)
            write(PREFIX[lang] + (s + "/" if s else "") + "index.html", render(lang, key, hood))
            n += 1
        write(f"sitemap-{lang}.xml", sitemap(lang))
    idx = '<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(
        f"<sitemap><loc>{DOMAIN}/sitemap-{l}.xml</loc><lastmod>{TODAY}</lastmod></sitemap>" for l in LANGS) + "</sitemapindex>\n"
    write("sitemap.xml", idx)
    write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /_src/\n\nSitemap: {DOMAIN}/sitemap.xml\n")
    write("CNAME", DOMAIN.replace("https://", "").replace("http://", "") + "\n")
    write(".nojekyll", "")
    write("404.html", build_404())
    print(f"{n} sayfa üretildi -> {ROOT}")


DATA_VER = {l: hashlib.md5(data_js(l).encode()).hexdigest()[:8] for l in LANGS}

if __name__ == "__main__":
    main()
