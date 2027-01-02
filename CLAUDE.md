# Animation Project

Shaawn'ın animasyon projesi. Animasyon işleri burada yapılır. Yanıtlar Türkçe.

**Bevira web sitesi işleri:** `bevira-web-design/` klasörü. Oradaki `CLAUDE.md` ve `BILGI.md` okunur; aşağıdaki video kuralları web sayfasına uygulanmaz.

## Çıktı kalitesi (kural, bütün videolar)

- Bundan sonra **her video 4K dikey (2160x3840) ve 120 kare/sn** teslim edilir. Büyütme değil, baştan 4K çizilir. HEVC (`hvc1`).
- Yanında 4K'dan küçültülmüş **1080x1920, 60 kare Instagram kopyası** verilir; Instagram 4K ve 120 kareyi korumaz.
- Kaynak 4K değilse (fotoğraf, Google Flow videosu) gerçek çözünürlüğünü söyle.
- **Önizleme onayı olmadan 4K 120 kareye geçme (kullanıcı kuralı, 2 Ocak 2027):** önce sesli, bütün filmi gösteren 1080p önizleme gönder ve dur; 4K çekimi ancak kullanıcı onaylayınca başlar. Örnek: `films/sihirli-maske/onizle.sh`.
- Denemeler 1080p ile yapılır, 4K yalnız son işlemde. Örnek: `films/grafik-vitrin/cek4k.js`, `film4k.sh`, `son4k.sh`.
- Yönlendiren hareketler (parmak, ok) ürünlerin değişim hızıyla aynı ritimde olur. Çok ürünlü videoda bütün geçişler tek aralık, tek süre ve tek eğriyle yapılır (0,8 sn iyi), her ürün en az iki kez gösterilir.

## Kurallar

- Link, reel veya video izlemek/okumak için **yalnızca Agent Reach** kullan (`agent-reach` ve onunla gelen `yt-dlp`).
  vidIQ veya başka bir izleme aracı kullanma; vidIQ ücretli.
- Agent Reach bir linki açamazsa başka araca geçme: nedenini söyle ve videonun dosya olarak yüklenmesini iste.

## Önce araştır ve düşün

Kullanıcı isteği (29 Aralık 2026): zamanın büyük kısmı araştırmaya, düşünmeye ve eldeki imkânları bilmeye gitsin; bunlar bilinmeden işe başlanmaz.

1. **İmkânlar:** `IMKANLAR.md` dosyasını oku, skill listesine bak; işe uyan skill'in talimatını aç. Kullanıcı skill adı söylemek zorunda değil.
2. **Konu:** ürün, marka, mekân ve referans videoyu asıl kaynağından incele. Hatırladığınla yetinme.
3. **Fikir:** en az üç farklı yol düşün, en güçlüsünü seç, nedenini bir cümleyle yaz. Eski filmleri tekrarlama.
4. **Plan ve prova:** plan listesi, 11 efekt, süre ve render hesabı. En zor kareyi önce küçük dene; uzun render ondan sonra.
5. **İş bitince:** işe yarayan ve yaramayan şeyi `IMKANLAR.md` içine yaz.

**Kullanıcıya sen git (kullanıcı isteği):** yeni işin başında, araştırmadan sonra ve üretimden önce kısa bir öneri yaz:

- "Bu iş için elimizde şu skill'ler var": genelde 2-4 tane, her biri için tek satır: ne kazandırır, burada çalışır mı.
- Hangisini veya hangi birleşimi önerdiğin ve nedeni.
- Hazır tarzlar (`explainer-video`, `blender-stiller`, `minecraft`, `low-poly`, `breakdown` vb.) işe uyuyorsa en az birini önerinin içine kat; Bevira'nın sakin, doğal havasına uymayanı önerme.
- Aklına gelen daha iyi bir fikir varsa onu da söyle; kullanıcının sormasını bekleme.

**Skill'leri unutma, kullan ve öner (kullanıcı tekrar istedi, 29 Aralık 2026):**

