# -*- coding: utf-8 -*-
"""Evrakçevir metinleri. Başlık <= 60, açıklama 150-160 karakter hedeflenir.
who: kimin için · how: nasıl çalışır · gets: elinize geçenler · faq_override: soruya ilk cümlede cevap veren sürümler."""

TOOL_TEXT = {
 "udf-pdf": dict(
   title="UDF PDF Çevirme – UYAP UDF Dosyasını PDF'e Dönüştürün",
   desc="UYAP'tan inen UDF dosyasını Doküman Editörü kurmadan PDF'e çevirin. Hizalama, tablolar ve görseller korunur. Ücretsiz, telefonda da çalışır, dosya yüklenmez.",
   who="UYAP'tan karar, tebligat ya da dilekçe indiren vatandaşlar, avukatlar, şirketlerin hukuk ve insan kaynakları birimleri.",
   how="Araç UDF paketinin içindeki metni ve biçim bilgisini (paragraf hizası, girinti, yazı tipi boyutu, kalın ve italik yazı, tablolar, gömülü görseller) okur ve aynı düzende bir PDF sayfası dizer. İşlem tarayıcınızda yapılır, dosya internete gönderilmez.",
   gets=["Her bilgisayarda, telefonda ve tablette açılan bir PDF", "Birden fazla dosya seçtiyseniz hepsini tek ZIP'te indirme seçeneği"],
   faq_override={"Çıktı aslıyla birebir aynı mı?": "Büyük ölçüde aynıdır, ama birebir değildir. Metin, paragraf hizası, yazı boyutu, kalın ve italik yazı, tablolar ve gömülü görseller aktarılır. Üst bilgi, alt bilgi ve elektronik imza bilgisi PDF'e eklenmez. Resmî işlemlerde belgenin UYAP'taki aslı geçerlidir."}),
 "udf-word": dict(
   title="UDF Word Çevirme – UDF Dosyasını Word'e (DOCX) Dönüştürün",
   desc="UYAP UDF dosyasını düzenlenebilir Word (.docx) belgesine çevirin. Hizalama, girintiler, kalın ve italik yazı ile tablolar korunur. Ücretsiz, dosya yüklenmez.",
   who="Karar metninden alıntı yapacak avukatlar ve stajyerler, eski bir dilekçeyi yeni taslağa taşımak isteyenler.",
   how="UDF içindeki her paragraf, biçimiyle birlikte Word paragrafına; tablolar Word tablosuna dönüştürülür. Yazı tipi ve boyutu, satır aralığı, sayfa kenar boşlukları ve yatay/dikey sayfa ayarı da aktarılır.",
   gets=["Word, LibreOffice ve Google Dokümanlar'da açılan bir .docx dosyası", "Düzenlemeye hazır metin ve tablolar"],
   faq_override={"UDF'yi Word'e çevirince biçim bozulur mu?": "Hayır, biçim büyük ölçüde korunur. Paragraf hizası, girintiler, satır aralığı, yazı tipi ve boyutu ile tablolar aktarılır. UDF içindeki görseller Word çıktısına eklenmez. Görselli belgeler için UDF'yi PDF'e çevirin."}),
 "word-udf": dict(
   title="Word UDF Çevirme – Word Dosyasını UDF'ye Dönüştürücü",
   desc="Word'de yazdığınız dilekçeyi UYAP'a uygun UDF formatına çevirin. Hizalama, numaralı maddeler, kalın ve altı çizili yazı ile tablolar aktarılır. Ücretsiz.",
   who="Dilekçesini Word'de yazıp UYAP Avukat Portal ya da Vatandaş Portal üzerinden göndermek isteyen avukatlar ve vatandaşlar.",
   how="Araç .docx dosyasındaki paragrafları, stilleri, numaralandırmayı ve tabloları okur, UDF'nin metin ve biçim yapısına yazar. Numaralı maddelerin numaraları metne çevrilerek korunur.",
   gets=["UYAP Doküman Editörü'nde açılabilecek bir .udf dosyası", "Görsel ya da sayfa sonu aktarılmadıysa hangilerinin atlandığını gösteren not"],
   faq_override={"Word'den UDF'ye çevrilen dosya UYAP'ta açılır mı?": "Açılması beklenir, ama göndermeden önce bir kez kontrol etmeniz gerekir. Dosya UDF yapısına uygun oluşturulur. Yine de UYAP'a yüklemeden önce UYAP Doküman Editörü'nde açıp görünümünü kontrol edin."}),
 "pdf-udf": dict(
   title="PDF UDF Çevirme – PDF'i UYAP UDF Formatına Dönüştürün",
   desc="Metin içeren PDF dosyasını paragraflarıyla birlikte UYAP UDF formatına çevirin. Kalın ve italik yazı korunur, bölünen kelimeler birleşir. Ücretsiz, yükleme yok.",
   who="Elinde yalnızca PDF'i olan bir metni UYAP'a UDF olarak göndermesi gerekenler.",
   how="Araç PDF'teki metin satırlarını konumlarına göre okur, aynı paragrafa ait satırları birleştirir, satır sonunda tireyle bölünmüş kelimeleri düzeltir ve ortalanmış başlıkları tanır. Sonuç UDF biçiminde yazılır.",
   gets=["Paragrafları ayrılmış, düzenlenebilir bir .udf dosyası"],
   faq_override={}),
 "efatura": dict(
   title="e-Fatura XML PDF Çevirme – Toplu, ZIP ile, Ücretsiz",
   desc="e-Fatura, e-Arşiv ve e-İrsaliye XML dosyalarını tek tek ya da ZIP ile toplu olarak okunur PDF'e çevirin. Program gerekmez, ücretsiz; fatura sunucuya yüklenmez.",
   who="Gelen faturaları arşivleyen işletmeler, muhasebe büroları ve e-postayla XML fatura alan bireyler.",
   how="e-Fatura XML'inin içinde faturanın görünümünü belirleyen bir tasarım (XSLT) dosyası gömülüdür. Tarayıcınız XSLT'yi destekliyorsa araç bu tasarımı uygular ve sonucu A4 sayfalara yerleştirir. Tasarım yoksa ya da tarayıcı desteklemiyorsa (güncel Chrome gibi) satıcı, alıcı, kalemler, KDV ve toplamları gösteren sade bir şablon kullanır.",
   gets=["Her fatura için yazdırılabilir bir PDF", "Çok sayıda fatura için tek ZIP dosyası"],
   faq_override={}),
 "efatura-excel": dict(
   title="e-Arşiv ve e-Fatura XML Excel'e Aktarma – Toplu, Ücretsiz",
   desc="e-Arşiv ve e-Fatura XML dosyalarını ya da ZIP'i tek seferde Excel'e aktarın. Fatura no, tarih, VKN, matrah, KDV ve kalemler tek tabloda; dosya yüklenmez.",
   who="KDV beyannamesi öncesi alış faturalarını kontrol eden muhasebe büroları, cari mutabakat yapan işletmeler.",
   how="Araç her XML'den fatura başlığını (no, tarih, tip, senaryo, taraflar, VKN/TCKN, tutarlar, ETTN) ve tüm fatura kalemlerini okur. Tutarlar Excel'e sayı olarak yazılır; ilk satır sabitlenir ve filtre eklenir.",
   gets=["İki sayfalı bir Excel dosyası: Faturalar ve Kalemler", "Doğrudan toplanabilen ve filtrelenebilen tutar sütunları"],
   faq_override={}),
 "imz": dict(
   title="İMZ Dosyası Açma – e-İmzalı .imz Dosyasını PDF'e Çevirin",
   desc="e-imzalı .imz dosyasını program ve kart olmadan, telefonda bile açın. İçindeki PDF, Word ya da UDF belgeyi çıkarır, imzalayanı gösterir. Dosya yüklenmez.",
   who="KEP ya da e-postayla e-imzalı belge alan şirketler, vatandaşlar, avukatlar ve muhasebeciler.",
   how=".imz dosyası, asıl belgeyi ve elektronik imzayı birlikte taşıyan bir zarftır (CAdES). Araç zarfı açar, içindeki belgenin türünü kendisi bulur ve sertifikadaki imzalayan adını ve imza zamanını okur. Seri imzalı dosyalarda tüm katmanları sırayla açar.",
   gets=["İmzanın içindeki asıl belge (PDF, Word, UDF, XML)", "İmzalayanların adı ve imza zamanı"],
   faq_override={}),
 "eyp": dict(
   title="EYP Dosyası Açma ve PDF'e Çevirme – Online EYP Görüntüleyici",
   desc="KEP ile gelen .eyp dosyasını program kurmadan açan online EYP görüntüleyici: üst yazı ve ekleri ayrı indirin, telefonda da çalışır. Ekleri PDF'e çevirme yolu.",
   who="Kamu kurumlarından KEP ile resmî yazı alan şirketler, dernekler, avukatlar ve vatandaşlar.",
   how=".eyp dosyası, e-Yazışma Teknik Rehberi'ne göre hazırlanmış bir pakettir: içinde üst yazı, ekler, belgenin üst verisi ve imza dosyaları bulunur. Araç paketi açar, üst yazıyı ve ekleri ayırır, üst veriden konu, sayı, tarih ve gönderen bilgisini okur.",
   gets=["Üst yazı ve her ek, ayrı dosyalar olarak", "Belgenin konu, sayı, tarih ve gönderen özeti"],
   faq_override={}),
 "dilekce": dict(
   title="Dilekçe Yazma – Word, PDF ve UDF Dilekçe Hazırlayın",
   desc="Valilik, kaymakamlık, belediye, okul ya da şirkete verilecek dilekçeyi doğru düzende hazırlayın. Word, PDF ya da UYAP'a uygun UDF olarak indirin. Ücretsiz.",
   who="Bir kuruma yazılı başvuru yapacak herkes: öğrenciler, çalışanlar, emekliler, esnaf.",
   how="Makamı, konuyu, metni ve bilgilerinizi yazarsınız; araç dilekçe düzenini kurar. Makam üstte ortalanır, metin iki yana yaslanır, tarih, ad soyad ve imza yeri sağ altta, adres ve ekler sol altta yer alır. Yazı tipi Times New Roman 12 puntodur.",
   gets=["Düzenlenebilir Word dosyası, yazdırılabilir PDF ya da UYAP için UDF"],
   faq_override={}),
 "istifa": dict(
   title="İstifa Dilekçesi Örneği – Doldurun, Word veya PDF İndirin",
   desc="Hazır istifa dilekçesi örneğini adınız, işe giriş tarihiniz ve görevinizle doldurup üye olmadan Word ya da PDF indirin. İhbar süreleri ve teslim şekli burada.",
   who="Kendi isteğiyle işten ayrılmaya karar veren çalışanlar.",
   how="Hazır metin; işe giriş tarihinizi ve pozisyonunuzu, kendi isteğinizle istifa ettiğinizi, yasal bildirim süresine uyulacağını ve ücret, yıllık izin gibi alacaklarınızın ödenmesi talebini içerir. Noktalı yerleri doldurup bilgilerinizi eklersiniz.",
   gets=["İmzalanıp işverene verilmeye hazır Word ya da PDF dilekçe"],
   faq_override={}),
 "bilgi": dict(
   title="Bilgi Edinme Dilekçesi Örneği – Hazır Word ve PDF İndir",
   desc="Bilgi edinme dilekçesi örneğini doldurup Word ya da PDF indirin. 4982 sayılı Kanun'a dayalı hazır metin: kurum, istenen bilgiler, cevap adresi. Ücretsiz.",
   who="Bir kamu kurumunun faaliyetiyle ilgili bilgi ya da belge isteyen vatandaşlar, gazeteciler, dernekler.",
   how="Hazır metin, başvurunun 4982 sayılı Kanun'a dayandığını belirtir, istenen bilgileri madde madde sıralar ve cevabın gönderileceği adresi sorar. Kurumu, maddeleri ve bilgilerinizi yazmanız yeterlidir.",
   gets=["Kuruma verilmeye hazır Word ya da PDF başvuru dilekçesi"],
   faq_override={}),
 "kimlik": dict(
   title="TC Kimlik Ön ve Arka Yüzü Tek Sayfa PDF – Gerçek Boyut",
   desc="TC kimliğin veya ehliyetin ön ve arka yüzünü tek A4 sayfaya, gerçek boyutta (8,56 × 5,4 cm) yerleştirip PDF yapın. Ücretsiz, telefonda çalışır, dosya yüklenmez.",
   who="İş başvurusu, banka, okul ya da resmî kurum için kimlik fotokopisi hazırlayanlar.",
   how="İki fotoğraf A4 sayfaya alt alta yerleştirilir. Gerçek boyut seçeneğinde her yüz 85,6 × 54 mm'lik alana sığdırılır; yazdırma ölçeği %100 seçildiğinde kartın kendi ölçüsünde çıkar. İsterseniz siyah-beyaz fotokopi görünümü verilir.",
   gets=["Yazdırılmaya hazır, tek sayfalık PDF"],
   faq_override={}),
 "birlestir": dict(
   title="PDF Birleştirme – Dosya Yüklemeden, Ücretsiz ve Üyeliksiz",
   desc="PDF ve JPG dosyalarını ekleyin, sırasını ayarlayın, tek PDF'te birleştirin. Dosyalar sunucuya yüklenmez, e-Devlet barkodu bozulmaz, telefonda da çalışır.",
   who="Burs, iş, vize ya da ihale başvurusu için belgeleri tek dosyada toplaması gerekenler.",
   how="PDF sayfaları olduğu gibi kopyalanır, böylece e-Devlet barkodu ve karekodu bozulmaz. Fotoğraflar A4 sayfaya kenar boşluğuyla ortalanır; yatay fotoğraflar yatay sayfaya yerleşir.",
   gets=["Seçtiğiniz sırada tek bir PDF dosyası", "Eklenemeyen dosya varsa adıyla birlikte uyarı"],
   faq_override={}),
 "sikistir": dict(
   title="PDF Küçültme – Dosya Yüklemeden 1 MB, 2 MB Altına Düşürün",
   desc="PDF'i başvuru sınırına göre 1 MB, 2 MB, 500 KB ya da daha küçük bir hedefin altına küçültün. Hedefi seçin, araç kademeli sıkıştırsın. Dosya sunucuya yüklenmez.",
   who="Üniversite, burs, iş ve ihale sistemlerine boyut sınırı olan belge yükleyenler.",
   how="Önce kalite kaybı olmayan küçültme denenir. Yetmezse sayfalar görüntüye çevrilip çözünürlük kademeli olarak düşürülür; hedefin altına inen ilk, yani en kaliteli sonuç verilir. Siyah-beyaz seçeneği boyutu daha da azaltır.",
   gets=["Hedef boyutun altında bir PDF", "İnilemezse en küçük sonuç ve ne yapılabileceğine dair öneri"],
   faq_override={}),
 "sayfa": dict(
   title="PDF'den Sayfa Silme ve Çıkarma – Ücretsiz, Programsız",
   desc="PDF'den sayfa silme ve çıkarma: gereksiz sayfaları tek seferde atın, istediğiniz sayfaları ayrı PDF yapın. Kalite düşmez, telefonda çalışır, dosya yüklenmez.",
   who="Taranmış belgelerdeki boş sayfaları atmak ya da uzun bir belgeyi bölmek isteyenler.",
   how="Sayfa numaralarını 2, 5-7 ya da 10- biçiminde yazarsınız. Seçilen sayfalar olduğu gibi kopyalanır; metin ve görüntü kalitesi değişmez.",
   gets=["Düzenlenmiş tek bir PDF ya da her aralık için ayrı PDF"],
   faq_override={}),
}

