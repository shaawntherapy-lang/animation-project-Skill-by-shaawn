# Beş Taş: EcoBe Ceramide Cream (yaklaşık 35 sn, dikey, 60 fps)

> Boyalı animasyon sürümü (kızılgerdanlı): [`animasyon/`](animasyon/README.md).

Tek fikir: cilt bariyeri bir taş duvardır. Tipi duvardaki boşluktan girer; beş farklı taş (beş tür seramid) kardan kalkıp boşluğu kapatır. Dışarıda kış sürer, içeride filiz durulur. Yukarıdan bakınca taş halka, kremin kavanoz ağzına dönüşür.

- Sahne: Blender 5.2, Cycles (işlemci). `sahne.py` kurar, `still.py` tek kare dener, `ren.py -- i n thread` seyrek kareleri çizer (önce kaba, sonra ara kareler).
- Kareler: `ara.sh PLAN FPS` büyütür (realesr-animevideov3) ve 60 fps'e tamamlar. `post.py` birleştirir: kar, akan kar, huzme, ışıma, gerçek ürün, canlı yazı.
- Ses: `sesmix.py`. Anlatım ve müzik ElevenLabs; rüzgâr, kar ve taş sesleri earshot (ElevenLabs değil).
- Varlıklar: Poly Haven (CC0) namaqualand_boulder_02..06, snow_02, worn_rock_natural_01, snow_field HDRI. Ürün: sitedeki gerçek fotoğraf (`kesk.py`).
- Ürün eşlemesi: halkanın eğimi (yaklaşık 28°) kavanoz ağzının eğimiyle aynı seçildi; erime bu yüzden dikişsiz.
- Ders: 720x1280 kare 95 sn sürdü; 540x960 + 12 örnek + büyütme 28-45 sn. Kar ve sis bu farkı gizler.
