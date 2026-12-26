# Animation Project

Shaawn'ın animasyon projesi. Animasyon işleri burada yapılır. Yanıtlar Türkçe.

## Kurallar

- Link, reel veya video izlemek/okumak için **yalnızca Agent Reach** kullan (`agent-reach` ve onunla gelen `yt-dlp`).
  vidIQ veya başka bir izleme aracı kullanma; vidIQ ücretli.
- Agent Reach bir linki açamazsa başka araca geçme: nedenini söyle ve videonun dosya olarak yüklenmesini iste.

## İş akışı

Mekân (`map-anything`) → modeller (`poly-haven` veya `hunyuan3d`) → iskelet (`unirig`) → sahne, hareket, render (`blender-mcp`) → ışık ve doku (`poly-haven`).
Her adımın skill'i `.claude/skills/` içinde; gereken adımları kullan, hepsini değil. Kullanıcının hesabındaki diğer animasyon skill'leri (HyperFrames, Remotion, GSAP, ffmpeg vb.) de burada kullanılabilir.

- GPU isteyenler: `map-anything`, `hunyuan3d`, `unirig`. Bulut oturumunda GPU yok; bunu baştan söyle.
- `vendor/` ve `outputs/` depoya girmez. Yeni oturumda önce `scripts/fetch-tools.sh`.
- Ücretli bir servis kullanmadan önce fiyatı söyle ve onay al.

## Görüntü kalitesi kuralı (her 3D videoda)

Her videoda şunları uygula; bir sahneye uymayanı atla ve hangisini neden atladığını söyle:
displacement mapping · fractal trees · alpha masking · procedural textures · soft shadows · ambient occlusion · planar reflection · flow map · particle system · volumetric lighting · emissive + bloom.
Cycles yumuşak gölgeyi, AO'yu ve yansımayı ışın izlemeyle zaten hesaplar (PCSS/GTAO gerekmez). Işık huzmesi ve bloom, render süresi için son işlemde eklenebilir.

- Ürünler fotoğrafın aynısı olmalı: etiketi ve deseni gerçek fotoğraftan al, yazıyı yeniden yazma, renderi fotoğrafla yan yana karşılaştır.