HOME = dict(
  title="UDF, EYP, İMZ ve e-Fatura Dosyası Açma | Evrakçevir",
  desc="UYAP UDF, KEP EYP, e-imzalı İMZ ve e-Fatura XML dosyalarını programsız açın; PDF, Word ve Excel'e çevirin. Ücretsiz, üyeliksiz, dosyanız cihazınızdan çıkmaz.",
)

HOME_PROBLEMS = [
  ("UYAP'tan inen .udf dosyası çift tıklayınca açılmıyor.", "UDF dosyasını PDF ya da Word olarak açın. UYAP Doküman Editörü kurmanız gerekmez.", ["udf-pdf", "udf-word"]),
  ("KEP ile gelen .eyp ya da .imz dosyası için program istiyor.", "Paketten üst yazıyı ve ekleri çıkarın, e-imzalı dosyanın içindeki belgeyi açın.", ["eyp", "imz"]),
  ("Ay sonunda yüzlerce e-Fatura XML'ini tek tek açmak gerekiyor.", "Hepsini tek seferde PDF'e çevirin ya da tek bir Excel tablosunda listeleyin.", ["efatura", "efatura-excel"]),
  ("Başvuru sistemi \"en fazla 2 MB\" diyor, dosya büyük.", "Boş sayfaları silin, sonra PDF'i hedef boyutun altına küçültün.", ["sayfa", "sikistir"]),
]

