---
name: video-shotcraft
description: 124 hazır sinema çekimi kartı (kamera hareketi, ışık taraması, geçiş, hareketli yazı, açılış, kapanış) ve çalışan Remotion kodları. Ürün tanıtımı, web sitesi veya uygulama tanıtım filmi, tek çekim, geçiş, yazı animasyonu, müziğe oturan kurgu istendiğinde kullan. Video ShotCraft, VideoShot Craft adıyla da çağrılır.
license: Apache-2.0
---

# Video ShotCraft (proje uyarlaması)

Kaynak: Vincentwei1021/video-shotcraft, Apache-2.0, incelenen sürüm `7c8f06b`. Dosyalar `vendor/video-shotcraft/` içinde (`K` diyelim); yoksa `scripts/fetch-tools.sh`. Asıl belgeler Çince; kullanıcıya her zaman Türkçe, sade anlat.

## Çekim seçme

1. Kart listesi: `K/gallery/api/library.json` (`cards[]`: `name`, `category`, `summary`, `use`, `duration`, `energy`). Türler: opening, ui-entrance, camera, typography, transition, rhythm, data, interaction, effects, outro.
2. Seçilen kartın tamamını oku: `K/references/shots/<tür>/<ad>.md`. İçindeki "参考实现" satırı gerçek kodu gösterir (`K/demos/...tsx`). Kodu okumadan addan tahminle yazma; "已知坑" (bilinen tuzaklar) ayarlarını düşürme.
3. Kodu yeni iş klasörüne kopyala, orada değiştir. `vendor/` içinde çalışma.

Bevira'ya uyanlar: `spotlight-hero-card`, `light-play-moves`, `spotlight-sweep-moves` (ürüne ışık), `circle-match-iris` (kavanoz ağzından geçiş), `line-carry-transition`, `transition-hidden-cut`, `print-texture-transitions`, `depth-layer-moves`, `crane-rise-reveal`, `type-rhythm-sync` (kelime kelime altyazı), `paper-title-card`, `outro-group-photo-launch` (ürün ailesi), `page-waterfall-wall` (web sitesi tanıtımı).

Gerektikçe oku: `K/references/` içinde `pipeline.md` (tam film), `aesthetic-rules.md`, `sound-design.md`, `music-beat-sync.md`, `final-review.md`.

## Render

`K/template` içinde Remotion 4.0.484 kurulu. İndirme yapmasın diye tarayıcıyı ver:

```bash
npx --no-install remotion bundle src/index.ts --out-dir=<iş>/build
npx --no-install remotion render <iş>/build <Kompozisyon> out.mp4 --concurrency=3 --browser-executable=/opt/pw-browsers/chromium_headless_shell
```

## Bizim kurallar önce gelir

- Örnekler yatay 1920x1080 ve 30 fps. Biz dikey 1080x1920 ve 60 fps yaparız: kadrajı yeniden kur, kare sayılarını 2 ile çarp. Kırpma veya yalnız etiketi değiştirme yok.
- `CLAUDE.md` geçerli: 11 efekt, 6 gerçekçilik şartı, sakin tempo, gerçek ürün fotoğrafı, seslendirme, kapanış. Üç çalışma modunu sorma; yönetmen olarak kendin seç.
- Örneklerdeki logo, yazı ve isimler onların; filme girmez.
- Ses: projedeki ses kuralı. `sfx-source.py` freesound.org ister (CC0 seç, kaynağı kaydet). Paketteki müzikler kullanılmaz.
- `publish/` (Upload-Post ile paylaşım) kullanılmaz; paylaşım yalnız resmi bağlantı ve kullanıcı onayıyla.
- Teslim sonunda yazarı etiketleme, sergiye gönderme ve CapCut teklifleri yapılmaz.
- `workbench/` (tarayıcıda düzenleme) burada denenmedi; kullanıcı istemeden açma.
