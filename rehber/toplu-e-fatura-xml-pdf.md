---
title: Toplu e-Fatura XML'i PDF'e Çevirme: ZIP'ten Tek PDF'e
h1: Toplu e-Fatura XML dosyaları PDF'e nasıl çevrilir?
description: Yüzlerce e-Fatura ve e-Arşiv XML dosyasını ya da ZIP'i tek seferde PDF'e çevirin, hepsini tek PDF'te birleştirip yazdırın. Adımlar, dosya adları, hatalar.
date: 2026-12-16
updated: 2026-12-16
tools: efatura, birlestir, efatura-excel
---
Toplu e-Fatura XML'lerini PDF'e çevirmek için dosyaların tamamını ya da hepsini içeren ZIP'i [e-Fatura XML → PDF aracına](/e-fatura-xml-pdf-cevirme/) bırakıp "PDF'e dönüştür" düğmesine basın. Araç her fatura için ayrı bir PDF hazırlar, siz de hepsini tek ZIP olarak indirirsiniz. Program kurmanız gerekmez ve faturalar bilgisayarınızdan çıkmaz.

## Toplu XML faturalar PDF'e nasıl çevrilir?

1. [e-Fatura XML → PDF aracını](/e-fatura-xml-pdf-cevirme/) açın.
2. Faturaları içeren ZIP'i kutuya bırakın ya da klasördeki XML dosyalarının hepsini seçip sürükleyin. ZIP'i önceden açmanız gerekmez; içindeki klasörlerde duran XML'ler de bulunur.
3. Görünümü seçin. "Faturanın kendi tasarımı" her tarayıcıda çalışmaz; ayrıntısı aşağıda.
4. "PDF'e dönüştür" düğmesine basın. Araç sıradaki faturayı "13/62" gibi bir sayaçla gösterir. İşlem bitene kadar sekmeyi kapatmayın.
5. Listenin altındaki "Hepsini ZIP olarak indir" düğmesiyle bütün PDF'leri tek dosyada alın.

Bu adımlar e-Fatura, e-Arşiv ve e-İrsaliye XML'leri için aynıdır. Farklı türleri aynı anda bırakabilirsiniz.

## PDF mi, tek PDF mi, Excel mi?

Faturaları ne için istediğinize göre doğru çıktı değişir:

| Amacınız | Çıktı | Kullanılacak araç |
|---|---|---|
| Her faturayı ayrı dosya olarak saklamak ya da göndermek | Fatura başına bir PDF, tek ZIP içinde | [e-Fatura XML → PDF](/e-fatura-xml-pdf-cevirme/) |
| Hepsini arka arkaya yazdırmak ya da tek ek olarak göndermek | Bütün faturalar tek PDF'te | Önce XML → PDF, sonra [PDF birleştirme](/pdf-birlestirme/) |
| Tutarları toplamak, KDV'yi ve firmaları kontrol etmek | Fatura başına bir satır, kalemler ayrı sayfada | [e-Fatura XML → Excel](/e-fatura-xml-excel-aktarma/) |

Yalnızca tutarlara bakacaksanız PDF'e çevirmek gereksiz bir adımdır. Aynı ZIP'i doğrudan Excel aracına bırakmak daha hızlıdır.

## Bütün faturalar tek PDF'te nasıl birleştirilir?

1. Yukarıdaki adımlarla faturaları PDF'e çevirip ZIP'i indirin.
2. ZIP'i bilgisayarınızda bir klasöre çıkarın.
3. PDF'lerin hepsini seçip [PDF birleştirme aracına](/pdf-birlestirme/) bırakın.
4. Sırayı kontrol edin, gerekirse oklarla değiştirin ve birleştirin.

PDF birleştirme aracı ZIP kabul etmez, bu yüzden 2. adımı atlamayın. Çıkan dosya bir e-posta eki ya da başvuru sınırı için büyükse [PDF küçültme aracını](/pdf-kucultme/) kullanabilirsiniz.

## Faturalar neden sade şablonla çıktı?

Tarayıcınız, faturanın içindeki tasarımı uygulamak için gereken XSLT teknolojisini desteklemiyor olabilir. Chrome'un geliştirici belgelerindeki takvime göre XSLT, 17 Kasım 2026 tarihli 158 sürümünden itibaren çalışmıyor; aynı belge Firefox ve Safari'nin de bu desteği kaldırmayı planladığını belirtiyor.

Bu durumda araç faturayı yine çevirir, ama satıcının tasarımı yerine sade bir şablon kullanır. Şablonda şunlar bulunur:

- fatura numarası, tarih ve ETTN,
- satıcı ve alıcı bilgileri,
- mal ve hizmet satırları,
- KDV, toplamlar ve ödenecek tutar,
- faturadaki notlar.