HOME_FAQ = [
  ("UDF dosyası nasıl açılır?", "UDF dosyasını UDF → PDF aracına bırakırsanız birkaç saniyede PDF olarak açılır. UYAP Doküman Editörü kurmanız gerekmez. Metni düzenlemek isterseniz UDF → Word aracını kullanın."),
  ("EYP dosyası nasıl açılır?", "EYP açma aracına bırakın; üst yazı ve ekler ayrı dosyalar olarak çıkar. Şifreli paketler yalnızca alıcı kurumun anahtarıyla açılabilir."),
  (".imz uzantılı dosya nasıl açılır?", "İMZ açma aracı, e-imzalı dosyanın içindeki PDF, Word ya da UDF belgeyi çıkarır ve imzalayanın adını gösterir. İmzanın hukuki geçerliliğini doğrulamaz; bunun için İmzager gibi bir e-imza programı gerekir."),
  ("Dosyalarım bir sunucuya yükleniyor mu?", "Hayır. Tüm dönüşümler tarayıcınızın içinde yapılır ve dosyanız internete gönderilmez. Sayfa açıldıktan birkaç saniye sonra internet bağlantınızı kesip deneyerek bunu kendiniz doğrulayabilirsiniz."),
  ("Ücretli mi, üyelik gerekiyor mu?", "Hayır. Tüm araçlar ücretsizdir; üyelik, e-posta adresi ya da kişisel bilgi istenmez."),
]

