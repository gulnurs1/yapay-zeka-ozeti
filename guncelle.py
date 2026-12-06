import json
import os
import re
from datetime import datetime
from urllib.parse import quote
import urllib.request
import feedparser


def google_news_rss(sorgu, dil="tr"):
    encoded = quote(sorgu)
    if dil == "tr":
        return f"https://news.google.com/rss/search?q={encoded}&hl=tr&gl=TR&ceid=TR:tr"
    return f"https://news.google.com/rss/search?q={encoded}&hl=en-US&gl=US&ceid=US:en"


# Kurum adı kısıtlaması olmadan tüm ekosistemi tarayan açık kaynak listesi
KAYNAKLAR = [
    # 1. Raporlar, Endeksler & Ekonomik Etki
    {"url": google_news_rss('"yapay zeka" rapor OR araştırma OR endeks OR "ekonomik etki"'), "hedef": "reports", "etiket": "Rapor & Araştırma"},
    {"url": google_news_rss('"artificial intelligence" report OR index OR benchmark', dil="en"), "hedef": "reports", "etiket": "Küresel Rapor"},

    # 2. Tüm Türkiye'deki Etkinlik, Çalıştay, Sempozyum & Yarışmalar
    {"url": google_news_rss('"yapay zeka" çalıştay OR zirve OR kongre OR sempozyum OR yarışma'), "hedef": "events", "etiket": "Etkinlik & Çalıştay"},

    # 3. Buluşlar, Patentler, Teknoparklar & Üniversite Ar-Ge Projeleri (Kurum bağımsız)
    {"url": google_news_rss('"yapay zeka" buluş OR patent OR "Ar-Ge" OR proje OR üniversite'), "hedef": "publicPolicies", "etiket": "Buluş & Üniversite Ar-Ge"},
    {"url": google_news_rss('"yapay zeka" girişim OR startup OR yatırım OR unicorn OR exit'), "hedef": "reports", "etiket": "Girişim & Ekosistem"},

    # 4. Kamu, Mevzuat, Yargı, Belediyeler & Eğitim
    {"url": google_news_rss('"yapay zeka" kanun OR mevzuat OR mahkeme OR bakanlık OR belediye'), "hedef": "publicPolicies", "etiket": "Kamu & Hukuk"},
    {"url": google_news_rss('"yapay zeka" eğitim OR lise OR müfredat OR akademi'), "hedef": "publicPolicies", "etiket": "Eğitim & Müfredat"},

    # 5. Sektörel İyi Uygulamalar (Kurumsal Vaka Analizleri)
    {"url": google_news_rss('"yapay zeka" (tasarruf OR verimlilik OR otomasyon) (banka OR fabrika OR perakende OR enerji OR sağlık OR tarım)'), "hedef": "cases", "etiket": "Sektörel İyi Uygulama"},
    {"url": google_news_rss('"AI case study" OR "deployed AI" (efficiency OR savings OR automation)', dil="en"), "hedef": "cases", "etiket": "Küresel Kurumsal Vaka"},

    # 6. Küresel Teknoloji, Modeller, Altyapı & M&A (Katman 0–3)
    {"url": "https://venturebeat.com/category/ai/feed/", "hedef": "globalLayers", "etiket": "VentureBeat AI"},
    {"url": "https://feeds.arstechnica.com/arstechnica/technology-lab", "hedef": "globalLayers", "etiket": "Ars Technica AI"},
    {"url": "https://huggingface.co/blog/feed.xml", "hedef": "globalLayers", "etiket": "Hugging Face Açık Kaynak"},
    {"url": google_news_rss('"artificial intelligence" acquisition OR merger OR IPO OR "billion" deal', dil="en"), "hedef": "globalLayers", "etiket": "Küresel M&A & Finans"},
    {"url": google_news_rss('"AI data center" OR "AI chips" OR "agentic AI" standard OR safety', dil="en"), "hedef": "globalLayers", "etiket": "Altyapı & Standartlar"},

    # 7. Yerli & Küresel Haftalık Bültenler ve Strateji Makaleleri
    {"url": "https://turkiye.ai/feed/", "hedef": "articles", "etiket": "TRAI Bülten"},
    {"url": "https://yapaybulten.com/feed/", "hedef": "articles", "etiket": "Yapay Bülten"},
    {"url": "https://www.deeplearning.ai/the-batch/feed/", "hedef": "articles", "etiket": "The Batch"},
    {"url": "https://importai.substack.com/feed", "hedef": "articles", "etiket": "Import AI"}
]

VERI_DOSYASI = "veri.json"


def veri_yukle():
    if os.path.exists(VERI_DOSYASI):
        with open(VERI_DOSYASI, "r", encoding="utf-8") as f:
            return json.load(f)
    return {
        "sonGuncelleme": datetime.now().strftime("%d.%m.%Y %H:%M"),
        "yeniEklenenler": {
            "reports": [],
            "events": [],
            "publicPolicies": [],
            "cases": [],
            "globalLayers": [],
            "articles": []
        },
        "ekstraStartupNoktalari": [],
        "guncelAkademikLiderler": []
    }


def metin_temizle(html_metin):
    temiz = re.sub(r"<[^>]+>", " ", html_metin or "")
    temiz = re.sub(r"\s+", " ", temiz).strip()
    return temiz[:280] + ("..." if len(temiz) > 280 else "")