Firma logosu, karekod ve satıcının kendi düzeni sade şablonda yer almaz. Sonuç listesinde her dosyanın altında sade şablon kullanılıp kullanılmadığı yazar. Satıcının özgün tasarımı şartsa faturanın PDF'ini düzenleyen firmadan ya da faturayı aldığınız programdan isteyin. Bunun yolları [e-Arşiv fatura PDF olarak nasıl indirilir](/rehber/e-arsiv-fatura-pdf-indirme/) rehberinde.

## PDF dosyalarının adı ne olur?

Her PDF, XML dosyasının adını alır: `ABC2026000000123.xml` dosyası `ABC2026000000123.pdf` olur. Farklı klasörlerde aynı adlı iki XML varsa ZIP'te ikincinin adına "(2)" eklenir, hiçbiri diğerinin üzerine yazılmaz. Dosyaları fatura numarasına ya da firmaya göre aramak istiyorsanız yanına bir de Excel listesi çıkarmak işinizi kolaylaştırır.

## Toplu çevirmede hangi dosyalar atlanır?

- **Bozuk XML:** Listede "XML okunamadı" uyarısıyla görünür; diğer faturaların çevrilmesini engellemez.
- **Fatura olmayan XML:** "e-Fatura/e-Arşiv belgesi gibi görünmüyor" uyarısı verir.
- **ZIP içindeki ikinci ZIP:** Açılmaz ve uyarı da vermez. Önce dıştaki ZIP'i çıkarın, içteki ZIP'leri araca ayrıca bırakın.
- **ZIP içindeki PDF ve diğer dosyalar:** Yalnızca XML'ler işlenir.

Bu yüzden işlem bitince ekranda yazan fatura sayısını elinizdeki XML sayısıyla karşılaştırın. Karışık bir deneme ZIP'inde bu şöyle sonuçlandı: 62 geçerli fatura tek seferde çevrildi, bozuk olan tek dosya ayrıca listelendi.

## Çok sayıda faturada nelere dikkat edilmeli?

- **Parça parça çalışın.** Dönüşüm cihazınızın belleğini kullanır. Tarayıcı yavaşlarsa faturaları aylara bölün, çok sayıda dosya için telefon yerine bilgisayar kullanın.
- **PDF'te metin aranmaz.** Faturalar PDF'e görüntü olarak yerleştirilir; içindeki metni seçemez ya da arayamazsınız. Arama ve filtreleme için Excel çıktısı uygundur.
- **XML'leri silmeyin.** Faturanın asıl kaydı XML'dir. GİB'in e-Fatura Portalı kılavuzu, faturaların Vergi Usul Kanunu uyarınca beş yıl saklanması gerektiğini belirtir. İşletmenize uygulanan diğer süreler için mali müşavirinize danışın.
- **Mali mühür kontrol edilmez.** Araç faturayı okunur hâle getirir, geçerliliğini doğrulamaz.

## Sık sorulan sorular

### Toplu e-Fatura XML dosyaları ücretsiz PDF'e çevrilir mi?
Evet, [e-Fatura XML → PDF aracı](/e-fatura-xml-pdf-cevirme/) ücretsizdir ve üyelik istemez. XML'leri tek tek ya da ZIP içinde bırakabilirsiniz.

### Aynı anda kaç fatura çevirebilirim?
Araçta belirlenmiş bir dosya sayısı sınırı yoktur; sınırı cihazınızın belleği belirler. Yüzlerce faturada işlemi aylara bölmek daha güvenlidir.

### ZIP dosyasını açmadan PDF'e çevirebilir miyim?
Evet, ZIP'i olduğu gibi bırakabilirsiniz. Araç klasörlerin içindeki XML'leri de bulur, yalnızca iç içe ZIP'leri açmaz.

### Bütün faturaları tek PDF'te toplayabilir miyim?
Evet, ama iki adımda. Önce faturaları PDF'e çevirip ZIP'ten çıkarın, sonra hepsini [PDF birleştirme aracına](/pdf-birlestirme/) bırakın.

### Faturaları toplu olarak nasıl yazdırırım?
En kolayı hepsini tek PDF'te birleştirip o dosyayı bir kez yazdırmaktır. Böylece her fatura için yazdırma penceresini yeniden açmazsınız.

### PDF olarak gelen faturaları XML'e çevirebilir miyim?
Hayır, araç yalnızca XML'den PDF'e çevirir. XML'i faturayı düzenleyen firmadan ya da faturayı aldığınız programdan istemeniz gerekir.

### Faturalarım bir sunucuya yükleniyor mu?
Hayır, dönüşüm tarayıcınızda yapılır. Müşteri ve tutar bilgileri bilgisayarınızdan çıkmaz. XML biçimini merak ediyorsanız [e-Fatura XML dosyası nasıl açılır](/rehber/e-fatura-xml-dosyasi-nasil-acilir/) rehberine bakın.
