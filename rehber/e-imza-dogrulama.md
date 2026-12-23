---
title: e-İmza Doğrulama: e-İmzalı Belge Geçerli mi, Nasıl Bakılır?
h1: e-İmzalı belge nasıl doğrulanır?
description: e-İmzalı .imz, EYP ve PDF belgenin imzası geçerli mi? Doğrulamanın neye baktığı, hangi programla yapıldığı ve barkodlu e-Devlet belgesinden farkı burada.
date: 2026-12-14
updated: 2026-12-23
tools: imz, eyp
---
e-İmzalı bir belgenin imzası, imzalı dosyanın aslı bir **e-imza programına** açtırılarak doğrulanır. Program, belgenin imzadan sonra değişip değişmediğine, imzalayanın sertifikasının geçerli olup olmadığına ve sertifikanın iptal edilip edilmediğine bakar; sonuç "geçerli", "geçersiz" ya da "eksik" çıkar. Belgeyi yalnızca okumak için programa gerek yoktur; imzanın geçerliliğini anlamak için ise gerekir.

## İmzayı doğrulamak ne demek?

5070 sayılı Elektronik İmza Kanunu'na göre güvenli elektronik imza, imza sahibinin kimliğinin nitelikli elektronik sertifikayla tespitini ve imzalanan veride sonradan değişiklik yapılıp yapılmadığının anlaşılmasını sağlar. Kanunun 5. maddesine göre güvenli elektronik imza, **elle atılan imza ile aynı hukuki sonucu doğurur**. Kanunların resmî şekle ya da özel bir merasime bağladığı işlemler ve teminat sözleşmeleri ise güvenli elektronik imzayla yapılamaz.

Doğrulama, bu iki özelliğin gerçekten sağlandığını kontrol etmektir. Kamu Sertifikasyon Merkezi'nin (Kamu SM) e-imza doğrulamasını anlatan teknik yazısına göre doğrulayıcının elinde üç şey olmalıdır: imzalanan veri, bu verinin imzası ve doğrulama verisi (imzalayanın sertifikası, iptal bilgisi ve varsa zaman damgası).

Program şu kontrolleri sırayla yapar:

1. **Sertifika zinciri:** İmzalayanın sertifikasından güvenilen kök sertifikaya kadar zincirdeki tüm sertifikaların geçerli olup olmadığına bakar.
2. **İptal durumu:** Sertifikanın iptal edilip edilmediğini Sertifika İptal Listesi (SİL) ya da çevrim içi sorgu (OCSP) ile kontrol eder.
3. **İmzanın kendisi:** Sertifikadaki açık anahtarla imzanın, imzalanan veriyle uyuştuğunu denetler. Belgede tek bir harf bile değiştiyse imza tutmaz.
4. **İmza zamanı:** Belgede zaman damgası varsa imzanın hangi tarihte atıldığını onunla kanıtlar; yoksa imzadaki zaman bilgisini kullanır.

## Doğrulama sonucu ne anlama gelir?

| Sonuç | Anlamı | Ne yapmalı? |
|---|---|---|
| Geçerli | Belge imzadan sonra değişmemiş, sertifika zinciri ve iptal durumu sorunsuz | Belgenin aslını saklayın |
| Geçersiz | Belge değişmiş, sertifika süresi dolmuş ya da iptal edilmiş olabilir | Gönderenden belgenin aslını yeniden isteyin |
| Eksik | Sertifika ya da iptal bilgisine ulaşılamadı, kontrol tamamlanamadı | İnternet bağlantısıyla tekrar deneyin; sürerse gönderene sorun |

"Eksik" sonucu imzanın sahte olduğu anlamına gelmez; programın kontrol için gereken bilgiye o an ulaşamadığını gösterir.

## Doğrulama için e-imza kartı gerekir mi?

Hayır, gerekmez. İmza atmak için imza sahibinin kartındaki gizli anahtar gerekir. Doğrulama ise yalnızca sertifikadaki **açık anahtarla** yapılır. Bu yüzden imzayı doğrulamak için e-imza kartınızın, kart okuyucunuzun ya da kendi sertifikanızın olması gerekmez.

## Hangi programla doğrulanır?

İmzanın geçerliliğini kontrol eden şey, imza biçimini tanıyan bir **e-imza programıdır**. Kullandığınız e-imza programının imza görüntüleme ya da doğrulama bölümüne imzalı dosyanın aslını açtırın.

Örnek olarak TÜBİTAK BİLGEM'in geliştirdiği **İmzager**, tanıtım belgesine göre imzalı dokümanlardaki imzaları görüntüleme ve imza yönetimi işlevlerine sahiptir. CAdES, XAdES ve PAdES imza biçimlerini ve E-Yazışma paketini destekler; Windows, Linux ve Mac'te çalışır. Aynı belgeye göre İmzager kurumsal kullanımdan çok e-imza uygulaması geliştiren yazılımcılara yöneliktir ve Kamu SM'den kurumsal talep formuyla edinilir.

Dosya türüne göre yol şöyledir:

| Elinizdeki dosya | İmza biçimi | Doğrulama yolu |
|---|---|---|
| `.imz`, [`.p7s`, `.p7m`](/rehber/p7s-dosyasi-nasil-acilir/) | CAdES (CMS) | CAdES destekleyen e-imza programı |
| `.eyp` (KEP ile gelen resmî yazı) | E-Yazışma paketi | E-Yazışma paketini tanıyan program ya da yazıyı gönderen kurum |
| İmzalı `.pdf` | PAdES | PDF imzalarını gösterebilen bir PDF okuyucu ya da e-imza programı |
| e-Devlet'ten alınan barkodlu belge | Barkod/karekod | turkiye.gov.tr Belge Doğrulama |

İmzalı PDF'lerde sonuç, kullandığınız programın hangi kök sertifikalara güvendiğine de bağlıdır. Program imzalayanın sertifikasını tanımıyorsa imzayı "doğrulanamadı" olarak gösterebilir; bu, belgenin bozuk olduğu anlamına gelmez.

## e-Devlet barkodlu belge ile e-imzalı belge aynı şey mi?

Hayır. e-Devlet Kapısı'ndan aldığınız barkodlu belgeler (öğrenci belgesi, adli sicil kaydı gibi) e-imza programıyla değil, [turkiye.gov.tr Belge Doğrulama](https://www.turkiye.gov.tr/belge-dogrulama) hizmetinde **barkod numarasıyla** ya da e-Devlet mobil uygulamasında karekod okutularak doğrulanır. Adım adım anlatım [e-Devlet belgesi nasıl doğrulanır](/rehber/e-devlet-belge-dogrulama/) rehberinde. Kurumlardan gelen resmî yazının altında ayrıca bir doğrulama adresi ve kodu yazıyorsa, yazıyı o adreste kontrol edebilirsiniz.

## Evrakçevir imza doğrular mı?

Hayır, doğrulamaz. [İMZ dosyası açma aracı](/imz-dosyasi-acma/) imza zarfını açıp içindeki belgeyi çıkarır, imzalayanın adını ve imza zamanını **gösterir**. [EYP dosyası açma aracı](/eyp-dosyasi-acma/) paketten üst yazıyı ve ekleri ayırır. İkisi de sertifika zincirini, iptal durumunu ya da imzanın hukuki geçerliliğini kontrol etmez.

Bu araçlar belgeyi **okumak** içindir. Doğrulama gerekiyorsa şu sırayı izleyin:

1. Belgeyi okumak için dosyayı aracımızda açın; neyle karşı karşıya olduğunuzu görün.
2. İmzayı kontrol etmek için **dosyanın aslını** (çıkarılmış PDF'i değil) e-imza programına açtırın.
3. Sonuç "geçersiz" ya da "eksik" ise belgeyi gönderen kişiye ya da kuruma başvurun.

Dosyaların ne olduğunu ayrıntılı görmek için [.imz dosyası nedir?](/rehber/imz-dosyasi-nedir/) ve [EYP dosyası nedir?](/rehber/eyp-dosyasi-nedir/) rehberlerine bakabilirsiniz.

## Sık sorulan sorular

### e-İmzalı belgenin geçerli olduğunu nasıl anlarım?
Belgenin aslını bir e-imza programında açıp imza doğrulama sonucuna bakarak anlarsınız. Program belgenin değişmediğini, sertifikanın geçerli olduğunu ve iptal edilmediğini kontrol eder; sorun yoksa imzayı geçerli gösterir.

### İmzalı dosyadan çıkardığım PDF'in imzası doğrulanır mı?
Hayır, doğrulanmaz. .imz ya da EYP içinden çıkarılan PDF bir okuma kopyasıdır; imza bilgisi asıl dosyada kalır. Doğrulama için her zaman imzalı dosyanın aslını kullanın.

### EYP imzası nasıl doğrulanır?
EYP imzası, E-Yazışma paketini tanıyan bir e-imza programıyla paketin aslı açılarak doğrulanır. Yazının altında doğrulama adresi ve kodu varsa o adresten de kontrol edebilirsiniz; emin olamazsanız yazıyı gönderen kuruma sorun.

### Doğrulama sonucu "eksik" çıktı, imza sahte mi?
Hayır, "eksik" sonucu imzanın sahte olduğunu göstermez. Program sertifika ya da iptal bilgisine o an ulaşamadığı için kontrolü tamamlayamamıştır; internet bağlantınızı kontrol edip yeniden deneyin, sonuç değişmezse belgeyi gönderene sorun.

### Doğrulama için internet gerekir mi?
Çoğu durumda gerekir. Program sertifikanın iptal edilip edilmediğini SİL ya da OCSP sunucularından sorgular; bunlara ulaşamazsa sonuç "eksik" çıkabilir.

### e-İmzalı her belge elle atılmış imza yerine geçer mi?
Güvenli elektronik imza elle atılan imzayla aynı hukuki sonucu doğurur, ama her işlemde değil. 5070 sayılı Kanun'a göre resmî şekle ya da özel merasime bağlı işlemler ve teminat sözleşmeleri güvenli elektronik imzayla yapılamaz.
