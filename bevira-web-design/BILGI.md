# Bevira hakkında bilinenler

2 Ocak 2027'de derlendi. Ürün bilgisinin tamamı: `../films/URUNLER.md`. Sitedeki ham ürün metinleri: `site-metinleri.txt` (28 Aralık 2026).

## Marka

- Site: https://bevirabeauty.com/ · Instagram: @bevira_organics
- Kore cilt bakım felsefesi ile Türk/Akdeniz güzellik geleneğini birleştirir. Az ürünlü, sade bakım.
- Sitedeki cümle: "Where nature meets innovation, and tradition becomes the future of beauty."
- Slogan: **Reveal Your Nature, Glow**
- İki ürün grubu: kendi ürünleri (Yağlı Gül Suyu, Saf Gül Yağı, Atalık Akkunduz Unu) ve Kore'den EcoBe serisi (6 bakım ürünü, 4 maske).

## Görsel dil

| Ne | Değer |
|---|---|
| Logo yeşili | `#6b7140` |
| Logo bordosu | `#6e0e20` |
| Sitede ve filmlerde kullanılan yazı tipi | Jost (Google Fonts, Türkçe harfleri tam) |
| Hava | sakin, doğal, temiz, bol boşluk; gül tarlası, sabah ışığı, su |

Ürünlerin kendi renkleri (sayfada vurgu rengi olabilir): köpük açık yeşil, toner su yeşili, C serumu açık sarı, hiyalüronik ampul açık mavi, seramid krem şeftali, peptit göz kremi pembe.

**Dikkat, üç ayrı logo var:** Instagram ve filmlerde kalp + "BEVIRA ORGANICS"; sitede kalp + "BEVIRA BEAUTY"; gül suyu ve gül yağı şişelerinde "b" harfli "bevira beauty". Tasarıma başlarken sitede hangisinin kullanılacağını kullanıcıya sor.

## Şimdiki site (2 Ocak 2027'de bakıldı)

- Altyapı **T-Soft** (Türk e-ticaret paketi), Tailwind 3.4. Sepet, ödeme ve üyelik T-Soft'ta. Yeni tasarımın oraya nasıl konacağı (tema, özel HTML alanı) **henüz bilinmiyor**; panele erişim gerekir.
- Menü: Shop (Turkish Local, Skincare, Face Mask, Deodorant / Parfume, Healthy), About, Contact.
- Ana sayfa: 3 büyük banner (1350x450), altında "Yeni Ürünler" listesi, 13 ürün.
- Fiyat ve stok değişir; her zaman canlı siteden oku.

Görülen eksikler:

- Ana sayfanın başlığı (`<title>`) boş ve sayfada `<h1>` yok. Google için önemli.
- Ürün sayfalarının bir kısmı İngilizce ve Türkçe karışık; menü İngilizce, düğmeler Türkçe.
- Yağlı Gül Suyu fotoğrafındaki etikette yanlışlıkla "Yağlı Cilt Suyu" yazıyor (şişenin düzeltilmiş görseli burada var).
- "Deodorant / Parfume" menüde var; ana sayfada o gruptan ürün görülmedi.
- Kendi üç ürünün sayfasında kullanım tarifi yok.

## Elimizdeki görseller

- `gorseller/urun/`: 13 ürünün hepsi, arkası saydam, WebP. Sayfada doğrudan kullanılabilir. Boyları 760-1300 piksel: dev boy kullanımda yetmeyebilir.
- `gorseller/logo/`: `bevira-organics.png` (1055x1055) ve `sitedeki-logo.png`.
- `bash foto-indir.sh`: sitedeki 19 büyük ürün fotoğrafını indirir.
- `bash ../scripts/ecobe-foto.sh`: EcoBe'nin resmî fotoğrafları.
- Filmler depoda değil (büyük dosyalar). Logo kapanış videosu depoda: `../films/bevira-logo/bevira-logo.mp4`.
- Hazır filmler (sayfada kullanılabilir, kullanıcıda var): Tüm Ürünler, Bulut Köpük (yeşil çay), Güneş Nereye Gider (C serumu), Beş Taş (seramid krem), Sekiz Katman (hiyalüronik), Bin Yıllık Dokunuş (un), Bir Damla İki Toprak (gül suyu), marka filmi.

## Henüz belli olmayanlar

Yeni oturumda ilk iş bunları kısa bir soruyla netleştir:

1. Bütün site mi yenilenecek, yalnız ana sayfa mı, yoksa tek ürün için bir tanıtım sayfası mı?
2. T-Soft'ta mı kalınacak?
3. Hangi logo?

## Yeni site taslağı (2 Ocak 2027)

- Açmak için: `site/` klasöründe `python3 -m http.server`, sonra `http://localhost:8000`. Dosyaya çift tıklayınca çalışmaz.
- İçerik `kaynak/icerik.py`, `kaynak/urunler.json` (fiyat, kod, stok; 1 Ocak 2027'de canlı siteden), `kaynak/yasal.json`. Değiştirince `python3 kaynak/yap.py`.
- `site/sahne.js`: WebGL2 sahnesi. `site/uygulama.js`: kaydırma, dil, pencere, formlar. `site/imbik.js`: Hairline figürü.
- Açılış: şişe 1,38. saniyede suya çarpar, su kareleri `site/g/su/` (Blender Mantaflow). Kaydırdıkça on dünya açılır, yapraklar yağar.
- "Satın al", üyelik ve sepet canlı sitedeki sayfalara gider. Formlar taslakta e-posta programını açar.
- Yayına alma yolu hâlâ belli değil: T-Soft içine mi, ayrı adrese mi. Canlıya almadan kullanıcıdan onay alınır.
- Canlı siteden farklar: Instagram adresi bevira_organics; ppm miktarları yazılmadı; gül suyunun "Cilt" yazan fotoğrafı konmadı.
- **Ürünler arası hareket (kullanıcı isteği):** bilgisayarda ürünler, harfler ve malzemeler yan yana kayar; telefonda yeni ürün gökten iner, eskisi suya gömülür. Altta ürün fotoğrafları (`site/g/k/`) durur, basınca o ürüne gider.
- **Yağmur ürüne göre değişir** (`sahne.js` içinde `YAG`): gül suyu ve gül yağı gül yaprağı, un buğday tanesi, yeşil çay çay yaprağı, toner centella ve papatya, hiyalüronik su damlası, C vitamini altın ışık ve limon, seramid kar, peptit yaprak ve ışık, maske aloe ve centella. Görselleri `kaynak/yagmur-atlas.py` üretir.
- Un dünyasında un suya dökülmez: iki tabakta, suda yüzer (`icerik.py` içinde `yz`, görsel `g/m/tabak.webp`, Google ile yapıldı).
- **Çözünürlük ve hız:** sahne ekranın kendi çözünürlüğünde çizilir (en çok 3840x2160, telefonda 2,6 kat), hızı ekranın tazeleme hızıdır (60/120/144). Açılışta bir kare ölçülür (`window.__olcum`), yavaş cihazda çözünürlük iner. Su ayrı ve daha küçük yüzeyde hesaplanır; ürün, yazı, çiçek tam çözünürlükte. Büyük ekranda sıçramanın 1680 px kareleri (`g/su2`) sonradan gelir. Ürün fotoğraflarının kaynağı en çok 1000-1254 px; daha netliği için markadan büyük fotoğraf gerekir.
