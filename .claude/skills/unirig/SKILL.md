---
name: unirig
description: Hareketsiz bir 3D modele otomatik iskelet ve deri ağırlığı ekle (UniRig). Karakter veya hayvan modelini canlandırmadan önce rig gerektiğinde kullan. NVIDIA GPU gerekir.
---
# UniRig: otomatik iskelet

Önce `nvidia-smi`: en az 8 GB VRAM'li CUDA GPU şart. GPU yoksa söyle ve Blender'da elle armature + `Armature Deform with Automatic Weights` kullan.

Kurulum: `vendor/UniRig/README.md` ("Installation"), Python 3.11, ayrı sanal ortam. Ağırlıklar huggingface.co'dan iner. `vendor/UniRig` içinde:
```bash
bash launch/inference/generate_skeleton.sh --input model.glb --output results/iskelet.fbx
bash launch/inference/generate_skin.sh --input results/iskelet.fbx --output results/deri.fbx
bash launch/inference/merge.sh --source results/deri.fbx --target model.glb --output results/riglenmis.glb
```
- Deri adımından önce iskeleti Blender'da kontrol et: eksik kuyruk/kanat kemiği sonucu bozar. Sonuç kötüyse `--seed` değiştir.
- Merge'de iskelet dosyasını değil deri dosyasını kullan.
- Kod lisansı MIT. Yazarları daha yeni SkinTokens'ı öneriyor.
