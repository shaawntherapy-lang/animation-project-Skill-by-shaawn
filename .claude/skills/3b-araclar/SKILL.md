---
name: 3b-araclar
description: Fotoğraftan 3D model (TRELLIS.2), derinlik haritası (Depth Anything 3), fotoğraflardan mekân ve kamera (VGGT), model onarma ve sadeleştirme (MeshLab), kodla doğa üretimi (Infinigen), Blender'da doku üretimi (Dream Textures), tarayıcıda 3D ürün gösterimi (Filament, Babylon.js). Bunlardan biri gerektiğinde veya adı geçtiğinde kullan.
---

# 3B araç kutusu

Kaynaklar `vendor/` içinde; yeni oturumda önce `scripts/fetch-tools.sh`. Kurulum komutu için aracın kendi README dosyasını oku.

| İş | Araç | Bulut oturumunda (GPU yok) |
|---|---|---|
| Tek fotoğraftan 3D model | `vendor/TRELLIS.2` | Çalışmaz: NVIDIA, en az 24 GB ekran kartı belleği |
| Fotoğraftan derinlik (paralaks, 2.5D kamera) | `vendor/Depth-Anything-3` | Küçük model CPU'da denenebilir; ağırlıklar huggingface.co'dan iner, ağ izni gerekir |
| Birkaç fotoğraftan mekân + kamera | `vendor/vggt` | GPU ister; ağırlıklar huggingface.co'dan. Lisansını oku: ticari kullanım koşulu var |
| Model onarma, delik kapama, sadeleştirme | `pip install pymeshlab` (kaynak: `vendor/meshlab`) | Çalışır (`apt-get install libopengl0`) |
| Kodla arazi, bitki, kaya, bulut | `vendor/infinigen` | Kurulumu uzun, CPU'da yavaş; küçük varlık üretmek için |
| Blender içinde yazıdan doku | `vendor/dream-textures` | GPU ister. Görsel üretimi yalnız Google kuralına aykırı: kullanıcı istemedikçe kullanma |
| Telefonda gerçekçi ürün gösterimi | `filament` (npm) | Çalışır |
| Tarayıcıda gezilen 3D sahne, oyun | `@babylonjs/core`, `@babylonjs/loaders` (npm) | Çalışır |

- Ürün modeli üretken araçla yapılırsa etiket bozulur: etiketi her zaman gerçek fotoğraftan kapla ve yan yana karşılaştır.
- Blender işleri için `blender-*` skill'leri, filmin kurgusu ve hareketi için `cinetic-studio`.
