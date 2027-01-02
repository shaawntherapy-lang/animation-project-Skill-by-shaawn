# Sihirli Maske

Fikir: aradığı maske gökten süzülüp yüzüne oturur, gözleri dinlenir, maskenin beyazı dört ürüne dönüşür.

- Akış: 0-5 sn yazı ve göz kırpma, 5-7 sn maske iner, 8 sn gözler kapanır, 10-12 sn beyaz kumaşın içinden ürün sahnesi, 11,7-18,3 sn Hiyalüronik, Kolajen, Cica, Aloe (eşit aralık), 18,5 sn dördü birlikte; 23,9 sn biter. Story olarak paylaşılacağı için logo kapanışı yok (kullanıcı isteği); yazılar üst 270 ve alt 340 pikselin dışında (1080x1920).
- `hazirla.py` hizalı üç kareyi (çıplak, maskeli, gözler kapalı) ve dört kutu fotoğrafını haritalara çevirir; `film.cpp` her kareyi çizer; `cekim.sh` 4K 120 kare; `ses.sh`; `bitir.sh`.
- Kişi kareleri, ürün fotoğrafları ve müzik depoda yoktur.
- Son sürüm (kullanıcı isteği): `FOTO=1`. Başta 4 sn sabit maskeli fotoğraf, sonra ürünler; film 624. kareden (5,2 sn) başlar, 18,65 sn sürer.
