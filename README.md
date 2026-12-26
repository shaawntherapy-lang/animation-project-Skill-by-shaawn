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
