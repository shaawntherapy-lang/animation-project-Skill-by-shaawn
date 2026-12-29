#!/usr/bin/env bash
# Ses araçlarını kurar: earshot (efekt yapma + dinleme). Her yeni oturumda bir kez, arka planda çalıştır.
# Gerekli izinli adresler: huggingface.co, us.aws.cdn.hf.co (dinleme modelleri, yaklaşık 1,1 GB)
set -uo pipefail
SHA=613c86743cc912c1dbbbf7a8c54ac472184b5b05
pip install --break-system-packages -q "earshot[listen] @ git+https://github.com/Leonxlnx/earshot@$SHA"
HF_HUB_DISABLE_XET=1 earshot doctor --fetch  # klasik yol: xet adresi ağ izninde yok
