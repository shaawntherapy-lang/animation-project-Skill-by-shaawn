# Beş Taş, boyalı animasyon (35 sn, 1080x1920, 60 fps)

Fikir: tipide küçük filizi kanadıyla koruyan bir kızılgerdan. Beş renkli taş (beş tür seramid) duvarı kapatır; dışarıda kış sürer, içeride kuş ve filiz rahatlar. Duvar halkası kremin kavanoz ağzına dönüşür.

1. `gcek.sh`: kareler Google görsel aracıyla (Antigravity). `w0` tipi, `w4` kapalı duvar, `k0/k1` kuş (açık/kapalı göz), `k2/k4/k5` sabah kuşu (yukarı bakar, göz kırpar, filize bakar), `r2` yukarıdan, `e0` ürün zemini. Diğer pozlar ilk kare referans verilerek istenir, piksel hizası korunur.
2. Derinlik `bulut-kopuk/maske.py`, büyütme `bulut-kopuk/buyut.py`.
3. `film.py`: derinlikli kamera, rüzgâr, nefes ve titreme, pozlar arası akışla geçiş (`morf`), taşların uçuşu, kar, gölge, yansıma, ışık. `P.py` (krem filminin `post.py`'si): kar, gerçek kavanoz, canlı yazı.
4. `ses/sesmix.py`: gerçek rüzgâr, taş, kanat ve kızılgerdan ötüşü (Freesound CC0, `SES-KAYNAK.md`); kar tozu ve parıltı earshot.
5. `render.sh` (32 parça, 4 işlem) ve `birles.sh`.

Dersler: "yastık" gibi çizilen taşlar için "irregular angular fieldstones, NOT cushions" yaz, sayıyı say. Sahne geçişinde düz erime hayalet yapar; yumuşak halka maskesi (`halk`) temiz geçer.
Omni Flash: Chrome'daki Flow'a bulut oturumundan ulaşılamıyor; kullanıcı ElevenLabs, vidIQ ve Composio üzerinden istemedi.

## v2: doğal kuş (`kus.py`)

v1'de kuş, iki çizim arasında akışla eritiliyordu: gaga lastik gibi eğildi, baş kalkarken çift kafa göründü. Hayvan veya insan başını **asla çizimden çizime eritme**; kukla kur:
- Google'a "yalnız göz kapalı", "filiz yok", "kuş yok" diye piksel hizalı çizimler yaptır; kuşu zeminden ayır (`maske2.py`).
- Baş, göz merkezli sert döner, yalnız boyunda yumuşar. İki farklı baş çizimi, aynı göz konumu ve gaga açısında, göz kırpma anında değişir.
- Kuş hareketi: 0,1 sn'lik çabuk baş hareketi, sonra bekleme; göz kırpma 0,2 sn; titreme sürekli değil, dalga dalga; ayaklar sabit, karın nefes alır.
- Kapak gagaya doğru eğik inerse kuş kızgın görünür; dışa doğru eğik insin.
- `seri.py ad t0 t1 n x y w h`: hareketi yan yana karelerle denetler.

## 4K 120 kare (1 Ocak 2027)

- `4k/donustur.py`: `film.py`, `kus.py`, `P.py` dosyalarından 4K sürümünü üretir. Hareket ve ışık hesabı 1080 ölçüsünde kalır; doku, yazı, kar, kavanoz 2160x3840'ta çizilir. Kareler eski filmle aynı.
- `4k/cekim.sh`: 53 parça, 4 işlem, logo kapanışına geçiş, birleştirme. 4 çekirdekte yaklaşık 57 dakika (kare başına 2-5 sn). `numexpr` gerekir.
- Boyalı resimlerin aslı 4K değil (büyütülmüş); yazı, kar ve hareket gerçek 4K.
