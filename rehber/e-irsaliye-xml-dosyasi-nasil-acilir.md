---
title: e-İrsaliye XML Dosyası Nasıl Açılır? Programsız PDF
h1: e-İrsaliye XML dosyası nasıl açılır?
description: Size gelen e-İrsaliye XML dosyasını program kurmadan okunur PDF'e çevirip açmanın yolu: belgede ne görünür, neden kod çıkar, ZIP ve toplu açma, sık hatalar.
date: 2026-12-30
updated: 2026-12-30
tools: efatura
---
e-İrsaliye XML dosyasını açmanın en kolay yolu, dosyayı okunur bir PDF'e çevirmektir. Dosyayı [e-Fatura XML → PDF aracına](/e-fatura-xml-pdf-cevirme/) bırakırsınız; araç irsaliyeyi tanır ve belge numarası, tarih, gönderen, alıcı ve sevk edilen malların listesini gösteren bir PDF hazırlar. Program kurmanız ya da üye olmanız gerekmez, dosya bilgisayarınızdan çıkmaz.

## e-İrsaliye XML dosyası nedir?

e-İrsaliye, sevk irsaliyesinin elektronik belge olarak düzenlenen hâlidir. Dosyası, e-Fatura gibi UBL yapısında bir XML'dir; fark, dosyanın en dış etiketinde görülür. Faturada bu etiket `Invoice`, irsaliyede `DespatchAdvice` olur. Dosyayı Not Defteri ile açtığınızda ilk satırlarda bu adı görürseniz elinizdeki belge bir irsaliyedir.

XML, bilgisayarların okuması için hazırlanmış bir veri dosyasıdır. Belgenin bilgileri içinde eksiksiz durur, ama insan gözüyle okunacak bir düzende değildir. Bu yüzden XML'i okumak için önce bir görünüme dönüştürmek gerekir.

## Çift tıklayınca neden kod görünüyor?

Tarayıcı ya da Not Defteri XML'i olduğu gibi, etiketleriyle gösterir. Dosya bozuk değildir. Bazı irsaliyelerin içinde, belgenin nasıl görüneceğini anlatan gömülü bir tasarım (XSLT) dosyası bulunur. Eski tarayıcılar bu tasarımı uygulayabiliyordu; güncel Chrome 158 sürümüyle bu desteği kaldırdı. Bugün Chrome'da açılan bir XML çoğu zaman yalnızca kod olarak görünür.

## e-İrsaliye XML dosyası nasıl açılır? (Adım adım)

1. [e-Fatura XML → PDF aracını](/e-fatura-xml-pdf-cevirme/) açın. Araç e-Fatura, e-Arşiv ve e-İrsaliye XML'lerini aynı kutuda kabul eder.
2. İrsaliye XML dosyasını kutuya sürükleyin ya da "seçin" diyerek bulun. Birden fazla irsaliyeyi aynı anda seçebilir, irsaliyeleri içeren ZIP dosyasını olduğu gibi bırakabilirsiniz.
3. Görünümü seçin. "Faturanın kendi tasarımı" seçiliyse ve hem irsaliyede gömülü tasarım hem tarayıcınızda destek varsa belge kendi düzeniyle çıkar; yoksa araç sade bir şablon kullanır.
4. "PDF'e dönüştür" düğmesine basın. Önizlemeye bakın, ardından PDF'i indirin. Çok sayıda irsaliyeyi tek ZIP olarak indirebilirsiniz.

Ana sayfadaki dosya kutusuna XML bıraktığınızda da size seçenekler sunulur; irsaliye için "e-Fatura XML → PDF" seçeneğini seçin.

Aynı işlem telefonda da çalışır: sayfayı telefonun tarayıcısında açın, dosyayı Dosyalar uygulamasından seçin.

## PDF'te neler görünür, neler görünmez?

Sade şablonda irsaliyenin şu bilgileri yer alır:

| Bölüm | Ne görünür? |
|---|---|
| Başlık | "e-İrsaliye" yazısı, senaryo ve irsaliye tipi (örneğin "SEVK") |
| Belge bilgileri | İrsaliye numarası, düzenlenme tarihi ve saati, ETTN |
| Taraflar | Gönderen ve alıcının adı, adresi, vergi dairesi ve kimlik numaraları (VKN/TCKN) |
| Kalemler | Malın adı ve sevk edilen miktar, birim koduyla |
| Notlar | İrsaliyeye yazılmış açıklamalar |

Dikkat etmeniz gereken birkaç nokta:

- **Taraf kutularının adı:** Şablon fatura ile ortak olduğu için gönderen "Satıcı", alıcı "Alıcı" kutusunda görünür.
- **Fiyat sütunları boş kalır:** İrsaliyede genellikle fiyat bulunmaz; birim fiyat, KDV ve tutar sütunları boş görünür. Bu normaldir.
- **Birim kodları:** Miktarın yanında "C62" (adet) ya da "KGM" (kilogram) gibi uluslararası birim kodları yazar; araç bunları Türkçeye çevirmez.
- **Taşıma bilgileri:** Şoför adı, araç ve dorse plakası gibi sevkiyat bilgileri sade şablonda yer almaz. Bu bilgilere ihtiyacınız varsa belgeyi kendi tasarımıyla görüntüleyin ya da irsaliyeyi düzenleyen firmadan PDF isteyin.
- **Logo ve karekod:** Sade şablonda bulunmaz; bunlar yalnızca belgenin kendi tasarımıyla gelir.

