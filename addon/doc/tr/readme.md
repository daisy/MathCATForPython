# MathCAT

*Bu sayfa makine çevirisiyle (yapay zekâ ile) çevrilmiştir ve henüz bir çevirmen tarafından kontrol edilmemiştir. Asıl metin [İngilizce sürümdür](https://github.com/daisy/MathCATForPython/blob/main/readme.md).*

* Yazar: Neil Soiffer
* NVDA uyumluluğu: 2025.1 veya sonrası. Tek bir eklenti hem 32 bit hem de 64 bit NVDA ile çalışır.
* [Kararlı sürümü (0.7.7)][1] indir
* [Sürüm adayını (0.7.9-rc.1)][2] indir

MathPlayer artık desteklenmediği için MathCAT, MathPlayer'ın yerini alır. MathCAT, MathML'den konuşma ve braille üretir. MathCAT'in matematik için ürettiği konuşma, daha doğal duyulması için prozodi ile zenginleştirilir. Konuşmada MathPlayer ile aynı komutlar kullanılarak üç modda gezinilebilir. Ayrıca gezinme düğümü braille ekranda gösterilir.

Desteklenen diller: Çince (Basitleştirilmiş), Çince (Geleneksel), İngilizce, Fince,
Fransızca, Almanca, Yunanca, Macarca, Endonezce, Japonca, Norveççe, Farsça, Lehçe,
Portekizce (Brezilya), Rusça, İspanyolca, İsveççe ve Vietnamca.

Desteklenen braille kodları: Nemeth, UEB Teknik, CMU (İspanyolca/Portekizce)
ile Fransızca, Rusça, İsveççe ve Vietnamca braille kodu standartları.
ASCIIMath ve LaTeX matematik gösterimleri için Almanca/Avusturya braille kodu standartları da desteklenir.

Diğer dillere ve braille kodlarına çeviriler devam etmektedir.

MathCAT'te konuşmayı, gezinmeyi ve braille'i denetleyen çeşitli ayarlar vardır.
Bunların çoğu MathCAT ayarları iletişim kutusunda (NVDA Tercihler menüsünde) ayarlanabilir.
Bu ayarlar hakkında daha fazla bilgi için [MathCAT belgelerine](https://nsoiffer.github.io/MathCAT/users.html) (İngilizce) bakın.
Belgelerde [MathCAT'teki tüm gezinme komutlarını listeleyen bir tabloya](https://nsoiffer.github.io/MathCAT/nav-commands.html) bağlantı vardır.

Not: MathCAT, MathML'den konuşma ve braille üreten genel bir kitaplıktır. NVDA dışında başka yardımcı teknoloji projelerinde de kullanılır. MathCAT projesi hakkında genel bilgi için [MathCAT belge sayfasına](https://nsoiffer.github.io/MathCAT) bakın.

MathCAT'i kimler kullanmalı:

* Desteklenen dillerden veya braille kodlarından birini kullananlar.
* Yüksek kaliteli Nemeth braille'e ihtiyaç duyanlar (MathPlayer'ın Nemeth'i, liblouis'in Nemeth üretimine dayanır; bu üretimde teknik olarak düzeltilmesi zor bir dizi önemli hata vardır).
* Ses olarak Eloquence kullananlar.
* Etiketleme (tagging) açık olarak LaTeX'ten üretilmiş PDF veya HTML belgeleri okuyanlar. Bu belgeler, yazarın amacını ifade etmek için yeni bir MathML özelliğini kullanır; bu da konuşmayı iyileştirebilir.

MathCAT'i kimler KULLANMAMALI:

* Access8Math'i tercih eden herkes (konuşma veya diğer özellikler için).

## MathCAT Güncelleme Günlüğü

### Sürüm 0.7.9 (sürüm adayı 1)

Bunlar 0.7.7 sürümünden bu yana yapılan değişikliklerdir.

#### Kullanıcılar için öne çıkanlar

* **Konuşma**
  * Yeni diller: **Japonca**, **Basitleştirilmiş Çince** ve **Farsça**
  * **İspanyolca**, **Norveççe**, **Rusça**, **Lehçe**, **Macarca** ve **İsveççe** için büyük güncellemeler
  * Birimler ve para birimleri çok daha iyi tanınır ve okunur
  * Uzun bölme ve alt alta toplama/çıkarma tüm dillerde okunur
* **Braille**
  * 2022 Nemeth kodu örnekleriyle kontrol edilmiş çok sayıda **Nemeth** düzeltmesi
  * **UEB**, en son Guidance for Technical Material (GTM) sürümüne güncellendi
  * Çok daha iyi **CMU** kapsamı
  * El yazısı (script) harfler tüm braille kodlarında düzeltildi
* **Gezinme**
  * Denklem sistemlerinde her seferinde bir denklemde gezinilir
  * Hiçbir şey söylemeyen öğeler atlanır
  * Uzun bölmede ve alt alta işlemlerde basamak, satır ve sütun bazında gezinilebilir
* **NVDA eklentisi**
  * **Dil: Otomatik** artık her ifadenin dilini ayrı ayrı bulur
  * Matematik braille'i yerinde güncellenir
  * NVDA'nın **beta** kanalında yayınlandı
* **Güvenilirlik**
  * Çok büyük veya çok iç içe geçmiş matematik artık MathCAT'i kilitleyemez veya çökertemez

Bu ve önceki sürümlerin tüm ayrıntıları için [İngilizce güncelleme günlüğüne](https://github.com/daisy/MathCATForPython/blob/main/readme.md#mathcat-update-log) bakın.

[1]: https://github.com/daisy/MathCATForPython/releases/download/V0.7.7/MathCAT-0.7.7.nvda-addon
[2]: https://github.com/daisy/MathCATForPython/releases/download/rc-0.7.9/MathCAT-0.7.9.nvda-addon
