---
name: poly-haven
description: Ücretsiz CC0 HDRI gökyüzü/ışık, doku ve 3D model bul ve indir (Poly Haven). Sahneye gerçekçi ışık, zemin, malzeme veya hazır nesne gerektiğinde kullan.
---
# Poly Haven: ışık, doku, son görünüm

```bash
scripts/polyhaven.py search "wooden chair" --type models   # hdris | textures | models | all
scripts/polyhaven.py files ArmChair_01                      # çözünürlük ve formatlar
scripts/polyhaven.py get ArmChair_01 --res 1k --format gltf # outputs/assets/ArmChair_01/
```
- HDRI için `--format hdr` veya `exr`; model için `gltf`; doku için `gltf` (tüm haritaları birlikte indirir).
- 1k önizleme, 2k final için yeterli; 4k yalnızca yakın çekimde.
- Varlıklar CC0: atıf gerekmez. API'yi kullanan bir uygulama yayımlanırsa "Powered by Poly Haven" yazısı gerekir.
- Gereken adresler: `api.polyhaven.com`, `dl.polyhaven.org`.
