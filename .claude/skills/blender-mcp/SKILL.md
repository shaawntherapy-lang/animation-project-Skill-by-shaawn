---
name: blender-mcp
description: Blender'ı canlı kontrol ederek 3D sahne kur, ışıklandır, canlandır ve render al. 3D sahne, kamera hareketi, 3D animasyon veya Blender istendiğinde kullan. Bu projedeki sahne kurma aracı budur.
---
# Blender MCP: sahne kurma

1. İlk kullanımda: `scripts/fetch-tools.sh` ve `scripts/setup-blender.sh` (yalnızca Linux x64; başka sistemde Blender'ı blender.org'dan kur, `BLENDER_HOME`'u ona göre ayarla).
2. `scripts/start-blender.sh` komutunu arka planda çalıştır. Ekran yoksa sanal ekran açar. `BlenderMCP addon registered` satırı ve açık 9876 portu hazır demektir. Wayland/XDG_RUNTIME_DIR uyarısı zararsızdır.
3. `blender` MCP sunucusu (`.mcp.json`) oturum başında yüklenir. Araçları: `get_scene_info`, `execute_blender_code`, `look`, `search_assets`, `import_asset`. Araçlar görünmüyorsa oturumu bu klasörde açmak ve sunucuyu onaylamak gerekir.
4. Render'dan önce `look` ile kareye bak. GPU yoksa Cycles'ta az örnek (24-64) + denoise kullan; uzun animasyondan önce bir kare render edip toplam süreyi hesapla.

Sınırlar:
- Güvenli mod açık: betikler dosya/ağ/alt süreç kullanamaz; import/export, kaydetme ve render serbest. Kullanıcı istemeden kapatma.
- Telemetri kapalı. Açma.
- `generate_3d`, `generate_image`, `generate_video`, `rig_model`, `generate_gaussian_world`, `render_cloud` ücretli dış servis kullanabilir: önce fiyatı söyle ve onay al.
- `blender -b` ile MCP çalışmaz. MCP gerekmiyorsa `~/blender/blender -b sahne.blend -a` ile doğrudan render al.
