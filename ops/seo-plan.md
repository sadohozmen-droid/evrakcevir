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

### 12 Aralık 2026 eklemeleri (`raporlar/rakip-2026-12-12.md`)
12. **(Yapıldı, 19 Aralık) UDF araçlarına UYAP ZIP'ini doğrudan kabul etme**: kazimceylan.av.tr (udf pdf çevirmede 1. sırada) UYAP'tan inen .zip'i alıp içindeki (alt klasörler dahil) .udf'leri çeviriyor. Bizim /udf-pdf-cevirme/ ve /udf-word-cevirme/ yalnız `.udf` kabul ediyor (`base.js` `fileList("udf-pdf", { accept: /\.udf$/i })`); JSZip zaten yüklü. "UDF zip olarak iniyor" sorununu rehber yerine araç içinde çözer. Küçük JS değişikliği; `test_v2.py` ile.
13. **e-Fatura Excel aktarmada "İndirilecek KDV listesi" biçimi**: belgegor.com toplu XML/ZIP'ten KDV iadesi için hazır .xlsx veriyor ve "Excel'e aktarma" sorgusunda yeni. Bizim Excel aktarma zaten matrah/KDV/VKN çıkarıyor; ek sekme olarak eklenebilir. Liste sütunları GİB'in güncel duyurusundan (2024'te değiştiği arama sonuçlarında görülüyor) doğrulanmadan yapılmamalı; "GİB'e doğrudan yüklenir" vaadi yazılmamalı.
14. **e-Defter berat / XBRL GL görüntüleyici**: belgegor.com, vergimerkezi.com.tr ve musavirlerkulubu.com.tr'de tarayıcı araçları var; mali müşavir kitlesi e-Fatura araçlarımızla aynı. XML okuyucu altyapımız üzerine kurulabilir. Talep hacmi henüz ölçülmedi; önce Search Console'da "e-defter" sorgusu görülürse.
15. **EYP aracında üstveri kartı ve paket bütünlük (özet) tablosu**: imzala.org EYP görüntüleyicisi sayı, tarih, konu, gönderen, dağıtım ve imzacıları (TCKN maskeli) kart olarak, her bileşenin özet değerini yeniden hesaplayıp "eşleşti / eşleşmedi" olarak gösteriyor; şifreli pakette açık uyarı veriyor. Özet karşılaştırması imza doğrulaması değildir; eklenirse "imza geçerliliği doğrulanmaz" sınırı aynen korunmalı.

### 16 Aralık 2026 eklemesi (öncelikli düzeltme, sahibin kararı)
16. **e-Fatura aracında XSLT desteğini geri getirme**: Chrome 158 (17 Kasım 2026) `XSLTProcessor`'ı kaldırdı (developer.chrome.com/docs/web-platform/deprecating-xslt); araç Chrome'da artık faturanın kendi tasarımını uygulayamıyor, sade şablona düşüyor (Chrome 158 ile denendi). Metinler buna göre düzeltildi. Çözüm adayı: `xslt-polyfill` (npm, BSD-3-Clause, WASM), yalnız /e-fatura-xml-pdf-cevirme/ sayfasında ve yalnız tarayıcı desteği yoksa yüklenerek. Gerçek faturalarla ve `test_v2.py` ile denenmeli.

### 18 Aralık 2026 eklemesi (4. fikrin testi, sahibin kararı)
17. **e-Fatura aracında e-SMM düzeltmeleri**: örnek dosyalarla denendi (Chrome 158). UBL `Invoice` köklü e-SMM açılıyor ama başlık "e-Fatura", taraflar "Satıcı/Alıcı" yazıyor; `CreditNote` köklü dosyada PDF'te satırlar boş (`plainInvoiceHtml` `CreditNoteLine`/`CreditedQuantity` okumuyor, Excel aracı okuyor); `eArsivVeri` kökü reddediliyor. Excel'de "Toplam Vergi" stopajı da topluyor. Küçük JS değişikliği; mümkünse gerçek bir e-SMM ile ve `test_v2.py` ile.

### 19 Aralık 2026 eklemeleri (`raporlar/rakip-2026-12-19.md`)
18. **Gömülebilir UDF / EYP açıcı** (başka sitelere konacak küçük pencere + kopyalanabilir kod): udf.657.com.tr gömme kodu ve WordPress eklentisi sunuyor. Hukuk bürosu ve kurum sitelerinden doğal bağlantı getirebilir; en büyük eksiğimiz olan dış bağlantıya yönelik tek araç fikri. Dosya yine ziyaretçinin tarayıcısında işlenmeli; takip kodu eklenmemeli.
19. **EYP aracında eksik ek uyarısı**: v-imza.com "üst yazı var, ekler görünmüyor" sorununu ayrı işliyor. Paketin üstverisinde adı geçen ama paket içinde bulunmayan (fiziksel ya da harici) ekler listelenebilir. Önce örnek paketlerde üstverinin bunu içerip içermediği test edilmeli; fikir 15 ile birlikte yapılabilir.

Öncelik notu: 5. fikir (tarayıcıda UDF düzenleyici) öne alınabilir; bu hafta dört tarayıcı editörü görüldü (udf.657.com.tr, udf.web.tr, uyapudf.com, e-udf.com; son ikisi yalnız arama sonucunda). 16. fikir (Chrome'da XSLT) hâlâ en acil araç düzeltmesi: Chrome 158 sorununu anlatan Türkçe sonuç görünmüyor, araç düzelirse bu boşluk doğrudan karşılanır.

### 26 Aralık 2026 eklemeleri (`raporlar/rakip-2026-12-26.md`)
20. **e-Fatura Excel aktarmada KDV oranı sütunları, tevkifat, toplam kontrolü ve çift kayıt atlama**: entegrefatura.com (yeni, Excel sorgusunda ilk sayfada) %1/%10/%20 KDV'yi ayrı sütunlara bölüyor, tevkifatı ayrı gösteriyor, matrah+KDV=ödenecek tutarlılığını kontrol edip uyuşmayanı işaretliyor, aynı ETTN'li faturayı bir kez yazıyor. Bizim aracımız (`extra.js` `invoiceRows`) tek "Toplam Vergi" sütunu veriyor (stopajı da topluyor, bkz. 17); ETTN zaten okunuyor. Mali müşavirin KDV beyannamesi hazırlığında doğrudan işe yarar; fikir 13 (İndirilecek KDV listesi) ve 17 ile birlikte yapılabilir. Küçük-orta JS değişikliği; `test_v2.py` ile, gerçek tevkifatlı faturayla denenmeli.

Öncelik notu: 8. fikir (TIFF → PDF) için ikinci rakip görüldü: hukukos.com UDF dönüştürücüsü TIFF'i de kabul ediyor (OCR'lı). Biz OCR vaat etmeden yalnız TIFF → PDF yapabiliriz; Search Console'da "tif" sorgusu beklenmeden öne alınabilir.
