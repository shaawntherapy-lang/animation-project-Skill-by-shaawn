# Bulut Köpük

EcoBe Jeju Green Tea Foam Cleanser, 25 sn, 1080x1920, 60 fps. Stil: Rüya Gibi Yaz Animesi.
Fikir: "Ya bulutlar köpük olsaydı?" Kamera buluta girer, bulut avuçta köpüğe dönüşür.

1. `gcek.sh`: kareler Google görsel aracıyla (Antigravity) üretilir; `kare/` hazır kareler (JPG, kod PNG bekler).
2. `maske.py`: derinlik ve kişi maskesi. `buyut.py`: anime büyütme (Real-ESRGAN).
3. `hazirla.py`: haritalar, gerçek ürün fotoğrafı, yazılar. 4. `src/film.cpp`: hareket ve efektler. 5. `ses.sh`, `render.sh`.

11 efekt: displacement (su, köpük), fraktal çay dalı (7-12 sn), alfa maske (yaprak, ürün, köpük), prosedürel doku (kabarcık filmi, bulut gölgesi), yumuşak gölge (arazi, taş), temas koyuluğu (ürün altı), düzlemsel yansıma (15 sn sonrası), akış haritası (bulut, su), parçacık (kabarcık, yaprak, polen), hacimsel ışık, bloom.

## v2 (35 sn, `src/film2.cpp`)

- Daha sakin kurgu: geçişler yaklaşık 1,5 sn, buluta giriş yaklaşık 3 sn.
- Daha çok hareket: kadın elini şapkasına götürür (4 çizim), yüzünü ovar, gözünü açıp gülümser, suyu avuçlar; martılar, kapanan eller. Kol, kollu ve kolsuz karenin farkından ayrı katmana kesilir (`kol.py`) ve dirsekten döner.
- Canlı altyazı: her Türkçe kelime sesle birlikte doğar, parlar, salınır, kabarcık olup uçar; altında küçük İngilizce. Kelime zamanları `hazirla2.py` içinde.
- Anlatım, müzik, efekt: `ses2.sh`. Ses dosyaları depoda yok.

Anlatım: "Bazen gökyüzüne bakıp düşünüyorum… Ya bulutlar, köpük olsaydı? / Biraz su… Ve avucunda, yumuşacık bir bulut. / İçinde, yeşil çayın yaprağı… kökü… ve tohumu. / Cildini nazikçe temizler. / Sonra ılık suyla, usulca durula. / Az karmaşa… Daha çok özen."

## v6 (44 sn)

Son cümle ("Az karmaşa… Daha çok özen.") yazı ve ses olarak çıkarıldı; ürün sahnesinde ad söylenir: "Jeju Green Tea Foam Cleanser" (İngilizce); slogan yalnız logo kapanışında. Film kararmadan logo kapanışına geçer. `altyazi3.py` yalnız altyazıyı yeniler, `render3b.sh` yalnız son bölümü çizer (`film3`: `src/film2.cpp` derlemesi).
