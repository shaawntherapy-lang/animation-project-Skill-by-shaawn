# Bin Yıllık Dokunuş — Atalık Akkunduz Buğdayı Unu

36,4 sn film + Bevira logo kapanışı, 1080x1920, 60 fps. Stil: **Gerçekçi Doğa Filmi** (fotoğraf gerçekliğinde, sığ alan derinliği, ince beyaz harf harf yazı).

**Fikir:** Bir el buğdayı okşar; bir tane düşer, taş değirmende una dönüşür. Un bulutu açılınca paket görünür, üzerindeki resim canlanır ve gerçek değirmene dönüşür.

| Saniye | Sahne |
|---|---|
| 0–10 | Arkada Erciyes (bkz. `films/erciyes`). Tarla: el başaklara dokunur, sap eğilir ve yaylanarak döner |
| 10–16 | Tek başak; tane kopar |
| 16–23 | Kamera taneyle değirmene iner; taş döner, un ve kepek dökülür |
| 23–28,9 | Un bulutu açılır, paket; etiketteki çark dönmeye başlar |
| 28,9–36,4 | Kamera etikete dalar, çizim gerçek değirmen olur |

**Teknik:** Bütün renkler doğrusal ışıkta. Başaklar mavi fondan kesilmiş gerçek fotoğraflar (beş çeşit, 21 derinlik katmanı, her biri kendi bulanıklığında). Taşın üst yüzü eğik daire izdüşümünden açılır, ışık ile taş dokusu ayrılır: oluklar döner, güneş lekesi yerinde kalır. Çark da aynı yolla düz açılır, su altındaki kollar görünen kollardan tamamlanır. Paketin yazıları ürün fotoğrafının kendisidir, yeniden çizilmez.

**Sıra:** `istek1-5.sh` (Google görselleri) → `buyut.py` → `hazirla1.py w|g|h`, `tas.py`, `cark.py`, `degirmen.py k2 et`, `paket.py`, `levha.py` → `yazitipi.py`, `altyazi.py` → `src/film.cpp` derle → `ses.sh` → `parca.sh 0 43` → `birlestir.sh`.

Görseller yalnız Google'dan, hareket kendi C++ kodumuzdan, sesler ElevenLabs'ten. Ses dosyaları depoya konmaz.
Söylenen bilgiler markanın hikâyesindeki ve sitesindeki ifadelerle sınırlı (Yozgat Devecipınar, ilaçsız, taş değirmen, kepeği ayrılmadan, laboratuvar analizi). "Şifa" denmez.

**Kapak:** `kapak/` (kullanıcı isteğiyle ChatGPT çizdi, `istek.txt`; paket ve logo `otur.py` ile gerçek dosyalardan üstüne oturtuldu).
