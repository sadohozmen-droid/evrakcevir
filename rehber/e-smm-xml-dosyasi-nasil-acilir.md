---
title: e-SMM Görüntüleme: Serbest Meslek Makbuzu XML'i PDF Yapma
h1: e-SMM (e-Serbest Meslek Makbuzu) nasıl görüntülenir?
description: Avukat, mali müşavir ya da hekimden gelen e-serbest meslek makbuzunu görüntüleme: XML'i programsız PDF'e çevirme ve Dijital Vergi Dairesi'nde bulma adımları.
date: 2026-12-18
updated: 2026-12-18
tools: efatura, efatura-excel
---
e-SMM size PDF olarak geldiyse doğrudan açılır; XML olarak geldiyse [e-Fatura XML → PDF aracına](/e-fatura-xml-pdf-cevirme/) bırakıp okunur bir PDF'e çevirmeyi deneyebilirsiniz. Elinizde dosya yoksa adınıza düzenlenen makbuzlara Dijital Vergi Dairesi'ndeki "e-Belge Bilgilerim" menüsünden bakabilirsiniz. Aşağıda iki yolu da, XML'in açılmadığı durumları da anlatıyoruz.

## e-SMM nedir?

e-SMM, serbest meslek makbuzunun elektronik belge olarak düzenlenen hâlidir. Dayanağı 509 sıra numaralı Vergi Usul Kanunu Genel Tebliği'dir. Tebliğe göre e-SMM yeni bir belge türü değildir; kâğıt serbest meslek makbuzuyla aynı hukuki niteliği taşır. Avukat, mali müşavir, hekim, mimar ya da mühendis gibi serbest çalışan birinden hizmet aldığınızda size gelen makbuz bu belge olabilir.

Makbuz size iki biçimde ulaşabilir. Tebliğ, makbuzun müşterinin talebine göre ıslak imzalı kâğıt çıktı verilerek ya da elektronik ortamda iletilerek teslim edileceğini söyler.

## Elimdeki dosyaya göre ne yapmalıyım?

| Elinizdeki | Ne yapmalı? |
|---|---|
| PDF | Doğrudan açın, çevirmeye gerek yok |
| XML | PDF aracına bırakın, olmazsa makbuzu düzenleyenden PDF isteyin |
| ZIP | Açmadan aynı araca bırakın; içindeki XML'ler bulunur |
| Kâğıt çıktı | Çıktıyı saklayın; dosya hâli gerekiyorsa düzenleyenden isteyin |
| Hiçbiri | Dijital Vergi Dairesi'ne bakın ya da düzenleyenden yeniden isteyin |

## e-SMM XML dosyası PDF'e nasıl çevrilir?

1. [e-Fatura XML → PDF aracını](/e-fatura-xml-pdf-cevirme/) açın.
2. Makbuzun XML dosyasını ya da XML'leri içeren ZIP'i kutuya bırakın.
3. "PDF'e dönüştür" düğmesine basın.
4. PDF'i indirin; makbuz numarasını, adları ve tutarları kontrol edin.

Dönüşüm tarayıcınızda yapılır, makbuzdaki bilgiler hiçbir sunucuya gönderilmez. Telefonda da aynı adımlar geçerlidir.

Araç fatura için hazırlandığından sade şablonda bazı başlıklar faturadaki gibi görünür: sayfanın üstünde "e-Fatura", makbuzu düzenleyenin üstünde "Satıcı", sizin bilgilerinizin üstünde "Alıcı" yazar. Bu yalnızca görünümle ilgilidir; belge yine serbest meslek makbuzudur. Kuruma verilecek, özgün görünümlü bir makbuz gerekiyorsa PDF'i düzenleyenden isteyin.

## XML neden açılmıyor ya da eksik görünüyor?

Araç, e-Fatura ile aynı yapıyı (UBL) kullanan makbuz dosyalarını okur. Bu yapıda hazırladığımız örnek dosyalarla denedik; her programın ürettiği e-SMM'nin açılacağını söyleyemeyiz. Karşılaşabileceğiniz durumlar:

- **"Bu XML bir e-Fatura/e-Arşiv belgesi gibi görünmüyor" uyarısı:** Dosya farklı bir yapıda hazırlanmıştır. Örneğin kök etiketi `eArsivVeri` olan dosyaları araç açmaz. Makbuzun PDF'ini düzenleyenden isteyin.
- **Toplamlar var ama hizmet satırı yok:** Dosya `CreditNote` yapısındaysa PDF'te satırlar boş kalabilir. Bu dosyaların satırlarını [e-Fatura XML → Excel aracı](/e-fatura-xml-excel-aktarma/) okur.
- **Çift tıklayınca kod görünüyor:** Dosya bozuk değildir. Tarayıcı ya da Not Defteri ham veriyi gösterir; nedenini [e-Fatura XML dosyası nasıl açılır](/rehber/e-fatura-xml-dosyasi-nasil-acilir/) rehberinde anlattık.

