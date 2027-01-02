# Bilgisayarda (yerel) çalışma

Bu sayfa, kullanıcının Windows bilgisayarında (ASUS) açılan yeni Claude oturumu içindir. Kullanıcı terminal kullanmak istemiyor: komutları sen çalıştır. Yanıtlar Türkçe, kısa ve sade.

## Önce hazırlık (kendin yap)

1. Depoyu bul: `shaawntherapy-lang/animation-project-Skill-by-shaawn`, dal `main`. Bu klasör değilse kullanıcı klasörü, Belgeler, Masaüstü ve İndirilenler içinde ara. Yoksa kullanıcı klasörüne `animation-project-skill-by-shaawn` adıyla klonla (`core.longpaths=true`, `core.autocrlf=false`). Varsa ve temizse `git pull --ff-only`. Hiçbir şey silme.
2. İndirilenler'de `CLAUDE.local.md` varsa (`CLAUDE.local (1).md` de olabilir) proje klasörüne `CLAUDE.local.md` adıyla kopyala. Özel nottur, GitHub'a girmez. Yoksa kullanıcıya eski "BEVIRA" sohbetinden indirmesini söyle ve devam et.
3. Aşağıdaki listeyi uygula. Sonunda en fazla 8 satırda söyle: ne hazır, Flow çalışıyor mu, ne eksik. Kredi harcayan bir şey üretme.
4. Sonra web tasarımı için tek seferde sor: bütün site mi, ana sayfa mı, tek ürün sayfası mı; T-Soft'ta mı kalınacak; hangi logo. Canlı siteye dokunma.

## Yapılacaklar


1. `CLAUDE.md`, `IMKANLAR.md`, `bevira-web-design/BILGI.md` ve (varsa) `CLAUDE.local.md` oku.
2. **Google Flow:** `claude mcp list` ve `/mcp` ile Flow sunucusu bağlı mı bak. Başka klasöre "local" kapsamla eklenmişse bu klasörde görünmez; kullanıcı kapsamında (`--scope user`) yeniden ekle. Giriş gerekiyorsa kullanıcı kendi girer. Kredi harcayan ilk üretimden önce ücreti söyle, onay al.
3. **Antigravity (`agy`) ve Codex:** kurulu ve girişli mi bak; girişler buluttan taşınmaz.
4. `.mcp.json` Linux bulutuna göre yazıldı. `playwright` satırındaki `/opt/pw-browsers/chromium` ve `--no-sandbox` Windows'ta çalışmaz; yerelde bu iki ayarsız ekle. `blender` ve `headroom` için `uv` gerekir.
5. Film betiklerindeki `/home/user/...` yolları buluttandır. Eski filmi yerelde yeniden çizmek için yollar düzeltilmeli ve ara dosyalar yeniden üretilmelidir; bitmiş filmler kullanıcıda.
6. Yerelde ekran kartı var: `hunyuan3d`, `map-anything`, `unirig` ve Blender GPU render burada denenebilir (bulutta GPU yoktu).
