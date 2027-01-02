# Bilgisayarda (yerel) çalışma

Bulut oturumundan Windows bilgisayara geçiş: `scripts/yerel-kur.ps1`. Yerelde ilk yapılacaklar:

1. `CLAUDE.md`, `IMKANLAR.md`, `bevira-web-design/BILGI.md` ve (varsa) `CLAUDE.local.md` oku.
2. **Google Flow:** `claude mcp list` ve `/mcp` ile Flow sunucusu bağlı mı bak. Başka klasöre "local" kapsamla eklenmişse bu klasörde görünmez; kullanıcı kapsamında (`--scope user`) yeniden ekle. Giriş gerekiyorsa kullanıcı kendi girer. Kredi harcayan ilk üretimden önce ücreti söyle, onay al.
3. **Antigravity (`agy`) ve Codex:** kurulu ve girişli mi bak; girişler buluttan taşınmaz.
4. `.mcp.json` Linux bulutuna göre yazıldı. `playwright` satırındaki `/opt/pw-browsers/chromium` ve `--no-sandbox` Windows'ta çalışmaz; yerelde bu iki ayarsız ekle. `blender` ve `headroom` için `uv` gerekir.
5. Film betiklerindeki `/home/user/...` yolları buluttandır. Eski filmi yerelde yeniden çizmek için yollar düzeltilmeli ve ara dosyalar yeniden üretilmelidir; bitmiş filmler kullanıcıda.
6. Yerelde ekran kartı var: `hunyuan3d`, `map-anything`, `unirig` ve Blender GPU render burada denenebilir (bulutta GPU yoktu).
