# yapay-zeka-ozeti
Yapay zeka ile ilgili gelişmelerin özetlendiği bir panel
# 2026 Türkiye ve Küresel Yapay Zeka Ekosistemi Gösterge Paneli

2026 yılı itibarıyla Türkiye'deki ve dünyadaki yapay zeka gelişmelerini, araştırma raporlarını, düzenleyici çerçeveleri, kamu/belediye projelerini ve sektörel vaka analizlerini tek bir arayüzde derleyen, otomatik güncellenen interaktif gösterge panelidir.

**Canlı Gösterge Paneli:** [https://gulnurs1.github.io/depo-adinizyapay-zeka-ozeti/](https://gulnurs1.github.io/yapay-zeka-ozeti/)

---

## Portalın Kapsamı ve Sekme Yapısı

Gösterge paneli, gelişmeleri kolayca filtreleyip inceleyebilmeniz için **7 ana sekme** altında yapılandırılmıştır:

1. **Raporlar:** Ulusal ve uluslararası yapay zeka strateji belgeleri, pazar analizleri ve akademik yayın özetleri.
2. **Etkinlikler:** 2026 yılındaki konferanslar, zirveler, hackathonlar ve sektörel buluşmalar.
3. **Ekosistem:** Yerli girişimler (startuplar), Ar-Ge merkezleri, akademik programlar ve yatırım hareketleri.
4. **Kamu Politikaları:** Yasal düzenlemeler, mevzuat taslakları, etik kurallar ve yerel yönetim (belediye) yapay zeka uygulamaları.
5. **Vaka Analizleri (Case Studies):** Farklı sektörlerde hayata geçirilmiş somut yapay zeka uygulama örnekleri ve ölçülebilir sonuçları.
6. **Küresel Katmanlar:** Küresel yapay zeka yönetişimi, uluslararası standartlar ve dünya genelindeki temel teknolojik kırılmalar.
7. **Makaleler:** Derinlemesine teknik değerlendirmeler, köşe yazıları ve uzman görüşleri.

---

## Teknik Mimari ve Otomasyon

Bu proje, harici bir sunucu maliyetine ihtiyaç duymadan tamamen GitHub altyapısı üzerinde otonom olarak çalışacak şekilde tasarlanmıştır:

* **Arayüz (Frontend):** HTML5, CSS3 ve JavaScript (`index.html`) ile geliştirilmiş, tarayıcı üzerinde hızlı çalışan duyarlı (responsive) web arayüzü.
* **Veri Toplama (Scraper):** Python (`guncelle.py`) kullanılarak haber akışları (RSS), açık akademik veri tabanları ve küresel yapay zeka bültenlerinden konu bazlı veri derleme.
* **Zamanlanmış İş Akışı (CI/CD):** `.github/workflows/otomatik_guncelle.yml` üzerinden çalışan GitHub Actions otomasyonu ile verilerin periyodik olarak güncellenip depoya işlenmesi.
* **Yayınlama (Hosting):** GitHub Pages üzerinden doğrudan `main` dalından sunulan canlı web yayını.

---

## Dosya Yapısı

* `index.html` — Gösterge panelinin ana arayüzü ve görselleştirme kodları.
* `guncelle.py` — Kaynaklardan güncel verileri çekip işleyen Python betiği.
* `.github/workflows/otomatik_guncelle.yml` — Otomatik güncelleme görevini tetikleyen GitHub Actions iş akışı.

---

## Kaynakça ve Lisans

Bu panelde derlenen içerikler kamuya açık haber akışları, akademik dizinler ve kurumsal yayınlardan otomatik olarak derlenmektedir; içeriklerin telif hakları ilgili kaynak kurum ve yazarlara aittir. Proje kodları açık kaynak olarak paylaşılmıştır.
