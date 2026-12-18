---
title: e-Arşiv Fatura PDF İndirme: XML ve ZIP'i PDF Yapma
h1: e-Arşiv fatura PDF olarak nasıl indirilir?
description: e-Arşiv faturanın PDF'ini e-postadan, alışveriş sitesinden ya da satıcıdan alma yolları; elinizde XML veya ZIP varsa programsız PDF'e çevirme adımları.
date: 2026-12-07
updated: 2026-12-18
tools: efatura, efatura-excel, birlestir
---
e-Arşiv faturanın PDF'ini, faturanın size ulaştığı yerden indirirsiniz: e-postadaki ekten ya da bağlantıdan, alışveriş yaptığınız sitenin sipariş sayfasından ya da doğrudan satıcıdan. Elinize PDF yerine XML ya da ZIP dosyası geçtiyse onu [e-Fatura XML → PDF aracıyla](/e-fatura-xml-pdf-cevirme/) programsız PDF'e çevirebilirsiniz. Aşağıda her durumu adım adım anlatıyoruz.

## e-Arşiv fatura nedir, PDF'i neden ayrı bir dosya?

e-Arşiv fatura, alıcısı e-Fatura sistemine kayıtlı olmayan kişi ve firmalara düzenlenen elektronik faturadır. Bir mağazadan ya da internetten alışveriş yapan biri olarak size gelen faturaların çoğu bu türdendir.

Elektronik faturanın asıl kaydı bir XML dosyasıdır; fatura bilgileri bu dosyada düz metin olarak durur. PDF ise faturanın okunur, yazdırılabilir bir görüntüsüdür. Satıcı size faturayı PDF olarak, XML olarak, ikisini birden ya da bunları içeren bir ZIP olarak gönderebilir. "PDF'i indiremiyorum" sorununun çoğu, elinizdeki dosyanın aslında XML ya da ZIP olmasından kaynaklanır.

## e-Arşiv faturamı nereden indirebilirim?

Faturanın nereden geldiğine göre bakmanız gereken yer değişir:

| Fatura size nasıl ulaştı? | Nereye bakmalı? | Ne yapmalı? |
|---|---|---|
| E-postayla | E-postanın ekleri ya da içindeki fatura bağlantısı | Ek PDF ise indirin; XML ya da ZIP ise PDF'e çevirin |
| İnternetten alışverişte | Sitedeki hesabınızda sipariş ayrıntıları | Fatura bağlantısı yoksa satıcıdan isteyin |
| Mağazada alışverişte | Alışveriş sırasında verdiğiniz e-posta adresi | Gelmediyse satıcıdan e-postayla göndermesini isteyin |
| Hiçbir yerde bulamıyorsanız | Faturayı düzenleyen firma | Firmanın müşteri hizmetlerinden faturanın kopyasını isteyin |

Faturayı yalnızca düzenleyen firma yeniden gönderebilir. Evrakçevir dahil hiçbir dönüştürme aracı, elinizde olmayan bir faturayı bulup getiremez.

## XML ya da ZIP olarak inen e-Arşiv fatura PDF'e nasıl çevrilir?

E-postadaki ek `.xml` uzantılıysa ya da indirdiğiniz dosya bir `.zip` ise şu adımları izleyin:

1. [e-Fatura XML → PDF aracını](/e-fatura-xml-pdf-cevirme/) açın.
2. XML dosyasını ya da faturaları içeren ZIP'i kutuya bırakın. ZIP'i önceden açmanız gerekmez; araç içindeki XML faturaları kendisi bulur.
3. Görünüm olarak "Faturanın kendi tasarımı"nı seçili bırakın.
4. "PDF'e dönüştür" düğmesine basın ve PDF'i indirin. Birden çok fatura varsa hepsini tek ZIP olarak indirebilirsiniz.

Tarayıcınız XSLT'yi destekliyorsa araç, XML'in içine gömülü fatura tasarımını uygular ve fatura satıcının hazırladığı düzende görünür. Tasarım yoksa ya da tarayıcı desteklemiyorsa (güncel Chrome, 158 ve sonrası) satıcı, alıcı, kalemler, KDV ve toplamları gösteren sade bir şablon kullanılır. Dönüşüm tarayıcınızda yapılır, fatura bilgileri hiçbir sunucuya gönderilmez. XML dosyasının yapısını merak ediyorsanız [e-Fatura XML dosyası nasıl açılır](/rehber/e-fatura-xml-dosyasi-nasil-acilir/) rehberine bakın.

## Adıma düzenlenen e-Arşiv faturaları nereden görebilirim?

Dijital Vergi Dairesi'nde (dijital.gib.gov.tr) görebilirsiniz. 4 Aralık 2026 tarihli duyuruya göre uygulamaya "e-Belge Bilgilerim" hizmeti eklendi: giriş yaptıktan sonra bu menüden e-Arşiv faturalar ve e-Serbest Meslek Makbuzları görüntülenebiliyor. Duyuruda PDF indirme seçeneğinden ya da tarih sınırından söz edilmiyor. Avukat, mali müşavir gibi serbest çalışanlardan gelen makbuzlar için [e-SMM nasıl görüntülenir](/rehber/e-smm-xml-dosyasi-nasil-acilir/) rehberine bakın.

Gelir İdaresi Başkanlığı'nın (GİB) daha önce yayımladığı İnteraktif Vergi Dairesi kullanıcı kılavuzunda da "Bilgilerim" başlığı altında "E-Arşiv Faturalarım" adlı bir bölüm anlatılır. Kılavuza göre bu bölüm, adınıza düzenlenen e-Arşiv faturaların listelendiği alandır:

- Başlangıç ve bitiş tarihi seçerek sorgulama yaparsınız; seçilen aralık bir aydan uzun olmamalıdır.
- Listede düzenleyenin vergi kimlik numarası, fatura numarası, düzenleme tarihi ve saati, ödenecek tutar, vergiler toplamı, para birimi, tesisat numarası ve gönderim şekli görünür.
- Düzenleyenin vergi kimlik numarasına tıklayınca firmanın unvanını görebilirsiniz.

Kılavuzda bu listeden faturanın PDF'ini indirme seçeneği anlatılmıyor. Yani kılavuzdaki ekran, size hangi firmanın ne zaman fatura düzenlediğini görmenize yarar; faturanın kendisini almak için o firmaya başvurmanız gerekir. Ekran adları ve menüler zamanla değişebileceği için güncel hâlini Dijital Vergi Dairesi'nde kontrol edin.

## Faturayı ben düzenlediysem PDF'ini nasıl alırım?

Faturayı hangi programla ya da portalla düzenlediyseniz, PDF'i de onun düzenlenen belgeler listesinden alırsınız. Bu ekranların adı ve indirme seçenekleri programdan programa değişir; ayrıntı için kullandığınız sistemin kılavuzuna bakın. İndirdiğiniz dosya PDF değil de XML ya da ZIP ise yukarıdaki adımlarla PDF'e çevirebilirsiniz.

## PDF'i aldıktan sonra ne yapabilirim?

- **Birden çok faturayı tek dosyada toplamak:** [PDF birleştirme aracı](/pdf-birlestirme/) ile ay içindeki fatura PDF'lerini tek PDF yapın.
- **Faturaları tablo hâlinde görmek:** XML'leri [e-Fatura XML → Excel aracına](/e-fatura-xml-excel-aktarma/) bırakın; fatura başına bir satır ve kalemler ayrı sayfada listelenir. Bu araç PDF okumaz, XML ister.
- **Bir başvuruya yüklemek:** Dosya boyutu sınırı varsa [PDF küçültme aracıyla](/pdf-kucultme/) boyutu düşürün.

## Nelere dikkat etmeli?

- **XML dosyasını silmeyin.** PDF okumak ve yazdırmak içindir; faturanın asıl kaydı XML dosyasıdır.
- **İmza kontrol edilmez.** Elektronik faturalar elektronik olarak imzalanır. Evrakçevir faturayı okunur hâle getirir ama imzanın geçerliliğini doğrulamaz.
- **Tanımadığınız "faturanız ekte" e-postalarına dikkat edin.** Alışveriş yapmadığınız bir firmadan gelen fatura e-postasındaki bağlantıya tıklamayın, ekini açmayın; firmanın resmî kanallarından kontrol edin.

## Sık sorulan sorular

### e-Arşiv fatura PDF olarak nasıl indirilir?
Faturanın geldiği e-postanın ekinden, fatura bağlantısından ya da alışveriş sitesindeki sipariş ayrıntılarından indirilir. Elinizde yalnızca XML ya da ZIP varsa [e-Fatura XML → PDF aracıyla](/e-fatura-xml-pdf-cevirme/) programsız PDF'e çevirebilirsiniz.

### GİB'den e-Arşiv faturamın PDF'ini indirebilir miyim?
Faturalarınızı Dijital Vergi Dairesi'ndeki "e-Belge Bilgilerim" menüsünden görüntüleyebilirsiniz, ancak duyuruda PDF indirme seçeneği belirtilmiyor. Ekranda indirme seçeneği yoksa faturanın PDF'ini düzenleyen firmadan isteyin.

### e-Arşiv fatura XML dosyası nasıl açılır?
XML dosyasını [e-Fatura XML → PDF aracına](/e-fatura-xml-pdf-cevirme/) bırakıp PDF'e çevirerek açabilirsiniz. Çift tıkladığınızda kod görünmesi dosyanın bozuk olduğu anlamına gelmez; tarayıcı faturanın tasarımını uygulamadığı için ham veriyi gösterir.

### Birden fazla e-Arşiv faturayı toplu PDF yapabilir miyim?
Evet. Birden çok XML dosyasını aynı anda seçebilir ya da hepsini içeren ZIP'i bırakabilirsiniz. Sonuçları tek tek ya da tek ZIP olarak indirirsiniz; tek bir PDF'te toplamak için [PDF birleştirme aracını](/pdf-birlestirme/) kullanın. Adımlar [toplu e-Fatura XML'i PDF'e çevirme](/rehber/toplu-e-fatura-xml-pdf/) rehberinde.

### e-Arşiv faturam e-postama gelmedi, ne yapmalıyım?
Önce gereksiz (spam) klasörünü ve alışverişte verdiğiniz e-posta adresini kontrol edin. Yine bulamazsanız faturayı düzenleyen firmadan yeniden göndermesini isteyin; faturayı yalnızca o firma yeniden iletebilir.

### e-Arşiv fatura PDF'i telefonda nasıl indirilir?
E-postadaki PDF ekine dokunup kaydetmeniz yeterlidir. Ek XML ya da ZIP ise telefonun tarayıcısında [e-Fatura XML → PDF aracını](/e-fatura-xml-pdf-cevirme/) açın, dosyayı "Dosyalar" uygulamasından seçin ve oluşan PDF'i indirin.

### PDF'e çevirdiğim e-Arşiv fatura geçerli mi?
PDF, faturanın okunur bir görüntüsüdür; asıl kayıt XML dosyasıdır. Okumak, yazdırmak ve paylaşmak için PDF yeterlidir, ama XML dosyasını saklayın.
