# SEO planı: ilk 3 ay (16 Kasım 2026 – 15 Şubat 2027)

Hedef: organik trafiği artırmak. Ölçüt: Google Search Console tıklama, gösterim, ortalama sıra, dizine eklenen sayfa sayısı.

## Ay 1: Temel
- Search Console'da tüm sayfaların dizine eklenmesi (site haritası gönderildi).
- Haftada 3 rehber: dosya açma / çevirme niyetli aramalar (öncelik sırası `anahtar-kelimeler.md`).
- Teknik denetim haftada 1.

## Ay 2: Genişleme
- Haftada 3 rehber + gösterim alan ama tıklanmayan sayfalarda başlık/açıklama iyileştirme.
- Dilekçe örnekleri kümesi: en çok aranan dilekçe türleri için ayrı sayfalar (doğrulanmış, genel bilgi).
- Muhasebe kümesi: e-Fatura / e-Arşiv rehberleri.

## Ay 3: Otorite
- En iyi performans gösteren rehberleri güncelle ve derinleştir.
- Bağlantı kazanımı fikirleri (forum, sözlük, meslek grupları) raporda öneri olarak sunulur; hesap açma ya da paylaşım sahibinin onayı olmadan yapılmaz.
- 3. ayın sonunda trafik raporu ve gelir modeli önerisi.

## Araç fikirleri
Rakip analizinden (21 Kasım 2026, `raporlar/rakip-2026-11-21.md`). Geliştirme kararı sahibinde.
1. **"Hangi dosyalar açılır / açılmaz" bölümü** (araç değil, tüm araç sayfalarına küçük ek): mukellefportal.com bunu açıkça listeliyor; beklentiyi yönetir, "neden açılmadı" sorgularını karşılar.
2. **UDF karşılaştırma** (iki UDF sürümü arasındaki metin farkını gösterme): imer.av.tr'de var. Avukatların taslak/son hâl kontrolü için; mevcut UDF okuyucu kodu üzerine kurulabilir.
3. **Kişisel veri karartma (PDF/UDF'de T.C. kimlik no, telefon vb.)**: imer.av.tr'de "kişisel veri maskeleme" aracı var. Tarayıcıda çalışan, dosya yüklemeyen yaklaşımımızla doğal uyum; mahkemeye/kuruma belge sunanlar için.
4. **e-SMM / e-Müstahsil XML desteği**: mukellefportal e-SMM'yi ayrı sayfayla hedefliyor. Önce mevcut e-Fatura aracının bu XML'leri doğru gösterip göstermediği test edilmeli; gösteriyorsa ayrı niyet sayfası yeter.
5. **Tarayıcıda UDF düzenleyici** (aç, metni değiştir, UDF olarak kaydet): imer.av.tr ve udf.net.tr'de var. Word→UDF zinciri zaten var; daha büyük iş, en sona.

### 28 Kasım 2026 eklemeleri (`raporlar/rakip-2026-11-28.md`)
6. **UDF birleştirme** (birden çok UDF'yi tek UDF ya da tek PDF yapma): imer.av.tr hub'ında "Yeni" etiketiyle eklenmiş. Mevcut UDF okuyucu + PDF birleştirme kodu üzerine kurulabilir; dava dosyası evraklarını tek belgede toplamak isteyenler için.
7. **Resim (JPG/PNG) → UDF**: imer.av.tr'de yeni. Fotoğrafı çekilmiş belgeyi UYAP'a uygun biçime sokma ihtiyacı; Word→UDF zincirindeki UDF yazıcı kullanılabilir. OCR vaadi olmadan, yalnız görsel gömme.
8. **TIF/TIFF → PDF**: imer.av.tr UDF kümesinde listeliyor. Tarayıcı çıktıları ve bazı kurum belgeleri TIFF olabiliyor; tarayıcıda çalışan basit bir çevirici, PDF birleştirme aracına da girdi olur. Talep hacmi henüz ölçülmedi; önce Search Console'da "tif" sorgusu görülürse.

### 5 Aralık 2026 eklemeleri (`raporlar/rakip-2026-12-05.md`)
9. **PDF küçültmede "1 MB = 1.000.000 bayt" güvenliği (küçük düzeltme önerisi)**: aracımız hedefi 1 MB = 1.048.576 bayt × 0,985 ≈ 1.032.800 bayt olarak hesaplıyor (`base.js` `cz` hedefi). Sınırı 1.000.000 bayt sayan bir başvuru sistemi "1 MB altı" çıktımızı reddedebilir. oneclickconvert.app sınırı açıkça 1.000.000 bayt sayıp bir KB altını hedefliyor. Öneri: hedefi `MB × 1.000.000 × 0,985` yapmak (her iki sayımda da sınırın altında kalır). JS değişikliği olduğu için `test_v2.py` ile birlikte sahibin onayıyla yapılmalı.
10. **PDF küçültmede "parçalara böl" seçeneği**: hedefe tek dosyada inilemezse PDF'i hedef boyutun altındaki parçalara bölmek (oneclickconvert'te var; çok sayfalı taramalar için). Mevcut sayfa ayırma kodu kullanılabilir; araç şu an yalnız "en küçük sonuç + öneri" veriyor.
11. **UDF üstveri / kişisel veri temizleme** (3. fikirle birleştirilebilir): smarthukuk UDF rehberi UDF'de değişiklik izi ve üstveri kalabileceğini SSS'de işliyor. Tarayıcıda UDF'yi açıp gövde dışı alanları temizleyerek yeniden kaydetmek; önce gerçek UDF örneklerinde hangi üstverinin bulunduğu test edilmeli, test edilmeden vaat yazılmamalı.
