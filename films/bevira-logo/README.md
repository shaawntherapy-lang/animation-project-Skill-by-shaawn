# Bevira logo kapanışı (10,2 sn, 1080x1920, 60 fps)

Her Bevira videosunun sonuna eklenir. Hazır dosya: `bevira-logo.mp4`

    bash films/bevira-logo/ekle.sh film.mp4 cikis.mp4 [gecis_sn] [film_bitis_sn]

`film_bitis_sn`: film kendi sonunda kararıyorsa kararmanın başladığı an. Konuşma geçişten önce bitmiş olmalı.

**Hikâye:** Şafakta gül tarlası, arkada karlı Erciyes (bkz. `films/erciyes`; logo gelince sise çekilir). Bir el gülleri okşayıp geçer; dokunduğu yerden bir filiz yükselir, iki yaprağı eğreltiotu gibi açılıp logonun kalbini oluşturur. Kalpten düşen çiy damlası suda halka yapar. Altı gül yaprağı BEVIRA'nın altı harfine dönüşür. Slogan: "Reveal Your Nature, Glow"; "Glow" altın gibi ışıldar.

| Saniye | Olay |
|---|---|
| 0–3,1 | el gülleri okşar, polen ve yapraklar uçuşur |
| 1,0–2,5 | filiz yükselir |
| 2,1–3,9 | iki yaprak açılır, kalp kapanır |
| 4,1 / 5,3 | ses: "Bevira" / "Organics" (İngilizce okunuş) |
| 3,7–5,5 | BEVIRA; 4,9–6,1 ORGANICS ve çizgiler |
| 6,4–7,9 | ses ve yazı: "Reveal Your Nature" |
| 7,9–8,7 | "Glow" yalnız yazı olarak belirir ve ışıldar (söylenmez); 10,2'ye kadar bekleme |

Son logo, verilen logo dosyasının maskesidir (şekil ve renkler: zeytin 105,108,62; bordo 109,13,31).

**Yeniden üretim:** kareler Google görsel aracıyla (`uret.sh`), `logo.py` → `iskelet.py` → `buyut.py` → `el.py` → `hazirla.py` → `g++ -std=c++20 -O3 -march=native -ffast-math -fopenmp -DGLX=777 src/logo.cpp -o logo` → `ses.sh` → `render.sh`. Betikler `/home/user/logo` yolunu kullanır; `maske/` içindekiler oraya, `kare/` ve `ses/` aynı adla kopyalanır. Harf merkezleri: `veri/harf.txt` = `256 370 496 601 693 828`.
