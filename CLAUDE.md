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
