# Beş Taş, boyalı animasyon (35 sn, 1080x1920, 60 fps)

Fikir: tipide küçük filizi kanadıyla koruyan bir kızılgerdan. Beş renkli taş (beş tür seramid) duvarı kapatır; dışarıda kış sürer, içeride kuş ve filiz rahatlar. Duvar halkası kremin kavanoz ağzına dönüşür.

1. `gcek.sh`: kareler Google görsel aracıyla (Antigravity). `w0` tipi, `w4` kapalı duvar, `k0/k1` kuş (açık/kapalı göz), `k2/k4/k5` sabah kuşu (yukarı bakar, göz kırpar, filize bakar), `r2` yukarıdan, `e0` ürün zemini. Diğer pozlar ilk kare referans verilerek istenir, piksel hizası korunur.
2. Derinlik `bulut-kopuk/maske.py`, büyütme `bulut-kopuk/buyut.py`.
3. `film.py`: derinlikli kamera, rüzgâr, nefes ve titreme, pozlar arası akışla geçiş (`morf`), taşların uçuşu, kar, gölge, yansıma, ışık. `P.py` (krem filminin `post.py`'si): kar, gerçek kavanoz, canlı yazı.
4. `ses/sesmix.py`: gerçek rüzgâr, taş, kanat ve kızılgerdan ötüşü (Freesound CC0, `SES-KAYNAK.md`); kar tozu ve parıltı earshot.
5. `render.sh` (32 parça, 4 işlem) ve `birles.sh`.

Dersler: "yastık" gibi çizilen taşlar için "irregular angular fieldstones, NOT cushions" yaz, sayıyı say. Sahne geçişinde düz erime hayalet yapar; yumuşak halka maskesi (`halk`) temiz geçer.
Omni Flash: Chrome'daki Flow'a bulut oturumundan ulaşılamıyor; kullanıcı ElevenLabs, vidIQ ve Composio üzerinden istemedi.
