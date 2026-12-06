#!/usr/bin/env python3
"""Build the three language editions of the Phuket chart page.

Source: page/src/charts.src.html, one trilingual file.
  <z>..</z>   Chinese           <e>..</e>  English, shown under the Chinese in the bilingual edition
  <ei>..</ei> English, inline    <eo>..</eo> English edition only
  <t>..</t>   Thai
  class="zh" / "en" / "thai" on block elements works the same way.
  [[key|text]] is a link to LINKS[key]; [[!c]] and [[!u]] are the "estimate" and "unverified" tags.

Outputs: page/index.html (Chinese-English), page/en.html (English), page/th.html (Thai).
"""
import pathlib
import re

from bs4 import BeautifulSoup

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / "src" / "charts.src.html"

LINKS = {
    "fb": "https://www.facebook.com/share/p/1Fvi69afhu/",
    "reic303": "https://www.reic.or.th/Upload/2026-11-16-reic-press-release-9m-national-housing-market_40910_1794801375_53753.pdf",
    "reic289": "https://www.reic.or.th/Upload/2026-09-11-reic-press-release-foreigner-condo-transfer-q2-h1_98385_1789114680_75513.pdf",
    "reic278": "https://www.reic.or.th/Upload/260616-PressReleaseREIC-Q1-69-01_33354_1781662138_34489.pdf",
    "reic274": "https://www.reic.or.th/Upload/PressRelease260420-3_334_1776792811_99197.pdf",
    "reic89": "https://www.reic.or.th/Upload/PressRelease210408_56576_1617935942_74796.pdf",
    "thairath": "https://www.thairath.co.th/money/economics/thai_economics/2973386",
    "nation-ru": "https://www.nationthailand.com/business/property/40074116",
    "bp-tat": "https://www.bangkokpost.com/thailand/general/3341533/phuket-visitors-bring-in-nearly-b400bn",
    "c9-26": "https://www.c9hotelworks.com/wp-content/uploads/2026/11/Phuket-Property-Hospitality-Branded-Residences-2026.pdf",
    "c9-25": "https://www.c9hotelworks.com/wp-content/uploads/2025/05/Phuket-Property-Market-Update-Report-May-2025.pdf",
    "c9-br": "https://www.c9hotelworks.com/wp-content/uploads/2026/09/Thailand-Branded-Residences-Market-Review-2026.pdf",
    "airdna": "https://www.airdna.co/vacation-rental-data/app/th/default/phuket/overview",
    "kf25": "https://content.knightfrank.com/research/2838/documents/en/phuket-villa-condominium-market-year-end-2025-12944.pdf",
    "kf24": "https://content.knightfrank.com/research/2838/documents/en/phuket-villa-condominium-market-2024-12106.pdf",
    "bp-h1": "https://www.bangkokpost.com/property/3110282/phuket-real-estate-cools-in-first-half",
    "bp-colliers": "https://www.bangkokpost.com/property/3193864/phuket-investment-poised-to-cool-further-this-year",
    "krungsri": "https://www.krungsri.com/en/research/industry/industry-outlook/real-estate/housing-in-upcountry/io/io-housing-in-phuket-2026",
    "positioning": "https://positioningmag.com/strategic-move/116010",
    "nation-cbre": "https://www.nationthailand.com/business/property/40073080",
    "cbre": "https://mktgdocs.cbre.com/2299/7b68866d-cef2-42d1-b483-000a7e5f4bd6-357448943/Phuket-Overall-Figures-H1_2026.pdf",
    "baanlyy": "https://baanlyy.com/thailand/phuket/rental-market",
    "siamexpat": "https://www.siamexpatproperty.com/condo-fees-phuket-hidden-cam-secrets/",
    "nation-acc": "https://www.nationthailand.com/business/economy/40072713",
    "bp-blitz": "https://www.bangkokpost.com/thailand/general/3291335/phuket-illegal-hotel-blitz-ramps-up",
    "bp-air": "https://www.bangkokpost.com/thailand/general/3177944/phuket-buoyed-by-aviation-tourism-recovery",
    "nation-air": "https://www.nationthailand.com/news/tourism/40066296",
    "bp-arr": "https://www.bangkokpost.com/business/general/3135556/phuket-arrivals-prove-to-be-resilient",
    "nation-nom1": "https://www.nationthailand.com/news/40067671",
    "nation-nom": "https://www.nationthailand.com/news/40067662",
    "nation-quota": "https://www.nationthailand.com/business/property/40067708",
    "nation-75": "https://www.nationthailand.com/news/policy/40039119",
    "nation-99": "https://www.nationthailand.com/news/policy/40055500",
    "thansett": "https://www.thansettakij.com/economy/662733",
    "bot-ltv": "https://www.bot.or.th/th/news-and-media/news/news-20260514.html",
    "bot-mpc": "https://www.bot.or.th/en/news-and-media/news/mpc/news-20261028-5FWvBPSf.html",
    "tat-visa": "https://www.tatnews.org/2026/09/thailand-introduces-new-30-day-and-15-day-visa-exemption-rules-from-15-september/",
    "bp-visa": "https://www.bangkokpost.com/learning/advanced/3199809/buy-property-get-visa-plan-upsets-phuket-tourism-operators",
    "nation-tunnel": "https://www.nationthailand.com/news/policy/40071082",
    "bp-lrt": "https://www.bangkokpost.com/thailand/general/3171763/phuket-mass-transit-plan-flawed",
    "nation-andaman": "https://www.nationthailand.com/news/policy/40065862",
    "nation-private": "https://www.nationthailand.com/business/property/40071924",
    "nation-bonds": "https://www.nationthailand.com/business/property/40063724",
    "tpbs-flood": "https://www.thaipbsworld.com/around-thailand/571833",
    "tpbs-fire": "https://www.thaipbsworld.com/around-thailand/572806",
    "pattaya": "https://thepattayanews.com/2026/11/28/november-2026overview-of-the-pattaya-condominium-market-by-ams/",
    "dubai": "https://www.thenationalnews.com/business/property/2026/10/07/dubai-home-sale-transactions-fall-in-third-quarter-due-to-regional-uncertainty/",
    "bali": "https://magnumestate.com/blog/bali-property-market-report-2026",
    "turkey": "https://restproperty.com/article-en/statioturcii/turkey-real-estate-prices-2026-buy-or-wait/",
    "batumi": "https://iconic.market/batumi/market/",
    "nhatrang": "https://www.realtique.net/en/news/market-update/43990/nha-trang-rental-market-2026-arrivals-yields-foreign-ownership/",
    "drive": "https://drive.google.com/drive/folders/19r4IP7x-WGAZNsCUe4Hj8gp5tNeXPtLR",
}

