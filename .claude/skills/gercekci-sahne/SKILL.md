---
name: gercekci-sahne
description: Her video ve 3D sahnede kullan. Kodla çizilen sahnenin sahte görünmemesi için 6 gerçekçilik şartı (yumuşak kenar, gerçek malzeme, seken ışık, kusur, görünen ışık, kamera netliği), nasıl uygulanacağı ve nasıl denetleneceği.
---

# Gerçekçi sahne: 6 şart

Kaynak fikir: https://www.instagram.com/reel/Dhb9_EupcwP/ (yalnız altı başlık oradan; uygulama ayrıntıları bizim).

| # | Şart | Blender | C++, three.js, 2D |
|---|---|---|---|
| 1 | **Yumuşak kenar, gerçek ölçü** (bevelled geometry) | metre ile modelle; Bevel (kenarın %1-5'i, 2-3 bölüm) + yumuşak normal | yuvarlatılmış SDF/geometri; keskin 90° kenar yok |
| 2 | **Gerçek malzeme** (PBR) | Poly Haven dokusu: renk, pürüz, normal, displacement; metal yalnız metalde | aynı haritalar; doku ölçüsü gerçek |
| 3 | **Seken ışık** (global illumination) | Cycles, tek ana güneş + HDRI; en az 3-4 sekme | ışın izleme; 2D'de yakın yüzeyin rengini gölgeye kat |
| 4 | **Kusur** (surface imperfections) | pürüzü gürültüyle değiştir, leke, çizik, kir, eğrilik; kopyaların dönüş, boy ve rengini oynat | aynı, maske ve gürültüyle |
| 5 | **Görünen ışık** (volumetric) | ince hacim veya ayrı huzme katmanı; toz, kar, buhar | huzme ve parçacık katmanı |
| 6 | **Kamera netliği** (depth of field) | gerçek objektif (35-85 mm), f/2-5.6, tek net nokta; elde tutulmuş gibi çok küçük titreme | derinlikle bulanıklık, hareket bulanıklığı |

## Sıra

1. Sahneyi gri kur, ölçüyü ve kamerayı onayla. 2. Altı şartı sırayla aç. 3. Aynı kareyi altısı kapalı ve açık çiz, yan yana bak: fark görünmüyorsa o şart yapılmamıştır. 4. Hepsi açıkken en zor kareyi tam boyda dene, sonra uzun render.

- Üründe kusur yok: etiket ve kap gerçek fotoğraftandır, kirletilmez, netliği hep üründe.
- Çizgi film veya anime tarzında 1, 2 ve 4 o tarza göre yumuşatılır; 3, 5 ve 6 kalır.
- `CLAUDE.md` içindeki 11 efektle birlikte uygulanır; teslimde ikisi de yazılır.