- Her işte listedeki uygun skill'leri gerçekten kullan; işe başlarken hangilerini açtığını tek satırda söyle. Uymayanı zorla katma.
- Önerini somut yaz: "**<skill>** ile **<şu işi>** yapabilirim", Bevira'dan bir örnekle. Soyut tanıtım yazma.
- İş bitince, kullanıcının işine yarayacak 1-3 yeni fikri aynı biçimde sun; son teslimde sunulanı tekrarlama.
- Teslimde hangi skill'in nerede kullanıldığını yaz.
- Yeni skill gelince `IMKANLAR.md` tablosuna "hangi işte" satırını ekle ve bir kez gerçekten dene.

Sonra önerdiğin yolla devam et. Yalnız ücretli, çok uzun veya yönü baştan değiştiren bir seçimde cevabı bekle. Küçük düzeltmelerde öneri listesi yazma.

## İş akışı

Mekân (`map-anything`) → modeller (`poly-haven` veya `hunyuan3d`) → iskelet (`unirig`) → sahne, hareket, render (`blender-mcp`) → ışık ve doku (`poly-haven`).
Her adımın skill'i `.claude/skills/` içinde; gereken adımları kullan, hepsini değil. Kullanıcının hesabındaki diğer animasyon skill'leri (HyperFrames, Remotion, GSAP, ffmpeg vb.) de burada kullanılabilir.

- GPU isteyenler: `map-anything`, `hunyuan3d`, `unirig`. Bulut oturumunda GPU yok; bunu baştan söyle.
- `vendor/` ve `outputs/` depoya girmez. Yeni oturumda önce `scripts/fetch-tools.sh`.
- **Video, görsel, animasyon ve fotoğraf üretimi yalnız Google'dan:** Google Flow; Flow bağlı değilse Google'ın Antigravity (`agy`) içindeki görsel aracı. ElevenLabs yalnız seslendirme ve müzik; ses efektleri için aşağıdaki **Ses kuralı** geçerli. Kendi kodumuzla (C++, Blender vb.) çizmek serbest. **İstisna (kullanıcı isteği, 2 Ocak 2027): kapak/thumbnail ve karakter sayfası (character sheet) her zaman ChatGPT ile** (Codex CLI) yapılır. Başka görselde ChatGPT yalnız eleştiri ve fikir verir.
- Ücretli bir servis kullanmadan önce fiyatı söyle ve onay al.

## Ses kuralı: önce ücretsiz araçlar, sonra dinle

Ses efektinde ElevenLabs ilk seçenek değildir. Sıra:

1. **Gerçek kayıt:** Openverse / Freesound, yalnız CC0 (CC BY olursa isim yazılır; NC ve ND asla). Skill: `real-sound`, hesaptaki `openverse-sfx` ve `real-sfx`.
2. **earshot ile yap:** `earshot make "..."`; katalogda yoksa `earshot build`. "makes no X" veya "guess" derse o sesi gerçekmiş gibi kullanma, başka tasarım seç.
3. **ElevenLabs efekti** yalnız ilk ikisi uygun ses vermezse; teslimde söyle.

- Seslendirme ve müzik ElevenLabs'te kalır.
- Yerleştirme `real-sound` kurallarıyla: her ses ekrandaki bir olaya ait, vuruş tam karede, az ve öz.
- **Her videoda teslimden önce dinle:** `earshot timeline film.mp4` (saniye saniye ne duyuluyor), `earshot critique` (karışım), `earshot match` (tek efekt, istenen şeye benziyor mu). Yanlış duyulanı düzelt, yeniden dinle.
- Dinleme bir modelin tahminidir, insan kulağı değildir: "kulağa güzel geliyor" deme; modelin ne duyduğunu söyle, kullanıcıdan bir kez dinlemesini iste.
- Yeni oturumda önce `scripts/setup-ses.sh` (arka planda). İndirilen ses dosyaları depoya konmaz.

## Görüntü kalitesi kuralı: 11 efekt, her videoda

Hangi skill veya araçla yapılırsa yapılsın (C++, Blender, three.js, HyperFrames, Remotion, GSAP, ffmpeg vb.) bu projedeki **her videoda 11 efektin hepsi** kullanılır ve **gözle görülür**:

1. **Displacement mapping:** yüzeyde gerçek kabartı (zemin, su, kumaş).
2. **Fractal trees:** özyinelemeyle büyüyen ağaç, dal veya bitki; hikâyenin parçası olsun, arkada bulanık da olabilir.
3. **Alpha masking:** yaprak, dal, duman ve katman kenarları.
4. **Procedural textures:** formülle üretilen doku.
5. **Soft shadows (PCSS):** cisimden uzaklaştıkça yumuşayan gölge.
6. **Ambient occlusion (GTAO):** köşe, çatlak ve temas yerlerinde koyulaşma.
7. **Planar reflection:** su, cam veya parlak zeminde yansıma.
8. **Flow map:** akan, dönen su, sis veya ışık.
9. **Particle system:** toz, damla, kıvılcım.
10. **Volumetric lighting:** ışık huzmeleri.
11. **Emissive + bloom:** kendi ışığıyla parlayan öğe.

- Işın izleme (Cycles, C++) yumuşak gölgeyi, AO'yu ve yansımayı zaten hesaplar; PCSS/GTAO yerine geçer.
- 2D araçlarda aynı görüntüyü shader, SVG filtresi, maske veya katmanla kur; olmuyorsa o sahneyi 3D çizip videoya ekle.
- Efektler hikâyeye hizmet eder; ürünü, etiketi ve yazıyı kapatmaz, ürünün rengini değiştirmez.
- Her efekt her sahnede olmak zorunda değil; video bitmeden 11'i de en az bir sahnede olmalı.
- Render başlamadan 11 maddelik planı yap; teslimde hangi efektin nerede göründüğünü yaz. Biri gerçekten yapılamıyorsa rendera başlamadan söyle.
- Örnek uygulama: `films/sekiz-katman/film.cpp`.
- Kullanıcı bir video için "efektsiz" veya "sade" derse o videoda uygulanmaz.

## Gerçekçilik kuralı: 6 şart, her videoda

Kullanıcı isteği (29 Aralık 2026). `gercekci-sahne` skill'i her videoda açılır: 1) yumuşak kenar, gerçek ölçü 2) gerçek malzeme (PBR) 3) seken ışık 4) yüzey kusurları 5) görünen ışık 6) kamera netliği. 11 efektin yanında uygulanır; teslimde nerede olduğu yazılır.

## Yönetmenlik kuralı

- Her videonun tek cümlelik, o ürüne özel bir fikri olur; önceki filmin sahnesini, geçişini veya kamera hareketini tekrarlama. Fikirler: `films/PLAN.md`.
- Önce hikâye ve kurgu, sonra efekt. İlk 2 saniyede merak, ortada dönüşüm, sonda ürün.
- Render bitmeden kareleri yönetmen gözüyle ele; zayıf sahneyi yeniden çek.
- Instagram ve YouTube'da yayın: yalnız resmî bağlantıyla (şifre isteme), her paylaşımdan önce videoyu ve metni göster, onay al.

## Stil: "Rüya Gibi Yaz Animesi"

Kullanıcı "انیمه‌ی تابستانی رؤیایی", "Dreamy Summer Anime" veya "Rüya gibi yaz animesi" derse bu stil kastedilir.
Kaynak: https://www.instagram.com/reel/DhbyNCWyFxr/ (9 plan, her biri yaklaşık 3 sn).

- **Görünüş:** koyu mavi gökyüzü, dev kümülüs bulutları, güneş ışığı, canlı yeşil doğa, temiz çizgi ve boyama detayı; Makoto Shinkai ve Studio Ghibli havası. Özgün karakter; hiçbir filmin karakteri veya sahnesi kopyalanmaz.
- **Hareket:** her planda tek, sakin hareket (rüzgâr, bulut, su, kabarcık) ve yavaş kamera.
- **Yapım:** 1) Google görsel aracıyla ilk kareyi üret, onu diğer planlara referans ver ki kişi ve renk aynı kalsın. 2) Kişisiz arka plan karesi, derinlik ve maske çıkar. 3) Kendi kodumuzla paralaks, rüzgâr, bulut akışı, su ve 11 efekti ekle. 4) Ürün gerçek fotoğraftan konur, çizdirilmez. 5) Müzik ve efekt ElevenLabs. 1080x1920, 60 fps.
- **Tempo (kullanıcı isteği):** sakin ve rahat; geçiş en az 1-1,5 sn, film 30-35 sn. Kişi de hareket etsin: aynı kareyi Google'a kolsuz ve farklı pozlarda çizdir, kolu ayrı katman yapıp eklemden döndür (`kol.py`).
- **Altyazı:** canlı; her kelime sesle birlikte doğar ve parlar, sahnenin rengine uyar; altında küçük İngilizce satır.
- **Plan geçişleri** hikâyeden doğar (bulut köpüğe dönüşür, kabarcık yeni sahneyi açar); müzik ölçüsüne oturur.
- Örnek: `films/bulut-kopuk/`.

