# Grafik Vitrin: Bevira'nın 13 ürünü, 25 sn

Stil: `CLAUDE.md` "Grafik Vitrin" (örnek reel DhkLFaDxqCE). 1080x1920, 60 fps, 120 vuruş/dk; bütün kesmeler vuruşta.

| Sn | Sahne | Ürün |
|---|---|---|
| 0-3 | şişme 3B harfler, ip | Yağlı Gül Suyu |
| 3-6 | renk kartları | köpük, tonik, göz kremi |
| 6-8 | sohbet ekranı | hyalüronik ampul, ceramide krem |
| 8-10 | şipşak foto | serum, ampul, göz kremi, krem |
| 10-13 | kaydırmalı telefon | dört maske |
| 13-16 | kollu makine | serum, gül yağı, un |
| 16-18 | düz renk, beyaz siluet | köpük, gül suyu |
| 18-20,5 | biniş kartı | Isparta, Yozgat, Jeju |
| 20,5-25 | hepsi + logo | 13 ürün |

- Görseller Google (Antigravity, `istek.sh`), ürünler gerçek fotoğraftan (`urun1.py`, `urun2.py`).
- `don.py`: şişe kendi ekseninde döner; ışık ve cam yerinde kalır, yalnız etiket silindirde kayar.
- `foto.py`: ürünü flaşlı fotoğrafa sert gölge ve grenle yerleştirir.
- `index.html`: bütün film, `CIZ(t)`. `cek.js` kare veya film çeker; hareket bulanıklığı 4 ara kare, hızlı geçişte 10 (`film2.sh`). `birlestir.py` ekler.
- Ses: müzik ElevenLabs; pop sesleri "Pop 2" (greenvwbeetle, CC0), deklanşör "Camera Shutter" (roachpowder, CC0); kalanı earshot.

## v2: yeni açılış (27 sn)

- İlk 5 sn (`index2.html`): Bevira Organics logosu, "ürünlerimiz", "parmağını oynat / swipe your finger", ok.
- Sağ alttan giren başparmak çizgisi örnek reel'deki gibi: dört duruş (`BP`) arasında nokta nokta geçer, her saniye bir kez geçer (ürünlerin değişim hızı); harfler ve ok aynı `A` değerini izler. Son sallanış ekranı sola süpürür, film başlar.
- `film3.sh` açılışı (`r/`), `birlestir2.py` açılışı eski filmin 3. saniyesinden sonrasına ekler, `sesmix2.py` sesi 2 sn kaydırır.
- 4K 120 kare: `film4k.sh` (`cek4k.js`, sayfa 2 kat büyük çizilir; büyütme değil). Parçalar HEVC, sonda kopyalanarak eklenir.

## v4: tek ritim (32 sn)

- `index3.html`: parmak ve bütün görsel değişimleri aynı 0,8 sn aralıkla (`PD`), aynı 0,46 sn sürede (`2*HD`) ve aynı eğriyle (`gec`) geçer. Değişim anları `C(k)`, 26 ürün anı; her ürün kapanıştan önce en az iki kez görünür.
- Müzik 75 vuruş/dk, ölçülen vuruş 0,800 sn. Ses: `sesmix3.py`. Çekim: `film4v4.sh`, ekleme: `son4v4.sh`.

## v6: gül tarlası kapanışı (40,2 sn)

- `index5.html`: rafın üstündeki logo ve slogan kaldırıldı; aynı şey kapanışta geliyor. Ürünler 28,5'te tamam, 30,0'da kapanışa 1,35 sn yumuşak geçiş.
- `film4v6.sh`: yalnız son parçaları ve geçişi yeniden çizer, gerisi v5'ten kopyalanır. `sesmix4.py`: logonun parıltı sesi çıkarıldı.
