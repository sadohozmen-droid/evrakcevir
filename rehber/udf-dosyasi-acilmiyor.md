---
title: UDF Dosyası Açılmıyor mu? Nedenleri ve Çözümü (.zip Dahil)
h1: UDF dosyası açılmıyor: nedenleri ve çözümü
description: UDF dosyası çift tıklayınca açılmıyor, .zip olarak iniyor ya da hata veriyorsa nedenini tablodan bulun. Uzantı düzeltme, editör ve programsız çözüm adımları.
date: 2026-11-30
updated: 2026-12-24
tools: udf-pdf, udf-word
---
UDF dosyası çoğunlukla bilgisayarda UYAP Doküman Editörü kurulu olmadığı için açılmaz; Windows, Mac ve telefonlar bu biçimi kendiliğinden tanımaz. Dosya .zip uzantısıyla indiyse adını .udf olarak düzeltmeniz yeterlidir. Belgeyi yalnızca okumak istiyorsanız en kısa yol, dosyayı tarayıcıda [PDF'e çevirmektir](/udf-pdf-cevirme/).

## UDF dosyası neden açılmıyor?

UDF, UYAP'ın kendi belge biçimidir ve onu açan resmî program UYAP Doküman Editörü'dür. UYAP Vatandaş Portalı'nın sıkça sorulan sorular belgesinde de .udf uzantılı evrakı görüntülemek için UYAP Editör Programı'nın kurulu olması gerektiği yazar. Program yoksa dosyaya çift tıkladığınızda "Bu dosyayı nasıl açmak istiyorsunuz?" penceresi çıkar ya da hiçbir şey olmaz.

Sorunun nedenini aşağıdaki tablodan bulabilirsiniz:

| Gördüğünüz durum | Olası neden | Çözüm |
|---|---|---|
| Çift tıklayınca "nasıl açmak istiyorsunuz?" diye soruyor | Bilgisayarda UDF'yi tanıyan program yok | Dosyayı [PDF'e çevirin](/udf-pdf-cevirme/) ya da Doküman Editörü'nü kurun |
| Dosya adı .zip ya da .udf.zip ile bitiyor | Dosya ZIP olarak kaydedilmiş | Uzantıyı .udf olarak düzeltin (aşağıda) ya da .zip dosyasını doğrudan [PDF'e çevirin](/udf-pdf-cevirme/) |
| Başka bir program (arşiv ya da disk programı) açılıyor | .udf uzantısı yanlış programla ilişkilendirilmiş | "Birlikte aç" ile UYAP Editör'ü seçin |
| Editör kurulu ama "javaw" hatası, siyah ekran | Java ya da editör ayarı sorunu | [UYAP Doküman Editörü rehberindeki](/rehber/uyap-dokuman-editoru-nedir/) adımlar |
| Dosya adı .imz ile bitiyor | Belge e-imzalı zarfın içinde | [.imz dosyası nedir](/rehber/imz-dosyasi-nedir/) rehberine bakın |
| Telefonda "dosya açılamıyor" uyarısı | Telefonda UDF programı yok | [Telefonda UDF açma](/rehber/udf-dosyasi-telefonda-acma/) adımları |
| "Geçerli bir UDF dosyası değil" ya da "bozuk" uyarısı | İndirme yarım kalmış ya da dosya UDF değil | Dosyayı UYAP'tan yeniden indirin |

## UDF dosyası .zip olarak iniyorsa ne yapmalı?

UDF dosyası, içinde belgenin metnini ve biçim bilgisini tutan `content.xml` dosyası bulunan sıkıştırılmış bir pakettir. Bu yüzden bazı tarayıcılar, e-posta programları ya da güvenlik yazılımları dosyayı ZIP olarak görüp adının sonuna .zip ekleyebilir. Dosyanın içeriği değişmez; yalnızca adı yanlıştır.

Windows'ta düzeltmek için:

1. Dosya Gezgini'ni açın. Windows 11'de "Görünüm → Göster → Dosya adı uzantıları"nı, Windows 10'da "Görünüm" sekmesindeki "Dosya adı uzantıları" kutusunu işaretleyin. Böylece dosya adının tamamını görürsünüz.
2. Dosyaya sağ tıklayıp "Yeniden adlandır"ı seçin.
3. Adın sonundaki .zip kısmını silin; ad `karar.udf` gibi .udf ile bitmeli. `karar.udf.zip` ise yalnızca `.zip` kısmını silin.
4. Windows uzantı değişikliği için uyarı verirse "Evet" deyin.

Mac'te Finder → Ayarlar → İleri Düzey bölümünde "Tüm dosya adı uzantılarını göster"i açın, ardından dosyanın adını aynı şekilde düzeltin.

Dosyayı "Klasöre çıkart" ile açmayın. Çıkan `content.xml` belgenin ham verisidir; okunabilir bir sayfa değildir. Adını düzelttiğiniz dosyayı Doküman Editörü'yle açabilirsiniz. Belgeyi yalnızca okumak istiyorsanız adı düzeltmeniz de gerekmez: .zip dosyasını doğrudan [UDF → PDF aracına](/udf-pdf-cevirme/) bırakın. Araç ZIP'in kendisi bir UDF ise onu, içinde .udf dosyaları varsa hepsini PDF'e çevirir.

## Çift tıklayınca yanlış program açılıyorsa ne yapmalı?

.udf uzantısı yalnızca UYAP'a özgü değildir; disk görüntüleri için kullanılan Universal Disk Format da aynı kısaltmayı taşır. Bu yüzden internette "UDF açıcı" diye karşınıza çıkan programların bir kısmı UYAP belgesiyle ilgisizdir. Bilgisayarınızda böyle bir program .udf dosyalarını üstlenmişse UYAP belgeniz yanlış programda açılmaya çalışılır.

Windows'ta çözüm:

1. UDF dosyasına sağ tıklayın ve "Birlikte aç → Başka bir uygulama seç"e girin.
2. Listede UYAP Editör'ü seçin. Listede yoksa önce editörü kurmanız gerekir.
3. ".udf dosyalarını açmak için her zaman bu uygulamayı kullan" kutusunu işaretleyip onaylayın.

## UYAP Doküman Editörü kurulu ama yine açılmıyorsa?

Editör Java ile çalışır. "Javaw bulunamıyor" hatası, siyah ekran ya da programın hiç açılmaması genellikle Java kurulumundan ya da editörün kayıtlı ayar dosyalarından kaynaklanır. UYAP'ın resmî önerileri şöyledir: programın güncel sürümünü kurun, uyumlu Java'nın yüklü olduğundan emin olun ve kullanıcı klasörünüzdeki `.uki` klasöründe bulunan `acilisdegerleri.xml` ile `tercihler.xml` dosyalarını silin. Adım adım anlatımı [UYAP Doküman Editörü nedir, nasıl kurulur](/rehber/uyap-dokuman-editoru-nedir/) rehberinde bulabilirsiniz.

İşiniz acilse ve belgeyi yalnızca okumanız gerekiyorsa editörle uğraşmadan dosyayı [PDF'e çevirip](/udf-pdf-cevirme/) açabilirsiniz. Metni kopyalayıp düzenlemek istiyorsanız [UDF → Word aracını](/udf-word-cevirme/) kullanın.

## UYAP portalında evrak görüntülenmiyorsa ne yapmalı?

Sorun bilgisayarınızdaki dosyada değil de Vatandaş Portalı'ndaki evrakı açarken çıkıyorsa, UYAP'ın sıkça sorulan sorular belgesi şunları önerir:

1. Portala Google Chrome ile girin.
2. Tarayıcının geçmişini temizleyin (Chrome'da Ctrl + H).
3. Tarayıcı ayarlarından portal için açılır pencerelere (pop-up) izin verin.
4. Bilgisayarınızda UYAP Editör Programı'nın kurulu olduğundan emin olun.

Evrakı indirebildiyseniz, yukarıdaki yollarla bilgisayarınızda da açabilirsiniz. Dosyanızı ve evrak listesini portalda nasıl bulacağınızı adım adım [UYAP'ta dava dosyası evrakı nasıl görülür?](/rehber/uyap-evrak-goruntuleme/) rehberinde anlattık.

## Programsız en kısa çözüm nedir?

Belgeyi okumak, yazdırmak ya da birine göndermek için program kurmanız gerekmez:

1. [UDF → PDF aracını](/udf-pdf-cevirme/) açın.
2. Adı .udf ile biten dosyayı kutuya bırakın.
3. "PDF'e dönüştür" deyip PDF'i indirin.

Dönüşüm tarayıcınızda yapılır, dosya internete yüklenmez. Metin, paragraf hizası, tablolar ve gömülü görseller PDF'e aktarılır; üst bilgi, alt bilgi ve elektronik imza bilgisi aktarılmaz. Diğer açma yolları için [UDF dosyası nasıl açılır](/rehber/udf-dosyasi-nasil-acilir/) rehberine bakabilirsiniz.

## Sık sorulan sorular

### UDF dosyası neden .zip olarak iniyor?
UDF dosyası yapı olarak sıkıştırılmış bir paket olduğu için bazı tarayıcı, e-posta ya da güvenlik programları onu ZIP sanıp adına .zip ekleyebilir. Dosyanın adını .udf ile bitecek şekilde düzeltmeniz yeterlidir; içerik bozulmaz. PDF'e ya da Word'e çevirecekseniz .zip dosyasını adını değiştirmeden araca bırakabilirsiniz.

### UDF dosyasını ZIP gibi açıp okuyabilir miyim?
Hayır, okunabilir bir belge elde etmezsiniz. Paketin içinden çıkan `content.xml` belgenin ham verisidir. Belgeyi okumak için Doküman Editörü'nü kullanın ya da dosyayı PDF'e çevirin.

### UDF açmak için UYAP Doküman Editörü kurmak zorunlu mu?
Hayır, yalnızca okumak için zorunlu değildir. Dosyayı tarayıcıda PDF'e ya da Word'e çevirebilirsiniz. Editör, UDF dosyasını düzenleyip yeniden UDF olarak kaydetmeniz gerektiğinde lazımdır.

### "Geçerli bir UDF dosyası değil" uyarısı ne demek?
Dosyanın içinde UDF yapısı bulunamadığı anlamına gelir. İndirme yarım kalmış ya da dosya başka bir biçimde olup adı .udf olarak değiştirilmiş olabilir. Dosyayı UYAP'tan ya da göndericiden yeniden alıp deneyin.

### UDF dosyası e-imzalıysa nasıl açılır?
Dosya adı .imz ile bitiyorsa önce imza zarfını açmanız gerekir. [İMZ dosyası açma aracı](/imz-dosyasi-acma/) içindeki belgeyi çıkarır; çıkan .udf dosyasını ardından PDF'e çevirebilirsiniz. Araç imzanın geçerliliğini doğrulamaz.

### PDF'e çevrilen UDF resmî belge yerine geçer mi?
Hayır. PDF, belgeyi okumanız ve paylaşmanız için bir kopyadır. Resmî işlemlerde belgenin UYAP'taki aslı geçerlidir.