# Araç sayfalarına özgü ayrıntı bölümleri ("Nasıl çalışır?"ın ardından gösterilir).
# Her bölüm: (h2, [blok, ...]); blok = paragraf metni (köşeli parantezli [metin](/yol/) bağlantı olabilir),
# ("ul", [madde, ...]) ya da ("table", [başlıklar], [[hücreler], ...]).
# Yalnızca aracın kodda gerçekten yaptığını yazın.
TOOL_DETAIL = {
 "udf-pdf": [
  ("UDF'den PDF'e neler aktarılır?", [
    "Araç, UDF dosyasının içindeki content.xml'den metni ve biçim bilgisini okur. Aşağıdaki tablo hangi öğenin PDF'e nasıl geçtiğini gösterir:",
    ("table", ["Belgedeki öğe", "PDF'te"], [
      ["Metin, paragraflar, sekmeler", "Aktarılır"],
      ["Hizalama (sola, ortaya, sağa, iki yana), girinti, satır ve paragraf aralığı", "Aktarılır"],
      ["Kalın, italik, altı çizili yazı ve yazı rengi", "Aktarılır"],
      ["Yazı tipi", "Benzeriyle basılır: Times New Roman gibi tırnaklı yazılar tırnaklı, Arial gibi tırnaksız yazılar tırnaksız bir yazı tipiyle. Türkçe karakterler doğru çıkar."],
      ["Numaralı ve madde işaretli listeler", "Aktarılır, numaralar metne yazılır"],
      ["Tablolar ve birleştirilmiş hücreler", "Aktarılır, kenarlıklarıyla"],
      ["Gömülü görseller (PNG, JPG)", "Aktarılır"],
      ["Sayfa yönü, kenar boşlukları, sayfa sonları", "Aktarılır; sayfa boyutu A4"],
      ["Üst bilgi ve alt bilgi", "Aktarılmaz"],
      ["Elektronik imza", "Aktarılmaz; PDF imzasız bir okuma kopyasıdır"],
    ]),
  ]),
  ("ZIP dosyasını ve birden çok UDF'yi tek seferde çevirme", [
    "UDF dosyası yapı olarak sıkıştırılmış bir paket olduğu için bazı tarayıcılar ve e-posta programları onu .zip uzantısıyla kaydedebilir. Dosyanın adını düzeltmenize gerek yok: .zip dosyasını doğrudan kutuya bırakın. Araç, ZIP'in kendisi bir UDF ise onu çevirir; içinde .udf dosyaları varsa (alt klasörlerdekiler dahil) hepsini tek tek PDF'e çevirir.",
    "Birden fazla dosya çevirdiğinizde her PDF'i ayrı ayrı ya da \"Hepsini ZIP olarak indir\" düğmesiyle tek seferde indirebilirsiniz. PDF'leri tek bir dosyada toplamak için ardından [PDF birleştirme](/pdf-birlestirme/) aracını kullanın.",
  ]),
  ("Sık karşılaşılan hatalar ve çözümü", [
    ("ul", [
      "**\"Geçerli bir UDF dosyası değil\"**: Dosya eksik inmiş ya da UDF değil. Belgeyi UYAP'tan yeniden indirip tekrar deneyin.",
      "**\"UDF arşivinde content.xml bulunamadı\"**: Seçtiğiniz paket bir UDF değil. Dosya adı .imz ile bitiyorsa (örneğin karar.udf.imz) önce [İMZ dosyası açma](/imz-dosyasi-acma/) aracıyla içindeki UDF'yi çıkarın, sonra buraya bırakın.",
      "**\"ZIP içinde .udf dosyası bulunamadı\"**: ZIP'te yalnızca PDF ya da başka türde belgeler var. Bu dosyaları açmak için çevirmeye gerek yoktur.",
      "**PDF'te yazı tipi aslından farklı görünüyor**: Araç, belgedeki yazı tipinin benzerini kullanır. Metin ve satır düzeni aynı kalır, harflerin görünüşü biraz değişebilir.",
      "Dosya çift tıklayınca neden açılmıyor, editör neden hata veriyor gibi sorular için [UDF dosyası açılmıyor](/rehber/udf-dosyasi-acilmiyor/) rehberine bakın.",
    ]),
  ]),
 ],
 "udf-word": [
  ("Word'e neler aktarılır?", [
    ("table", ["Belgedeki öğe", "Word'de"], [
      ["Metin ve paragraflar", "Düzenlenebilir Word paragrafları olarak"],
      ["Hizalama, girinti, satır ve paragraf aralığı", "Aktarılır"],
      ["Yazı tipi adı ve boyutu, kalın, italik, altı çizili yazı, yazı rengi", "Aktarılır"],
      ["Numaralı ve madde işaretli listeler", "Numara ya da madde işareti metne yazılır"],
      ["Tablolar ve birleştirilmiş hücreler", "Word tablosu olarak"],
      ["Sayfa yönü ve kenar boşlukları", "Aktarılır; sayfa boyutu A4"],
      ["Gömülü görseller", "Aktarılmaz; sonuçta kaç görselin atlandığı yazılır"],
      ["Üst bilgi, alt bilgi ve elektronik imza", "Aktarılmaz"],
    ]),
    "Görselli bir belgenin tam görünümünü korumak istiyorsanız [UDF'yi PDF'e çevirin](/udf-pdf-cevirme/); metni düzenlemek için Word çıktısını kullanın.",
  ]),
  ("Word çıktısıyla neler yapabilirsiniz?", [
    ("ul", [
      "Karar ya da bilirkişi raporundan alıntıyı kopyalayıp yeni dilekçenize yapıştırmak.",
      "Eski bir dilekçeyi taslak olarak kullanıp yeni dosyada düzenlemek; bitince [Word'ü yeniden UDF'ye çevirmek](/word-udf-cevirme/).",
      "Belgeyi Google Dokümanlar ya da LibreOffice'te açmak, Word'ün \"Karşılaştır\" özelliğiyle iki sürüm arasındaki farkı görmek.",
    ]),
    "UYAP'tan birden çok UDF'yi ZIP içinde aldıysanız ya da dosya .zip uzantısıyla indiyse ZIP'i doğrudan bırakabilirsiniz; içindeki tüm .udf dosyaları ayrı ayrı Word'e çevrilir.",
  ]),
 ],
 "word-udf": [
  ("Word'den UDF'ye neler aktarılır?", [
    ("table", ["Word'deki öğe", "UDF'de"], [
      ["Paragraflar, hizalama, girintiler, satır ve paragraf aralığı", "Aktarılır"],
      ["Yazı tipi adı ve boyutu, kalın, italik, altı çizili yazı, yazı rengi", "Aktarılır"],
      ["Paragraf ve karakter stilleri (Başlık 1, Normal vb.)", "Stilin biçimi paragrafa uygulanarak aktarılır"],
      ["Numaralı ve madde işaretli listeler", "Numaralar metne çevrilerek korunur"],
      ["Tablolar", "Aktarılır"],
      ["Sayfa yönü ve kenar boşlukları", "Aktarılır"],
      ["Köprüler (bağlantılar)", "Bağlantı metni aktarılır"],
      ["Görseller, şekiller ve metin kutuları", "Aktarılmaz; sonuçta kaç tanesinin atlandığı yazılır"],
      ["Üst bilgi, alt bilgi, dipnotlar", "Aktarılmaz"],
    ]),
  ]),
  ("UYAP'a göndermeden önce kısa kontrol listesi", [
    ("ul", [
      "Dosyayı .docx olarak kaydettiğinizden emin olun. Eski .doc dosyasını Word'de \"Farklı Kaydet → Word Belgesi (.docx)\" ile kaydedin.",
      "Üst bilgide ya da alt bilgide yazan bir bilgi (dosya numarası, sayfa numarası) varsa onu metnin içine taşıyın, çünkü üst ve alt bilgi aktarılmaz.",
      "Belgede imza görseli ya da logo varsa UDF'de yer almayacağını hesaba katın. Görsel gereken ekleri ayrı PDF olarak ekleyin.",
      "Oluşan .udf dosyasını bir kez UYAP Doküman Editörü'nde açıp sayfa düzenine bakın.",
      "Dilekçeyi portaldan gönderme adımları ve e-imza gereksinimi [UYAP'a dilekçe gönderme](/rehber/uyap-dilekce-gonderme/) rehberinde.",
    ]),
    "Dilekçeyi henüz yazmadıysanız [dilekçe yazma](/dilekce-yazma/) aracı makam, konu, metin ve imza düzenini kurar ve sonucu doğrudan UDF olarak indirmenizi sağlar.",
  ]),
 ],
 "pdf-udf": [
  ("PDF'te metin olup olmadığını nasıl anlarsınız?", [
    "Bu araç PDF'in içindeki metin katmanını okur. PDF'i açıp bir kelimeyi fareyle seçebiliyor ya da Ctrl+F ile arayabiliyorsanız metin vardır ve dönüşüm çalışır. Seçilemiyorsa belge taranmış bir görüntüdür; araç bu durumda \"seçilebilir metin yok\" uyarısı verir. Taranmış belgeyi UDF'ye çevirmek için önce bir OCR programıyla metne dönüştürmeniz gerekir.",
  ]),
  ("PDF'ten UDF'ye neler aktarılır?", [
    ("table", ["PDF'teki öğe", "UDF'de"], [
      ["Metin", "Aktarılır; satırlar konumlarına göre paragraflara birleştirilir"],
      ["Satır sonunda tireyle bölünmüş kelimeler", "Birleştirilir"],
      ["Ortalanmış başlıklar", "Ortalanmış paragraf olarak"],
      ["Numaralı maddeler (1., a), • ile başlayan satırlar)", "Her biri ayrı paragraf olarak"],
      ["Kalın ve italik yazı, yazı boyutu", "Aktarılır"],
      ["Yazı tipi", "Tırnaklı yazılar Times New Roman, tırnaksız yazılar Arial olarak"],
      ["Sayfa yönü", "İlk sayfaya göre dikey ya da yatay"],
      ["Tablolar", "Düz metin satırlarına dönüşür"],
      ["Görseller, imzalar, kaşeler", "Aktarılmaz"],
      ["Sayfa numaraları, üst ve alt bilgi metinleri", "Sıradan paragraf olarak gelir; gerekirse editörde silin"],
    ]),
    "Kenar boşlukları PDF'ten okunmaz; UDF'de sol ve sağda 2,5 cm, üstte ve altta 2 cm boşluk kullanılır.",
  ]),
  ("Ne zaman bu araç, ne zaman başka bir yol?", [
    ("ul", [
      "**Elinizde Word aslı varsa** [Word'ü UDF'ye çevirin](/word-udf-cevirme/). Tablolar ve paragraflar daha temiz aktarılır.",
      "**Belge yalnızca okunacaksa** PDF'i UDF'ye çevirmeniz gerekmeyebilir. UYAP Vatandaş Portal'ın evrak gönderme hizmeti PDF'i de kabul edilen biçimler arasında sayıyor; ayrıntılar [UYAP'a dilekçe gönderme](/rehber/uyap-dilekce-gonderme/) rehberinde.",
      "**PDF çok büyükse** ve portal dosyayı kabul etmiyorsa önce [PDF küçültme](/pdf-kucultme/) aracını deneyin.",
    ]),
  ]),
 ],
}
