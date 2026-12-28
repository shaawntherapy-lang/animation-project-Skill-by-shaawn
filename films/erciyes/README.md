# Erciyes Dağı (arka plan)

Dağın şekli gerçek yükseklik verisinden (AWS Terrain Tiles) gelir; Google görsel aracı bu kılavuzu fotoğrafa çevirir.

| Görsel | Yön | Kullanıldığı yer |
|---|---|---|
| `e1b` | kuzeybatıdan (Yozgat yönü), yaz, zirvede az kar, çift zirve | "Bin Yıllık Dokunuş": tarla ve paket sahneleri |
| `e2` | doğudan, tam karlı, şafak pembesi, sivri tek zirve | Bevira logo kapanışı |

**Sıra:** `dem.py <ad> <yön> <km> <güneş yönü> <güneş yük.>` → Google görseli → `kes.py` (dağı gökten ayırır) → `yerlestir.py` (pus, maske, dokular) → filmlerin kendi kodu.
Betikler `/home/user/erciyes`, `/home/user/bugday`, `/home/user/logo` yollarını kullanır. Dikey ölçek 1,55 kat büyütülmüştür (tele objektif etkisi).