## Birden fazla irsaliyeyi nasıl açarım?

Muhasebe ya da depo çalışanları irsaliyeleri çoğu zaman ZIP içinde topluca alır. ZIP'i açmadan araca bırakabilirsiniz; araç içindeki XML'leri bulur ve her biri için ayrı PDF hazırlar. Hepsini tek PDF'te toplamak ve yazdırmak için [toplu e-Fatura XML'i PDF'e çevirme](/rehber/toplu-e-fatura-xml-pdf/) rehberindeki adımlar irsaliyeler için de aynıdır. Hazırladığınız PDF'leri tek dosyada birleştirmek isterseniz [PDF birleştirme aracını](/pdf-birlestirme/) kullanabilirsiniz.

## e-İrsaliye Excel'e aktarılır mı?

Hayır, bugün aktarılmaz. [e-Fatura XML → Excel aracı](/e-fatura-xml-excel-aktarma/) yalnızca fatura (`Invoice`) ve iade/alacak (`CreditNote`) belgelerini okur; irsaliye bıraktığınızda "okunabilen fatura bulunamadı" uyarısı verir. İrsaliyedeki kalemleri listelemek için PDF'e çevirip okuyabilir ya da kullandığınız e-belge programının dışa aktarma özelliğine bakabilirsiniz.

## Nelere dikkat edilmeli?

- **Asıl kayıt XML'dir.** PDF okumak, yazdırmak ve paylaşmak içindir. XML dosyasını silmeyin, arşivinizde saklayın.
- **PDF imzayı doğrulamaz.** Araç belgeyi görüntüler; e-imzanın ya da mali mührün geçerliliğini kontrol etmez. Bu konuda [e-imza doğrulama](/rehber/e-imza-dogrulama/) rehberine bakabilirsiniz.
- **Fatura ile karıştırmayın.** İrsaliye malın sevkini gösterir; ödeme tutarını faturada bulursunuz. Fatura XML'iniz varsa aynı araçla açabilirsiniz; ayrıntılar [e-Fatura XML dosyası nasıl açılır](/rehber/e-fatura-xml-dosyasi-nasil-acilir/) rehberinde.
- **Dosya sunucuya gitmez.** Dönüşüm tarayıcınızda yapılır; gönderen, alıcı ve mal bilgileri hiçbir yere yüklenmez.

## Sık sorulan sorular

### e-İrsaliye XML dosyası hangi programla açılır?
e-İrsaliye XML dosyasını açmak için program kurmanız gerekmez. Dosyayı [e-Fatura XML → PDF aracına](/e-fatura-xml-pdf-cevirme/) bırakıp PDF'e çevirdiğinizde her cihazda açabilirsiniz. İrsaliyeyi düzenleyen firmanın kullandığı e-belge programı da belgeyi kendi tasarımıyla gösterebilir.

### e-İrsaliye XML'i PDF'e nasıl çevrilir?
XML dosyasını araca bırakıp "PDF'e dönüştür" düğmesine basmanız yeterlidir. Araç belgenin irsaliye olduğunu tanır ve başlığa "e-İrsaliye" yazar. ZIP içindeki birden fazla irsaliye tek seferde çevrilir.

### e-İrsaliye telefonda nasıl açılır?
Telefonun tarayıcısında [e-Fatura XML → PDF aracını](/e-fatura-xml-pdf-cevirme/) açıp dosyayı seçmeniz yeterlidir. Çıkan PDF'i telefonun PDF görüntüleyicisinde okuyabilir, paylaşabilir ya da yazdırabilirsiniz.

### PDF'te şoför ve plaka bilgisi neden yok?
Sade şablon yalnızca belge bilgilerini, tarafları, kalemleri ve notları gösterir; taşıma bilgilerini göstermez. Bu bilgiler XML'in içinde durur. Belgenin kendi tasarımı uygulanabilirse orada görünebilir; uygulanamıyorsa irsaliyeyi düzenleyen firmadan PDF isteyin.

### Neden "Faturada gömülü tasarım yok" uyarısı çıkıyor?
Bu uyarı, irsaliyenin içinde tasarım dosyası bulunmadığı anlamına gelir. Araç bu durumda sade şablonu kullanır; belgenin bilgileri eksiksiz okunur. Uyarıdaki "fatura" sözü irsaliyeler için de kullanılır, dosyanızda bir sorun yoktur.

### PDF'e çevrilen e-İrsaliye asıl belgenin yerine geçer mi?
Hayır. Asıl kayıt XML dosyasıdır; PDF yalnızca okumak ve paylaşmak için bir görünümdür. Resmî bir işlemde hangi biçimin istendiğini işlemi yürüten kurumdan ya da mali müşavirinizden öğrenin.
