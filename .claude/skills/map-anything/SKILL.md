---
name: map-anything
description: Gerçek bir yerin fotoğraflarından veya video karelerinden ölçekli 3D sahne çıkar (Meta MapAnything). Gerçek mekânı 3D dünyaya çevirmek istendiğinde kullan. Pratikte NVIDIA GPU gerekir.
---
# MapAnything: fotoğraftan 3D dünya

Önce `nvidia-smi`. GPU yoksa söyle; kod CPU'da da açılır ama bu projede denenmedi.

Kurulum (Python 3.12, ayrı sanal ortam): `pip install -e vendor/map-anything`. Ağırlıklar huggingface.co'dan iner.
```bash
python vendor/map-anything/scripts/demo_images_only_inference.py --image_folder fotograflar/ --apache --save_glb --output_path outputs/mekan.glb
```
- Videodan kare: `ffmpeg -i video.mp4 -vf fps=2 fotograflar/%04d.jpg`. Kareler birbiriyle örtüşmeli, bulanık olmamalı.
- Çıkan GLB'yi `blender-mcp` ile sahneye al.
- **Hep `--apache` kullan:** varsayılan model CC-BY-NC, yani ticari işte (para kazanan kanal dahil) kullanılamaz.