## Adıma düzenlenen e-SMM'leri nerede görürüm?

Dijital Vergi Dairesi'nde (dijital.gib.gov.tr) görürsünüz. 4 Aralık 2026 tarihli duyuruya göre uygulamaya "e-Belge Bilgilerim" hizmeti eklendi; bu menüden e-Arşiv faturalar ve e-Serbest Meslek Makbuzları görüntülenebiliyor.

1. Dijital Vergi Dairesi'ne giriş yapın.
2. "e-Belge Bilgilerim" menüsünü açın.
3. Ekranda e-Serbest Meslek Makbuzları ile ilgili seçeneği bulun (duyuru, alt başlıkların adını belirtmiyor).

Duyuruda belgenin PDF olarak indirilip indirilemeyeceği ve ne kadar geriye gidilebileceği yazmıyor. Ekim 2026'daki ilk duyuruda menünün adı "e-Belge ve e-Defter Bilgilerim" olarak geçiyordu; ekranda farklı bir ad görürseniz nedeni bu olabilir. Aynı menüdeki faturalar için [e-Arşiv fatura PDF olarak nasıl indirilir](/rehber/e-arsiv-fatura-pdf-indirme/) rehberine bakın.

## Makbuzda hangi bilgiler bulunmalı?

Makbuzu açtığınızda 509 sıra numaralı tebliğin saydığı şu bilgileri kontrol edebilirsiniz:

- Düzenleyenin adı, soyadı, adresi, vergi dairesi ve vergi ya da T.C. kimlik numarası
- Müşterinin adı, soyadı ya da unvanı ve adresi; vergi mükellefiyse vergi dairesi ve numarası
- Düzenlenme tarihi, saati ve belge numarası
- Alınan paranın miktarı; varsa vergi tevkifatı (stopaj) ve KDV tutarları ayrı ayrı

Stopaj varsa ödenecek tutar, vergiler dahil toplamdan düşük görünebilir. Tutarda bir yanlışlık olduğunu düşünüyorsanız makbuzu düzenleyene ya da mali müşavirinize sorun.

## Birden çok e-SMM Excel'e aktarılabilir mi?

Evet, UBL yapısındaki XML'ler aktarılabilir. Dosyaları ya da ZIP'i [e-Fatura XML → Excel aracına](/e-fatura-xml-excel-aktarma/) bırakın; her makbuz bir satır olur. "Toplam Vergi" sütununu makbuzlarda dikkatli kullanın: stopaj da vergi toplamı içinde yazılmışsa bu sütun yalnızca KDV'yi göstermez. KDV'yi ve stopajı makbuzun kendisinden kontrol edin.

## Sık sorulan sorular

### e-SMM XML dosyası nasıl açılır?
Dosyayı [e-Fatura XML → PDF aracına](/e-fatura-xml-pdf-cevirme/) bırakıp PDF'e çevirerek açabilirsiniz. Makbuz e-Fatura ile aynı yapıda (UBL) hazırlanmadıysa araç uyarı verir; bu durumda PDF'i düzenleyenden isteyin.

### e-SMM'yi e-Devlet şifresi olmadan görebilir miyim?
Evet, makbuzun PDF ya da XML dosyası elinizdeyse hiçbir yere giriş yapmadan açabilirsiniz. Dijital Vergi Dairesi'ndeki listeye bakmak için ise sisteme giriş yapmanız gerekir.

### Serbest meslek makbuzum gelmedi, nereden alabilirim?
Önce makbuzu düzenleyen kişiden yeniden göndermesini isteyin. Makbuzun düzenlenip düzenlenmediğini görmek için Dijital Vergi Dairesi'ndeki "e-Belge Bilgilerim" menüsüne de bakabilirsiniz.

### PDF'e çevirdiğim e-SMM resmî belge yerine geçer mi?
Hayır, bu PDF okumak ve paylaşmak için bir görüntüdür. Makbuz size elektronik olarak iletildiyse gelen dosyayı, kâğıt verildiyse ıslak imzalı çıktıyı saklayın.

### Evrakçevir makbuzun imzasını doğrular mı?
Hayır, araç makbuzu yalnızca okunur hâle getirir. Elektronik imzanın geçerliliğini ya da makbuzun gerçekten düzenlendiğini kontrol etmez.

### Evrakçevir ile e-SMM düzenlenebilir mi?
Hayır, Evrakçevir makbuz düzenlemez; yalnızca elinizdeki XML dosyasını PDF'e ya da Excel'e çevirir.