## Stil: "Grafik Vitrin" ve "Dev Kelime" (taoagou tarzı)

Kullanıcı iki örnek reel gönderdi (DhkLFaDxqCE, DazesZIOQZb) ve bu tarzı sonraki editlerde akılda tutmamı istedi.

- **Grafik Vitrin** (DhkLFaDxqCE; Bevira uygulaması `films/grafik-vitrin/`): beyaz/düz renk zemin, ortada kesilmiş özne; her 1,5-3 sn'de yeni bir "nesne dünyası": şişme 3B harfler, renk kartelası, sohbet ekranı, şipşak foto, kaydırmalı telefon, kollu makine, düz renkte beyaz siluet, biniş kartı, geniş açı kapanış. Her değişim vuruşta; özne kendi ekseninde dönerek değişir.
- **Dev Kelime** (DazesZIOQZb, 16 sn): beyaz zemin, kareyi dolduran dar ve uzun tek kelime (3-2-1, WALK, ALERT, STOP), hafif çizik baskı dokusu, öne kesilmiş özne. Bir sahne = bir renk + bir kelime + özneye aynı renkte tek vurgu. Son harf kısa, üstündeki boşlukta küçük bir nesne (trafik lambası) duruma göre yanar. Özne yerinde yürür, altta zemin şeridi kayar. Sahne yaklaşık 2 sn, değişim tek karede vuruşta. Bevira'da: SU/GÜL/UN/ÇAY gibi kısa kelimeler, ürün renginde.
- Ortak: az öğe, bol boşluk, gölge hafif, hareket bulanıklığı yalnız geçişte. Kişi, marka adı ve logo kopyalanmaz; yalnız dil alınır.

## Logo kapanışı kuralı

- Her Bevira videosu `films/bevira-logo/bevira-logo.mp4` ile biter: gül tarlası, açılan filizden logo, "Bevira Organics… Reveal your nature" sesi (İngilizce okunuş) ve "Reveal Your Nature, Glow" yazısı. "Glow" söylenmez, yalnız görünür.
- Slogan yalnız logo kapanışında geçer; filmin içinde ne yazılır ne söylenir.
- Ekleme: `bash films/bevira-logo/ekle.sh film.mp4 cikis.mp4 [gecis_sn] [film_bitis_sn]`. Geçiş en az 1,3 sn; filmdeki konuşma geçişten önce bitmeli.
- Kullanıcı bir video için outro istemezse eklenmez (ör. 30 sn'lik Blender kamera arkası).
- Blender kamera arkası videosu asıl filmin gerçek bir sahnesine dönüşerek biter. Fare kliği yalnız fare ekrandayken duyulur; tempo rahat (saniyede yaklaşık 5 klik).
- Slogan her yerde aynen: **Reveal Your Nature, Glow**. Logo rengi ve şekli değiştirilmez.

## Ürün kuralı

- Ürün bilgisi (köken, içerik, kullanım): `films/URUNLER.md`. Gemini ve ChatGPT'ye iş verirken bu dosyayı da ver.
- **Yalnız EcoBe ürünleri** için resmî EcoBe sitesi de kaynaktır (fotoğraf ve ürün ayrıntısı): https://m.en.ecobecosmetics.com/ (indirme: `scripts/ecobe-foto.sh`). Diğer Bevira ürünlerinde kullanılmaz; onlar için bevirabeauty.com.
- Ürünler fotoğrafın aynısı olmalı: etiketi ve deseni gerçek fotoğraftan al, yazıyı yeniden yazma, renderi fotoğrafla yan yana karşılaştır. Tek istisna: Yağlı Gül Suyu şişesi (sitedeki fotoğrafta "Cilt" yazıyor; `films/URUNLER.md` sonundaki düzeltmeyi kullan).