MODES = {
    "zhen": dict(
        out="index.html", lang="zh-CN", title="普吉公寓市场图表（中英对照）",
        fonts="family=Noto+Sans+SC:wght@400;500;700",
        remove={"thai", "eo"}, tags={"c": "推算 est.", "u": "未核实 unverified"},
    ),
    "en": dict(
        out="en.html", lang="en", title="Phuket Condo Market Charts",
        fonts="family=Noto+Sans:wght@400;500;700",
        remove={"zh", "thai"}, tags={"c": "est.", "u": "unverified"},
    ),
    "th": dict(
        out="th.html", lang="th", title="แผนภูมิตลาดคอนโดภูเก็ต",
        fonts="family=Noto+Sans+Thai:wght@400;500;700&family=Noto+Sans:wght@400;500;700",
        remove={"zh", "en", "ei", "eo"}, tags={"c": "ประมาณการ", "u": "ยังไม่ยืนยัน"},
    ),
}
LANG_CLASSES = {"zh", "en", "ei", "eo", "thai"}
CUSTOM_TAGS = {"z": "zh", "e": "en", "ei": "ei", "eo": "eo", "t": "thai"}


def build(mode):
    m = MODES[mode]
    s = SRC.read_text(encoding="utf-8")
    for tag, cls in CUSTOM_TAGS.items():
        s = s.replace(f"<{tag}>", f'<span class="{cls}">').replace(f"</{tag}>", "</span>")
    s = re.sub(r"\[\[([\w-]+)\|(.+?)\]\]", lambda mo: f'<a href="{LINKS[mo.group(1)]}">{mo.group(2)}</a>', s)
    for k, v in m["tags"].items():
        s = s.replace(f"[[!{k}]]", f'<span class="tag {k}">{v}</span>')
    s = (s.replace("__MODE__", mode).replace("__HTMLLANG__", m["lang"])
          .replace("__TITLE__", m["title"]).replace("__FONTS__", m["fonts"].replace("&", "&amp;")))
    left = re.findall(r"\[\[[^\]]*\]\]", s)
    assert not left, f"unresolved macros: {left[:5]}"

    soup = BeautifulSoup(s, "html.parser")
    for el in soup.select(",".join("." + c for c in m["remove"])):
        el.decompose()
    if mode == "zhen":  # the Chinese line already carries the same tag
        for el in soup.select(".en .tag"):
            if not el.find_parent(id="sources"):
                el.decompose()
    for el in soup.select(",".join("." + c for c in LANG_CLASSES)):
        cls = el.get("class", [])
        if mode == "zhen":
            if "en" in cls or "ei" in cls:
                el["lang"] = "en"
            continue
        el["class"] = [c for c in cls if c not in LANG_CLASSES]
        if not el["class"]:
            del el["class"]
        if el.name == "span" and not el.attrs:
            el.unwrap()
    html = str(soup)
    assert "=&gt;" not in html, "script was escaped"
    (ROOT / m["out"]).write_text(html, encoding="utf-8")
    return m["out"], len(html)


if __name__ == "__main__":
    src = SRC.read_text(encoding="utf-8")
    for tag in CUSTOM_TAGS:
        a, b = src.count(f"<{tag}>"), src.count(f"</{tag}>")
        assert a == b, f"<{tag}> opened {a} times, closed {b} times"
    for mode in MODES:
        print(*build(mode))
