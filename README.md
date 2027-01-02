# Animation Project

Claude ile 3D animasyon yapmak için beş araç, her biri için bir skill ile.

| Araç | İş | Gereken | Lisans |
|---|---|---|---|
| [MapAnything](https://github.com/facebookresearch/map-anything) | Fotoğraftan 3D mekân | NVIDIA GPU | Kod Apache 2.0; `--apache` modeli ticari kullanıma uygun |
| [Blender MCP](https://github.com/ahujasid/mcp-for-blender) | Sahne kurma, animasyon, render | GPU'suz çalışır | GPL-3.0 |
| [Hunyuan3D 2.1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1) | Görselden 3D model | NVIDIA GPU, 10-29 GB | Tencent; AB, Birleşik Krallık, Güney Kore hariç |
| [UniRig](https://github.com/VAST-AI-Research/UniRig) | Otomatik iskelet | NVIDIA GPU, 8 GB+ | MIT |
| [Poly Haven](https://polyhaven.com) | HDRI, doku, model | GPU'suz çalışır | Varlıklar CC0 |

## Kurulum

```bash
scripts/fetch-tools.sh
```
```bash
scripts/setup-blender.sh
```

Sonra bu klasörde Claude'u aç ve ne canlandırmak istediğini söyle.

Araç ve sınır listesi: `IMKANLAR.md`.

## Eklenen skill'ler (29 Aralık 2026)

- `cinetic-studio`: tanıtım filmi yönetmenliği, hareketli yazı, geçiş, ses zamanlaması. Kaynak: Leonxlnx/cinetic (MIT), `07e41b2`.
- `earshot`, `real-sound`: ses efekti yapma, bitmiş videoyu dinleme, gerçek kayıtla ses tasarımı. Kaynak: Leonxlnx/earshot (MIT), `613c867`. Kurulum: `scripts/setup-ses.sh`.
- `gercekci-sahne`: kendi yazdığımız; altı başlık https://www.instagram.com/reel/Dhb9_EupcwP/ videosundan.
- `taste-skill` (Leonxlnx/taste-skill, MIT), `awesome-design` (VoltAgent/awesome-design-md, MIT), `web-design-guidelines` (vercel-labs/agent-skills, MIT), `playwright-cli` (microsoft/playwright-cli, Apache-2.0), `gorselden-koda` (kendi yazdığımız): web sitesi tasarımı, denetimi ve denemesi.
- `video-shotcraft` (Vincentwei1021/video-shotcraft, Apache-2.0, `7c8f06b`): 124 sinema çekimi kartı ve Remotion kodları.
- `blender-*` (28 skill): modelleme, malzeme, ışık, kamera, render, kontrol. Kaynak: EL4CTEO/blender-skills (MIT), `d26a132`.
- `3b-araclar`: TRELLIS.2, Depth Anything 3, VGGT, MeshLab, Infinigen, Dream Textures, Filament, Babylon.js; hangisi ne zaman, GPU gerekir mi.
- `sculta` (wrong-nebula/sculta, MIT, `933d7e1`): yazıyla temiz katı model.
- `explainer-video` (doorlessai/explainer-video, MIT, `342e7a0`): 133 video şablonu.
- 16 hazır tarz (artemnovitckii/claude-animation-skills, MIT, `e225238`): minecraft, low-poly, vox, breakdown ve diğerleri; ortak motor `.claude/kit/`.
- `blender-stiller` (arjun988/blender-skills, MIT, `7738b6a`): 95 Blender kılavuzu tek skill içinde.

31 Aralık 2026, https://www.instagram.com/reel/Dhk9Zrrh9Ka/ videosundan:

- `humanizer` (blader/humanizer, MIT, `4440bf2`): İngilizce yazıyı yapay havadan çıkarır.
- `marketing-skills` (coreyhaines31/marketingskills, MIT, `47035bb`): 53 pazarlama kılavuzu tek skill içinde.
- Playwright MCP (microsoft/playwright-mcp, Apache-2.0, 0.0.88) ve Headroom MCP (headroomlabs-ai/headroom, Apache-2.0, 0.47.0): `.mcp.json` içinde. Headroom yalnız çağrılınca metni kısaltır, model trafiğinin arasına girmez.
- OmniRoute (cheaper-inference/OmniRoute, MIT, 3.8.56): `scripts/setup-omniroute.sh`. Kendiliğinden çalışmaz; abonelik hesabı bağlanmaz (nedeni betikte).

2 Ocak 2027, https://www.instagram.com/reel/Dg7xzIANOxJ/ videosundan (web sitesi tasarımı):

- `hallmark` (Nutlope/hallmark, MIT, `04977e1`): yapay görünmeyen sayfa kuralları ve `sloplint.mjs` denetimi. Ücretli görsel betiği (`imagegen.mjs`) kullanılmaz.
- `unslop` (heydamir/unslop, CC BY 4.0, Damir Sokolovsky, `86c7e48`): arayüzü sadeleştirme listesi.
- `hairline-create`, `hairline-adopt` (lucasmarkes/hairline, MIT, `034f4bf`): imlece tepki veren ince çizgi figür.
- `astryx` (meta/astryx, MIT, `5a6123c`): React bileşen kitaplığı kılavuzu; yalnız yazısı eklendi.
- 21st.dev (`@21st-dev/cli`, MIT): kullanıcının kendi hesabıyla giriş ister, kurulmadı.
