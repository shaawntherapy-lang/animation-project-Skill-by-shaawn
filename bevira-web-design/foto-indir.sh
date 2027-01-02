#!/bin/bash
# Bevira sitesindeki büyük ürün fotoğraflarını gorseller/site/ içine indirir (depoya girmez).
# EcoBe'nin resmî fotoğrafları için ayrıca: bash ../scripts/ecobe-foto.sh
cd "$(dirname "$0")" && mkdir -p gorseller/site
B=https://bevirabeauty.tsoftstatic.com
while read -r f; do
  [ -s "gorseller/site/$f" ] || curl -sSf --retry 2 -m 40 -o "gorseller/site/$f" "$B/$f" || echo "inmedi: $f"
done <<'L'
atalik-akkunduz-unu-healthy-bevira-beauty-866-81-O.jpg
ecobe-aloe-vegan-ampoule-sheet-mask-face-mask-ecobe-848-79-O.jpg
ecobe-ceramide-cream-skincare-ecobe-838-79-O.jpg
ecobe-ceramide-cream-skincare-ecobe-839-79-O.jpg
ecobe-cica-vegan-ampoule-sheet-mask-face-mask-ecobe-849-79-O.jpg
ecobe-collagen-vegan-ampoule-sheet-mask-face-mask-ecobe-850-79-O.jpg
ecobe-green-calming-clear-toner-skincare-ecobe-844-79-O.jpg
ecobe-green-calming-clear-toner-skincare-ecobe-845-79-O.jpg
ecobe-hyaluronic-acid-boosting-ampoule-skincare-ecobe-834-78-O.jpg
ecobe-hyaluronic-acid-boosting-ampoule-skincare-ecobe-835-78-O.jpg
ecobe-hyaluronic-acid-vegan-ampoule-sheet-mask-face-mask-ecobe-851-79-O.jpg
ecobe-jeju-green-tea-foam-cleanser-skincare-ecobe-836-79-O.jpg
ecobe-jeju-green-tea-foam-cleanser-skincare-ecobe-837-79-O.jpg
ecobe-peptide-eye-cream-skincare-ecobe-840-79-O.jpg
ecobe-peptide-eye-cream-skincare-ecobe-841-79-O.jpg
ecobe-vitamin-c-serum-skincare-ecobe-842-79-O.jpg
ecobe-vitamin-c-serum-skincare-ecobe-843-79-O.jpg
saf-gul-yagi-turkish-local-bevira-beauty-831-78-O.png
yagli-gul-suyu-turkish-local-bevira-beauty-833-78-O.png
L
