# Sekiz Katman

25 sn'lik dikey Reel (1080×1920, 60 fps): EcoBe Hyaluronic Acid Boosting Ampoule. Bütün görüntü C++ ile, CPU'da ışın izlemeyle çizilir.

1. `doku.py`: ürün fotoğrafından etiketi (`ink`) ve ışığı (`base`) ayırır.
2. `clang++ -std=c++20 -Ofast -march=native film.cpp -o ../../outputs/bevira/sekiz/film`
3. `render.sh <outputs/bevira/sekiz>`: 1500 kare, 20 parça, kaldığı yerden devam eder.
4. `yazi.py`: yazılar, logo, son geçiş. `--test 1.3,12.1` tek kare dener.
5. `ses.sh <çıktı.mp4>`: müzik ve su sesleri.

Su hattı kırılması fikri: [cpp-3d-styles](https://github.com/petergpt/cpp-3d-styles) #330 "Waterline fragrance", MIT lisansı. Kod bu film için yeniden yazıldı.
