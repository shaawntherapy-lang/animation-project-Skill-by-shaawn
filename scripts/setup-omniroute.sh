#!/usr/bin/env bash
# OmniRoute (cheaper-inference/OmniRoute, MIT): bir modelin limiti dolunca isteği başka modele yönlendiren yerel sunucu.
# Yaklaşık 2,8 GB ve 2 dakika. Kendiliğinden çalışmaz; yalnız kullanıcı isterse kur ve başlat.
# Kural: varsayılanı ağa şifresiz açılmak; bu yüzden REQUIRE_API_KEY=true ile başlatılır.
# Kural: Claude, ChatGPT veya Google aboneliği (OAuth girişi) bağlanmaz: başka uygulamanın isteğini Claude Code gibi gösterir,
#        hesap kapanabilir. Yalnız kullanıcının kendi API anahtarı, onu da panele kendisi yazar.
set -euo pipefail
D="${OMNI_DIR:-$HOME/omniroute}"; mkdir -p "$D/veri"; cd "$D"
[ -f package.json ] || echo '{"name":"omniroute-yerel","private":true}' > package.json
[ -x node_modules/.bin/omniroute ] || npm install --no-audit --no-fund omniroute@3.8.56
[ "${1:-}" = baslat ] || { echo "Kuruldu. Başlatmak için: $0 baslat"; exit 0; }
export DATA_DIR="$D/veri" REQUIRE_API_KEY=true OMNIROUTE_SERVER_HOST=127.0.0.1 PORT="${PORT:-20128}"
exec node_modules/.bin/omniroute --no-open
