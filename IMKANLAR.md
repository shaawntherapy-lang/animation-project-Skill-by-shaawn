# İmkânlar

Her işten önce okunur, her işten sonra güncellenir. Yalnız denenmiş veya kontrol edilmiş bilgiler yazılır.

## Hangi işte ne

| İş | Önce bak |
|---|---|
| 3D sahne, ürün, kamera, ışık | `blender-core`, sonra konuya göre `blender-*`; örnek `films/un-blender/`, `films/erciyes/` |
| Her video: sahne sahte görünmesin | `gercekci-sahne` (6 şart) |
| Tanıtım filmi kurgusu, hareketli yazı, geçiş | `cinetic-studio` |
| Hazır sinema çekimi: ışık taraması, kamera, geçiş, hareketli yazı (124 kart); web sitesi tanıtımı | `video-shotcraft` |
| Rüya gibi yaz animesi | `CLAUDE.md` stil bölümü, örnek `films/bulut-kopuk/` |
| C++ ile özel görünüş | `films/sekiz-katman/`, hesaptaki `cpp-3d-styles` |
| Hazır model, doku, gökyüzü | `poly-haven` |
| Fotoğraftan 3D, derinlik, mekân | `3b-araclar`, `hunyuan3d`, `map-anything` (çoğu ekran kartı ister) |
| Model onarma, sadeleştirme | MeshLab (`3b-araclar`) |
| Tarayıcıda gezilen 3D ürün | Babylon.js, Filament (`3b-araclar`) |
| Ürün, kapak, kutu, mekanik parça gibi temiz katı model; çok hızlı deneme | `sculta` |
| Bilgi anlatan video, harita, kesit, ürün tanıtımı; 133 hazır şablon; kapak düzeni | `explainer-video` |
| Reel'e uygun hazır tarzlar: `minecraft`, `low-poly`, `ps2`, `sims`, `roblox`, `vox`, `anthropic`, `kurzgesagt`, `stick-figure`, `map-route`, `breakdown`, `graph`, `dan-koe`, `minimalistic-graphics`, `zach-3d-films` | aynı adlı skill (ortak motor `.claude/kit/`) |
| Blender'da farklı görünüş (kil, anime, elle boyanmış, isometrik, 95 kılavuz) | `blender-stiller` |
| Web sitesi, ürün sayfası, landing page tasarımı | `taste-skill`; görsel dil için `awesome-design`; hesaptaki `impeccable` |
| Yeni web sayfası yapılırken ve bitince | `hallmark` (denetim: `node .claude/skills/hallmark/scripts/sloplint.mjs <klasör>`), `unslop` |
| Sayfaya imlece tepki veren çizgi figür | `hairline-create` (denendi: `bevira-web-design/kaynak/imbik.js`) |
| React ile panel veya uygulama | `astryx` (denenmedi; düz HTML sitede işe yaramaz) |
| Yapılmış sayfayı kurallara göre denetleme | `web-design-guidelines` |
| Beğenilen ekran görüntüsünden benzerini yapma | `gorselden-koda` |
| Siteyi tarayıcıda açma, deneme, ekran görüntüsü | `playwright-cli` |
| Tarayıcıyı araç olarak adım adım kullanma | `playwright` MCP (`.mcp.json`, denendi); betik için `playwright-cli` |
| İngilizce caption veya yazı yapay duruyorsa | `humanizer` |
| Paylaşım planı, reklam metni, influencer, satış yazısı, SEO, fiyat, lansman | `marketing-skills` (53 kılavuz) |
| Çok uzun kayıt veya tabloyu kısaltma | `headroom` MCP (`.mcp.json`, denendi, kullanım bildirimi kapalı) |
| Limit dolunca başka modele geçen yerel sunucu | OmniRoute: `scripts/setup-omniroute.sh`; kendiliğinden çalışmaz, önce kullanıcıya sor |
| Reel izleme | Agent Reach |
| Görsel ve video üretimi | Google (Flow veya `agy`). Bulut oturumu Chrome içindeki Flow penceresine ulaşamaz, `agy` video üretmez; hareket kendi kodumuzla: `films/bes-tas/animasyon` |
| Kapak | ChatGPT, kullanıcı isterse |
| Ses efekti | önce gerçek kayıt: Freesound (`video-shotcraft` içindeki `sfx-source.py search "wind snow"`, CC0, kayıt gerekmez, denendi) veya Openverse, sonra `earshot`; ElevenLabs yedek (`CLAUDE.md` ses kuralı) |
| Sesi yerleştirme, karıştırma, denetleme | `real-sound`, `real-sfx` |
| Bitmiş videoyu dinleme | `earshot timeline`, `critique`, `match` |
| Seslendirme, müzik | ElevenLabs |

## Bu bilgisayarın sınırları

- Ekran kartı yok, 4 işlemci çekirdeği var. TRELLIS.2, VGGT, Hunyuan3D, Dream Textures burada çalışmaz.
- Blender Cycles, un sahnesi, 720x1280, 16 örnek: 2 çekirdekle kare başına yaklaşık 50 saniye. Uzun renderda önce çift kareleri çiz, araları `minterpolate` ile doldur (yavaş kamerada temiz sonuç verdi).
- EEVEE büyük sahnede takılıyor; canlı görüntü için Cycles kullan.
- Ortam geçici: teslim edilen dosya gönderilir, kaynak depoya kaydedilir.