def openalex_akademik_guncelle(veri):
    # OpenAlex açık bilim veritabanından Türkiye'de öne çıkan güncel AI yayınlarını çeker
    url = "https://api.openalex.org/works?filter=concepts.id:C154945302,authorships.institutions.country_code:TR,publication_year:2026&sort=cited_by_count:desc&per-page=5"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "YZ26-Portal/1.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            sonuclar = []
            for work in data.get("results", []):
                baslik = work.get("title", "")
                atif = work.get("cited_by_count", 0)
                yazarlar = [a.get("author", {}).get("display_name", "") for a in work.get("authorships", [])[:3]]
                kurumlar = list({
                    inst.get("display_name", "")
                    for a in work.get("authorships", [])
                    for inst in a.get("institutions", [])
                    if inst.get("country_code") == "TR"
                })
                if baslik:
                    sonuclar.append({
                        "title": baslik,
                        "citations": atif,
                        "authors": ", ".join(filter(None, yazarlar)),
                        "institutions": ", ".join(filter(None, kurumlar)) or "Türkiye Üniversiteleri",
                        "link": work.get("id", "")
                    })
            if sonuclar:
                veri["guncelAkademikLiderler"] = sonuclar
    except Exception as e:
        print(f"OpenAlex sorgusu atlandı: {e}")


def guncelle():
    veri = veri_yukle()
    veri.setdefault("yeniEklenenler", {})
    for k in ["reports", "events", "publicPolicies", "cases", "globalLayers", "articles"]:
        veri["yeniEklenenler"].setdefault(k, [])

    mevcut_linkler = set()
    mevcut_basliklar = set()

    for liste in veri["yeniEklenenler"].values():
        for kayit in liste:
            if kayit.get("link"):
                mevcut_linkler.add(kayit["link"])
            if kayit.get("title"):
                mevcut_basliklar.add(kayit["title"].strip().lower())

    yeni_sayisi = 0
    bugun = datetime.now().strftime("%d.%m.%Y")

    for kaynak in KAYNAKLAR:
        try:
            akis = feedparser.parse(kaynak["url"])
            for entry in akis.entries[:5]:
                baslik = entry.get("title", "").strip()
                link = entry.get("link", "").strip()
                ozet = metin_temizle(entry.get("summary", "") or entry.get("description", ""))
                yayinci = entry.get("source", {}).get("title", "") if isinstance(entry.get("source"), dict) else kaynak["etiket"]

                if not baslik or link in mevcut_linkler or baslik.lower() in mevcut_basliklar:
                    continue

                if kaynak["hedef"] == "cases":
                    cumleler = [c.strip() for c in re.split(r'(?<=[.!?])\s+', ozet) if len(c.strip()) > 15]
                    sorun = cumleler[0] if len(cumleler) > 0 else "Sektörel süreçlerde manuel iş yükü ve verimlilik ihtiyacı."
                    cozum = cumleler[1] if len(cumleler) > 1 else baslik
                    kazanim = next(
                        (c for c in cumleler if "%" in c or any(k in c.lower() for k in ["tasarruf", "artış", "azalma", "hızlandı", "savings", "reduced"])),
                        "Operasyonel hız ve maliyet verimliliği sağlandı."
                    )
                    yeni_vaka = {
                        "sector": yayinci or "Sektörel Uygulama",
                        "title": baslik,
                        "problem": sorun,
                        "solution": cozum,
                        "gain": kazanim,
                        "link": link,
                        "date": bugun
                    }
                    veri["yeniEklenenler"]["cases"].insert(0, yeni_vaka)
                    mevcut_linkler.add(link)
                    mevcut_basliklar.add(baslik.lower())
                    yeni_sayisi += 1
                    continue

                if "girişim haritası" in baslik.lower() or "startup" in baslik.lower():
                    sayi_bul = re.search(r"\b(5\d{2}|6\d{2})\b", f"{baslik} {ozet}")
                    if sayi_bul:
                        yeni_sayi = int(sayi_bul.group(1))
                        onceki = veri["ekstraStartupNoktalari"][-1]["value"] if veri.get("ekstraStartupNoktalari") else 504
                        if yeni_sayi > onceki:
                            veri.setdefault("ekstraStartupNoktalari", []).append({
                                "label": datetime.now().strftime("%b %Y"),
                                "value": yeni_sayi,
                                "delta": f"+{yeni_sayi - onceki}"
                            })

                yeni_kayit = {
                    "title": baslik,
                    "summary": ozet or "Açık kaynak taramasıyla otomatik eklendi.",
                    "tag": f"{kaynak['etiket']} • {bugun}",
                    "source": yayinci or kaynak["etiket"],
                    "link": link,
                    "date": bugun
                }

                veri["yeniEklenenler"][kaynak["hedef"]].insert(0, yeni_kayit)
                mevcut_linkler.add(link)
                mevcut_basliklar.add(baslik.lower())
                yeni_sayisi += 1

        except Exception as hata:
            print(f"Kaynak okunamadı ({kaynak['etiket']}): {hata}")

    openalex_akademik_guncelle(veri)
    veri["sonGuncelleme"] = datetime.now().strftime("%d.%m.%Y %H:%M")

    with open(VERI_DOSYASI, "w", encoding="utf-8") as f:
        json.dump(veri, f, ensure_ascii=False, indent=2)

    print(f"Güncelleme tamamlandı. Eklenen yeni kayıt: {yeni_sayisi}")


if __name__ == "__main__":
    guncelle()
