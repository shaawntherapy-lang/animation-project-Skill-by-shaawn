# "Bu sahne nasıl yapıldı?": marka filminin hazırlanış videosu (yaklaşık 32 sn, dikey, 60 fps)

Marka filminin son sahnesi Blender'da baştan kurulur ve gerçek Blender arayüzünde kaydedilir. (Asıl film kod ve fotoğrafla yapıldı; bu sahne bu video için yeniden kuruldu.)

- `sahne2.py` sahne kütüphanesi (gül, altın tel, gül ağacı, çay tarlası, taş zemin, dokuz ürün). Ürünler sitedeki gerçek fotoğraflardan: siluet döndürülür, etiket önden yansıtılır.
- `b1..b9.py` bölümler, `cek.sh` kaydeder (Blender `--enable-event-simulate`, xvfb), `hepsi.sh` hepsini sırayla çeker ve çökerse yeniden dener.
- `son.py` son Cycles render, `buyut.py` büyütme, `kurgu.py` kurgu, `sesyap.py` ses.
- Klik sesi baştan sona sürer: `klik.py` altı gerçek fare kaydından (Freesound, CC0) dilim keser ve tek bir kare listesi üretir. Aynı liste hem sesi hem ekrandaki halkaları sürer.
- Gerekenler: `films/un-blender` içindeki `model.py`, `motor.py`, `bak.py`.
- Ders: `ncnn.Mat(dizi.copy())` geçici diziyi tutmaz; bellek boşalınca kare bozulur. `ncnn.Mat(dizi).clone()` kullan ve büyütmeden sonra her kareyi kaynağıyla karşılaştır.
- `urunr.py`: yalnız ürün bölgesini tam çözünürlükte yeniden çizer (kare başına yaklaşık 25-35 sn); `buyut.py` bunu büyütülmüş karenin üstüne oturtur. Küçük etiket yazısı böyle okunur, büyütme tek başına yetmez.
- `dik.py`: ara kare üretimini üç parçada koşturup diker.
- Ders: son kareyi rendera başlamadan denetle; kamera ilerledikçe kenardaki ürün taşabilir. Klik katmanı müzikten önce dengelenir, AAC sonrası tepe ayrıca ölçülür.

## v2 (kullanıcı isteği)

- Son: Blender karesi, un paketi paketin üstüne gelecek şekilde büyür; altın halkadan yayılan ışıkla **gerçek filme** dönüşür ve filmin kendi sesi ve sahnesiyle biter (`kurgu.py` içinde `donus`; yazısız kareler `kuyruk_yazisiz.js`).
- Klik yalnız imleç ekrandayken duyulur, saniyede yaklaşık 5; halka ve ses aynı listeden (`klik.py`). Eski sürümde saniyede 20 idi, yorucu bulundu.
- Yapım 1,38 kat yavaş, imleç ara değerle akıcı (`yavas.py`).
- **Kural:** Blender kamera arkası videoları render görüntüsüyle değil, asıl filmden bir sahneyle kapanır.
