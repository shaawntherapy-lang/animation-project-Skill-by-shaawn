---
name: hunyuan3d
description: Tek bir görselden dokulu 3D model (GLB) üret (Tencent Hunyuan3D 2.1). Kullanıcı bir fotoğrafı veya çizimi 3D modele çevirmek istediğinde kullan. NVIDIA GPU gerekir.
---
# Hunyuan3D 2.1: görselden model

Önce `nvidia-smi` çalıştır. GPU yoksa çalışıyormuş gibi yapma; söyle ve şunları öner: Poly Haven'dan hazır model, Blender'da elle modelleme ya da (ücretli, onayla) `blender-mcp` içindeki `generate_3d`.

- VRAM: şekil 10 GB, doku 21 GB, ikisi birlikte 29 GB. Az VRAM için `gradio_app.py --low_vram_mode`.
- Kurulum ve örnek kod: `vendor/Hunyuan3D-2.1/README.md` ("Install Requirements", "Code Usage"). Python 3.10, torch 2.5.1+cu124, ayrı sanal ortam.
- Nesne başına tek görsel; düz arka planlı, nesnenin tamamı görünen bir görsel seç.
- Ağırlıklar ilk çalıştırmada huggingface.co'dan iner.

**Lisans:** Tencent topluluk lisansı AB, Birleşik Krallık ve Güney Kore'de geçerli değildir; çıktıların bu bölgelerde kullanılması/gösterilmesi de kapsam dışıdır. Yayımlanacak bir işten önce kullanıcıya hatırlat.