## Öğrenilenler

- Tarayıcıyla çizen skill'ler: `CHROME_PATH=/opt/pw-browsers/chromium`; hazır tarzlar için `HYPERFRAMES_BROWSER_PATH` ve `PRODUCER_HEADLESS_SHELL_PATH` `/opt/pw-browsers/chromium_headless_shell` olmalı. Playwright yeniden kurulmaz; kit'in `setup.sh` dosyasını çalıştırma, `scripts/fetch-tools.sh` yeter.
- HyperFrames eklentisinin kendi başlatıcısı 0.10.81 ister, npm'de yok. Doğrudan `npx -y hyperframes@0.10.80 <komut>` çalışır (hazır betik: `films/doga-senfonisi/hf`). WebGL kareleri ekran kartı olmadan 1080x1920'de yaklaşık 1 saniye sürer.
- `video-shotcraft` (Remotion) denendi: 1920x1080'de 60 kare 13 saniyede çizildi, ekran kartı gerekmiyor. Tarayıcı yolu elle verilir (skill içinde yazılı).
- Hazır tarzlardan yalnız teknik alınır; oyunların ve kanalların logosu, karakteri, müziği kopyalanmaz.

- Compositor'da ekran kartı yoksa `render.compositor_device='CPU'`.
- `resolution_percentage` tam sayı ister. Uzun işi başlatınca ilk karenin gerçekten çıktığını kontrol et.
- Gerçek Blender ekranı kaydı: `--enable-event-simulate` ve ekran yakalama (`films/un-blender/motor.py`).
- ElevenLabs müzik süresi ayarı `duration_seconds`.
- Ürün etiketi üretken araçla bozulur; her zaman gerçek fotoğraftan kaplanır.
- `earshot timeline` (`--detail low`) ve `critique` 35 saniyelik filmde birlikte yaklaşık 1,5 dakika sürdü. Vuruş zamanı, konuşma, çan notası doğru çıktı; konuşmanın bazı parçalarına "mesaj sesi" dedi, yani etiketler ipucudur.
- Openverse kayıtsız kullanımda ortak adresi sınırlıyor (29 Aralık 2026: 8 saat bekletti). O zaman `earshot` ile yap.
- `playwright-cli` bevirabeauty.com üzerinde denendi, çalışıyor. Büyük bannerlar `bevirabeauty.tsoft.biz` adresinden geliyor; ağ izninde olmadığı için burada boş görünür, site hatası sanma.

## Son işlerden dersler (29 Aralık 2026)

- **Küçük etiket yazısı:** render büyütülünce bozulur. Yalnız ürün bölgesini tam çözünürlükte render edip oturt (`films/marka-blender/urunr.py`).
- **Fotoğrafa dağ ekleme:** gerçek yükseklik verisinden kesilmiş Erciyes, sahnenin kendi pusuyla karıştırılır; hareketli gök maskesi dağdan uzak tutulur (`films/doga-senfonisi/dag.py`).
- **Kesintisiz klik sesi:** gerçek fare kayıtlarından iki katman; ekrandaki halkalarla aynı kare listesi (`films/marka-blender/sesyap.py`).
- Web sitesini film gibi çekme (`bevira-web-design/kaynak/cek.js`): sayfaya sanal saat koy (`?film`), her kareyi tarayıcıda çiz. `Page.captureScreenshot` kendi başına CSS boyutunda verir; 4K için `clip.scale` gerekir, çıkan karenin boyutunu ölç.
- Blender sıvı benzetimi: şişe çevresinde dışa ve yukarı hız veren girişler sıçrama yapar; yalnız düşen cisim halka yapar. Ağ dosyaları elle içe alınır (`kaynak/su-ciz.py`).
- Ekran kartı olmadan iki ağır çizimi aynı anda çalıştırma: ikisi de üç kat yavaşlar.
- Freesound aramasında "license:Creative Commons 0" süzgeci kayıtsız çalışır; art arda 6-7 aramadan sonra 403 verir.
- **Fotoğraftan canlı yüz (`films/sihirli-maske/film.cpp`):** aynı karenin "açık göz" ve "kapalı göz" hâlini ChatGPT ile yaptır, ECC ile hizala. Kapağı düz silme ile değil, kapalı gözün kirpik çizgisini açık göz kapağının eğrisinden aşağı kaydırarak indir; yoksa çizgi gibi görünür.
- **Maske gibi örtü:** yukarıdan kenar sıyırma plastik şerit gibi durdu; dalgalanıp yaklaşan, gölgesi keskinleşen kumaş gerçekçi oldu.
- 4 çekirdekte 4 tek çekirdekli parça, 60 karelik bölümlerle: 2160x3840'ta dakikada yaklaşık 100 kare.
- **Siteyi telefon ve bilgisayarda aynı anda gösteren reel (`films/site-vitrin/`):** tarayıcıda üç sayfa (bilgisayar, telefon, düzen) kare kare birlikte çekilir; tık, kaydırma ve pencere film saniyesinden hesaplanır. `*` seçicisi `::after` geçişlerini kapatmaz, ayrıca yazılmalı.
