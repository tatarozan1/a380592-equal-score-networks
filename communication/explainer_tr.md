# Bir puan, bütün ligin ağını değiştiriyor

12 takımlı çift devreli 3–1–0 matematiksel lig modelinde tüm takımların aynı belirli puanla sonlanması koşuluna bakıyoruz. Beraberlikleri kaldırıp kesin sonuçlu maçlarla takımları bağlayalım:

- 23 puanda, tüm takımların aynı ağda bağlı olması %29,0862; yönler korununca da %29,0862.
- 24 puanda, yönsüz bağlılık %99,9992; karşılıklı yönlü erişim ise yalnız %4,1704.

![Bir puan, zayıf bağlılığı artırırken güçlü yönlü bağlılığı düşürüyor.](one_point_network.png)

Bunlar kesin sayım sonuçları. Sabit devre sayısı ve takım sayısı büyürken ilk puan dilimindeki bağlılık sıfıra, ikinci dilimindeki zayıf bağlılık bire gider; ikinci dilimde güçlü bağlılık üstel azalır. Bir puan, yalnız ihtimalleri değil, ağın küresel yapısını değiştirir. Model gerçek futbol tahmini veya nedensellik iddiası değildir.

## Bir puan, birbirinden bağımsız görünen iki maçın ilişkisini tersine çevirebilir mi?

**Bu matematiksel lig modelinde evet.** A–B ve C–D maçlarını düşünelim. Dört takım birbirinden farklı. Galibiyet 3, beraberlik 1, mağlubiyet 0 puan. Yedi takımın her biri diğerleriyle iki kez oynuyor. Bütün olası maç sonucu dizilerini eşit olasılıklı kabul ediyoruz. Ardından yalnızca yedi takımın da aynı belirli puanla bitirdiği sezonları ele alıyoruz.

Herkes **13 puanda** bitirdiyse A–B'nin berabere olduğunu öğrenmek, C–D'nin beraberlik ihtimalini %83,33'ten %84,07'ye yükseltiyor. Herkes **14 puanda** bitirdiyse aynı bilgi bu ihtimali %66,67'den %66,35'e düşürüyor. Bunlar simülasyon değil, tam sayımdan elde edilmiş oranlar. Etkiler küçük ama işaretleri ters.

![Yedi takımlı çift devreli 3-1-0 lig modelinde 13 puan şartında beraberlik ihtimalindeki değişim +0,737, 14 puan şartında −0,314 yüzde puan.](one_point_reversal.png)

### Birbirinden farklı maçlar neden ilişkili?

Bütün maçlar puan tablosunu oluşturuyor. Her takımın aynı belirli puanda bitirmesi şartı, ortak takımı olmayan maçların bile olası sonuçlarını birbirine bağlıyor. Her takım bütün maçların berabere bittiği puanın bir üstünde yer aldığında, takım başına tam bir galibiyet ve bir mağlubiyet zorunlu. İki puan üstünde ise bu kayıt katılığı ortadan kalkıyor. Matematiksel ispat, birkaç maç sonucunu değiştirirken gereken toplam puanları koruyan dönüşümleri karşılaştırıyor ve işaretin neden değiştiğini nicel olarak gösteriyor.

Bu, bir stadyumdaki golün diğer stadyumdaki sonucu etkilediği iddiası değil. Puanların eşit ve belirli olması şartının yarattığı bir ilişki. 13 ve 14 puanlı durumlar farklı sezon kümeleridir.

### Yedi takımdan ötesi

n takım, her rakip çifti arasında k ayrı maç için k(n−1)+1 ve k(n−1)+2 ortak puan dilimlerini karşılaştırıyoruz.

İlk dilimde n≥4 için iki ayrık maçın beraberlikleri arasında pozitif kovaryans vardır. İkinci dilimde n≥2048k² için bu kovaryans negatiftir. Tek devreli lig için n≥72, çift devreli lig için n≥500 daha güçlü yeterli eşiklerdir. İlgili eşik sağlandığında ortak puandaki bir artış ilişkinin işaretini tersine çevirir. Bu sınırların mümkün olan en küçük değerleri olduğunu veya her n≥7 için geçerli olduklarını ileri sürmüyoruz.

### Bir başka sürpriz: iki farklı döngü yasası

Çift devreli ligde mümkün olan en düşük ortak puanın bir üstünde (2n−1) her takımın tam iki kesin sonuçlu maçı vardır: bir galibiyet, bir mağlubiyet. En yüksek ortak puanın bir altında (3n−4) ise her takımın tam iki beraberliği vardır.

Yalnızca bu seyrek maçları bağlantı olarak çizdiğimizde, iki durumda da her takımın iki bağlantısı olur. Alt uçta yönlü galibiyet-mağlubiyet döngüleri, üst uçta yönsüz beraberlik döngüleri oluşur. Buna rağmen iki belirli takımın aynı bağlantılı bileşende olma olasılığı, takım sayısı büyüdükçe, alt uçta 1/2'ye, üst uçta 2/3'e yaklaşır. Bunlar limitlerdir; 13 ve 14 puanın karşılaştırmasıyla aynı deney değildir.

![İki ayrı uç puan dilimi: alt uçta kesin sonuçlu maçların döngüsünde aynı bileşen olasılığı 1/2'ye, üst uçta beraberlik döngüsünde 2/3'e yaklaşmaktadır.](two_endpoint_cycles.png)

Ayrıca 14 takımlı çift devreli ligde, tüm olası ortak puanlar üzerinden eşit puanla sonuçlanan sezonların sayısı tam olarak 22252127440922723671484140835914794066918317347642809342617636913730129. Eray Zeki Sah'ın yayımladığı bağımsız hesap da aynı 71 basamaklı tamsayıyı veriyor. Sayının ilk kez tarafımızca bulunduğunu ileri sürmüyoruz; odaklandığımız katkı bu örneğin arkasındaki matematiksel yapı.

## İncelemek isteyenler için

[Araştırma notu](../paper/one-point-changes-the-network.pdf), [teknik ek](../paper/equal-score-league-enumeration.pdf) ve [kanıt dosyalarının açıklaması](../evidence/README.md) mevcut. Yedi takımlı örneğin sayılarını verilen kısa betikle kontrol etmek mümkün. Çalışmanın ispatları, kodu, metni ve teknik denetimleri yapay zekâ desteğiyle hazırlanmıştır. İnsan hakem değerlendirmesi yapılmış bir yayın veya gerçek futbol tahmini değildir. Tarihsel öncelik iddiası yoktur.
