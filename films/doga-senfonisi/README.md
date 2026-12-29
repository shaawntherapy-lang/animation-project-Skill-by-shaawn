# Doğanın Senfonisi: Bevira marka reklamı (35 sn, dikey)

Tek fikir: doğa bir orkestra. Gülün üstündeki karışık altın tel ilk büyük vuruşta düzelir, güllerden ağaç olur, sonra her malzemeden geçip bütün ürünleri tek halkada toplar. Tel gerçek müziğin şiddetiyle titrer.

- Araç: HyperFrames 0.10.80 (HTML + GSAP) + kendi WebGL2 motorumuz (`motor.js`). Fotoğraflar Google görsel aracı, ses ElevenLabs, ürünler sitedeki gerçek fotoğraflar.
- Sıra: `is1.sh` (kareler) → `bstart.sh` (büyütme) → `kes.py`, `kes2.py` (ürün kesme) → `hazir.py` (derinlik, maskeler, yaprak atlası, müzik zarfı) → `yazi.py` (canlı yazılar) → `dene.js` (hızlı kare denemesi) → `hf check` → `hf render` → `sesmix.py`.
- Logo sesi ayrı müzikle değil, aynı senfoninin son akoruyla karışır; logo görüntüsü `films/bevira-logo`.
- 11 efekt: derinlikle kabartma, fraktal ağaç, alfa maskeli yaprak/ürün, prosedürel sis ve toz, yumuşak gölge, ortam gölgesi, düzlemsel yansıma, akış haritası (bulut, buhar), parçacık, ışık huzmesi, ışıma+bloom.
- Ders: geçişte keskin turuncu kenar ateş gibi durdu; doğal markada geniş, krem renkli sis geçişi kullan. Ürün alanını alfa kanalında işaretle ki huzme ve bloom etiketi soldurmasın. Tel ve yaprak etiketin önünden geçmesin.
- v3 (kullanıcı isteği): son cümle "Vücudunla uyum içinde"; şişe etiketi "Yağlı Gül Suyu" (`films/etiket-duzeltme`); buğday sahnesinin ufkunda Erciyes (`dag.py`, `films/erciyes` içindeki kuzeybatı görünüşü). Yalnız değişen kareler `kuyruk.js` ile çekildi, `birlestir3.sh` birleştirdi.
- Ders: bulut akışı göğü kaydırırken ufuktaki dağı da kopyalar; gök maskesini dağın çevresinde 135 piksel genişlikle kapat.
