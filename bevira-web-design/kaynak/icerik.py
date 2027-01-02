# Bevira sitesinin içeriği. Metinler bevirabeauty.com'dan (2 Ocak 2027); site İngilizce yazdıysa Türkçesi bizim çevirimiz.
# Bilerek alınmayanlar: "325 MHz" ve "enerji" cümleleri, "Hepimize Şifa Olsun", içindekilerdeki ppm sayıları.
CANLI = 'https://bevirabeauty.com/'

MASKE_KUL = ('1. Yüzünüzü yıkadıktan sonra tonerle cildinizi hazırlayın.\n2. Maskeyi paketinden çıkarın ve gözlerinizle burnunuza uygun olacak şekilde yüzünüze yerleştirin.\n3. Maskeyi 20 dakika yüzünüzde tuttuktan sonra çıkarın ve nazik dokunuşlarla maskeden kalan konsantre sıvıyı yüzünüze yedirin.\nAçıldıktan sonra hemen kullanınız.',
  '1. After washing your face, use toner to smooth out your skin.\n2. Take out the sheet and apply it to your face, aligning it with the eyes and nose.\n3. After 20 minutes, remove the mask and pat the remaining ampoule on the skin to absorb it.\nUse immediately after opening.')
MASKE_HACIM = ('1 maske (1 paket) 25 ml. 1 kutu 10 maske, her biri 25 ml.', '1 sheet (1 pouch) 25 ml. 1 box 10 sheets, 25 ml each.')

# slug: ad(tr,en), metin(tr,en), kullanım(tr,en), hacim(tr,en)
U = {
 'yagli-gul-suyu': dict(img='yagli-gul-suyu', ad=('Yağlı Gül Suyu', 'Rose Oil Water'),
   m=("%100, içilebilir saflıkta, doğal yağlı gül suyu. Isparta'nın otantik Rosa Damascena güllerinden, buhar distilasyonu ile üretildi. Distilasyon sırasında doğal olarak ortaya çıkan saf gül yağını da barındırır. İçinde hiçbir katkı yok. Şişelemesinde plastik değil, sizi ve dünyayı düşünerek cam kullandık.",
      "100% food grade Rose Oil Water. It's gently steam distilled from authentic Rosa Damascena roses, with naturally occurring traces of pure rose essential oil. Considering you and the future of our planet, we use glass instead of plastic bottling."),
   h=('200 ml', '200 ml')),
 'saf-gul-yagi': dict(img='saf-gul-yagi', ad=('Saf Gül Yağı', 'Pure Rose Oil'),
   m=("%100 saflıkta Rosa Damascena güllerinin yağı. Katkısız. Sadece saf gül özü.",
      "100% pure Rosa Damascena essential oil, made from authentic Damask Roses grown in Isparta, Türkiye. Nothing added. Nothing unnecessary. Just the pure, beautiful essence of the rose."),
   h=('5 ml', '5 ml')),
 'atalik-akkunduz-unu': dict(img='atalik-akkunduz-unu', ad=('Atalık Akkunduz Unu', 'Ancestral Akkunduz Flour'),
   m=("Atalık kadim \"Akkunduz\" buğdayı, Yozgat'a bağlı Devecipınar köyünde, yabani ot ve zararlı böcek ilacı dahil hiçbir zirai ilaç konulmadan ve hiçbir kimyasal gübre kullanılmadan yetiştirildi. Buğdaylarımız Kayseri'de taş değirmende, kepeği ayrılmadan, yüzlerce yıl öncesindeki orijinal yöntemlerle öğütüldü.",
      "The ancient, ancestral \"Akkunduz\" wheat was grown in the village of Devecipınar, Yozgat, without any pesticide, including weed and insect killers, and without any chemical fertiliser. It was stone-milled in Kayseri with the bran left in, using the original methods of centuries ago."),
   h=('1 kg', '1 kg')),
 'ecobe-jeju-green-tea-foam-cleanser': dict(img='ecobe-jeju-kopuk', ad=('EcoBe Jeju Green Tea Foam Cleanser',)*2,
   m=('Yeşil çay özü ve doğal içerikler cildi nazikçe ve etkili biçimde temizler.', 'Green tea extract and natural ingredients gently and thoroughly cleanse the skin.'),
   k=('Az miktarda su ekleyerek yumuşak bir köpük oluşturun, cilde nazikçe masaj yaparak uygulayın ve ardından ılık suyla durulayın.', 'Add a small amount of water to create a soft foam and gently massage onto the skin, then rinse off with lukewarm water.'), h=('100 ml', '100 ml')),
 'ecobe-green-calming-clear-toner': dict(img='ecobe-toner', ad=('EcoBe Green Calming Clear Toner',)*2,
   m=('Doğal içerikler ölü deri hücrelerini nazikçe arındırır, Calming 5 Complex™ ise cildinizi gün boyu yatıştırır.', 'Natural ingredients exfoliate dead skin cells gently and Calming 5 Complex™ soothes your skin throughout the day.'),
   k=('Temizlik sonrası yumuşak bir pamuğu tonerle nemlendirin, cilde nazikçe uygulayın ve ardından hafifçe vurarak emilmesini sağlayın.', 'After cleansing, soak a soft cotton pad with toner and gently wipe along the skin, then pat lightly for absorption.')),
 'ecobe-hyaluronic-acid-boosting-ampoule': dict(img='ecobe-hyaluronik-ampul', ad=('EcoBe Hyaluronic Acid Boosting Ampoule',)*2,
   m=('8 katmanlı Hiyalüronik Asit ile cildinizi derinlemesine nemlendirir ve nem dolu bir görünüm kazandırır.', 'Deeply hydrates and provides moisture-rich skin with 8 layers of Hyaluronic Acid.'),
   k=('Uygun miktarda cilde uygulayın ve tam emilim için nazikçe vurarak yedirin.', 'Apply a suitable amount to the skin and gently pat to enhance full absorption.')),
 'ecobe-vitamin-c-serum': dict(img='ecobe-c-vitamini-serum', ad=('EcoBe Vitamin C Serum',)*2,
   m=('Yoğun C Vitamini içeriği, cildinizdeki koyu leke ve dengesiz görünümlü bölgelerin daha aydınlık görünmesine yardımcı olur.', 'Rich in Vitamin C, helps brighten dark spots and uneven areas on the skin.'),
   k=('Uygun miktarda cilde uygulayın ve tam emilim için nazikçe vurarak yedirin.', 'Apply a suitable amount to the skin and gently pat to enhance full absorption.')),
 'ecobe-ceramide-cream': dict(img='ecobe-seramid-krem', ad=('EcoBe Ceramide Cream',)*2,
   m=('Seramid Kompleksi cilt bariyerini güçlendirir.', 'The Ceramide Complex strengthens the skin barrier.'),
   k=('Yeterli miktarda alın ve emilimi artırmak için cilde nazikçe bastırarak uygulayın.', 'Apply an adequate amount and gently press into the skin to enhance absorption.'), h=('50 ml', '50 ml')),
 'ecobe-peptide-eye-cream': dict(img='ecobe-peptit-goz-kremi', ad=('EcoBe Peptide Eye Cream',)*2,
   m=('İpeksi doku, 13 peptit ile ince çizgilerin görünümünü iyileştirmeye yardımcı olur.', 'Silky texture helps refine fine lines with 13 peptides.'),
   k=('Az miktarda alın, emilene kadar göz çevresine nazikçe masaj yaparak uygulayın.', 'Apply a small amount and gently massage around the eye area until absorbed.')),
 'ecobe-aloe-vegan-ampoule-sheet-mask': dict(img='ecobe-maske-aloe', ad=('EcoBe Aloe Vegan Ampul Yüz Maskesi', 'EcoBe Aloe Vegan Ampoule Sheet Mask'),
   m=('Taze aloe vera bitkisiyle yoğunlaştırılmış olan bu maske kuru ve pürüzlü ciltleri nemlendirir ve yumuşatır.', 'Infused with fresh aloe, this mask softens dry, rough skin and leaves it soft and hydrated.'), k=MASKE_KUL, h=MASKE_HACIM),
 'ecobe-cica-vegan-ampoule-sheet-mask': dict(img='ecobe-maske-cica', ad=('EcoBe Cica Vegan Ampul Yüz Maskesi', 'EcoBe Cica Vegan Ampoule Sheet Mask'),
   m=('Centella Asiatica (Kaplan Otu) özü ile güçlendirilen maskemiz cildinizi nemlendirecek ve yumuşatacak.', 'Packed with Centella Asiatica Extract, this mask softens and hydrates skin.'), k=MASKE_KUL, h=MASKE_HACIM),
 'ecobe-collagen-vegan-ampoule-sheet-mask': dict(img='ecobe-maske-collagen', ad=('EcoBe Kolajen Vegan Ampul Yüz Maskesi', 'EcoBe Collagen Vegan Ampoule Sheet Mask'),
   m=('Yüze tazelik ve ferahlık katan bu maske, havuçtan elde edilmiş bitki bazlı kolajen ile üretilmiştir.', 'Packed with plant-based collagen from carrots, this mask leaves skin feeling refreshed and comfortable.'), k=MASKE_KUL, h=MASKE_HACIM),
 'ecobe-hyaluronic-acid-vegan-ampoule-sheet-mask': dict(img='ecobe-maske-hyaluronik', ad=('EcoBe Hiyalüronik Asit Vegan Ampul Yüz Maskesi', 'EcoBe Hyaluronic Acid Vegan Ampoule Sheet Mask'),
   m=('Yedi çeşit hiyalüronik asit ile yoğunlaştırılmış maske, yüzünüzü nemlendirir ve kuru, mat cildinizi canlandırır.', 'Packed with seven types of hyaluronic acid, this mask hydrates and refreshes dry, dull skin.'), k=MASKE_KUL, h=MASKE_HACIM),
}

# Dünyalar: kelime(tr,en), slug, renk üst/alt/su/parıltı, kısa metin, içindeki malzemeler (tr,en), uçanlar
# uçan: dosya, x, y (ekran merkezine göre, yükseklik birimi), boy, derinlik (>0 önde, <0 arkada), dönüş
D = [
 dict(k=('GÜL','ROSE'), s='yagli-gul-suyu', r=('#f6c3c9','#cf5a74','#7d1632','#fff0ec'), t=("Isparta'nın otantik Rosa Damascena güllerinden, buhar distilasyonu ile. İçinde hiçbir katkı yok.","Gently steam distilled from authentic Rosa Damascena roses of Isparta. Nothing added."),
   z=(['Rosa Damascena','Saf gül yağı izleri','Cam şişe'],['Rosa Damascena','Traces of pure rose oil','Glass bottle']),
   u=[('gul',-.66,-.05,.34,.5,-12),('gonca',.62,-.2,.26,.3,18),('gul',.50,.16,.17,-.4,30),('gonca',-.40,-.3,.13,-.6,-30)]),
 dict(k=('ÖZ','PURE'), s='saf-gul-yagi', r=('#f3b25e','#a8480f','#4a1a05','#ffe3b0'), t=('%100 saflıkta Rosa Damascena güllerinin yağı. Sadece saf gül özü.','100% pure Rosa Damascena essential oil. Just the essence of the rose.'),
   z=(['Rosa Damascena','Isparta, Türkiye','Katkısız'],['Rosa Damascena','Isparta, Türkiye','Nothing added']),
   u=[('yagdamla',-.52,-.14,.2,.5,0),('gul',.58,.02,.34,.4,14),('yagdamla',.36,-.32,.1,-.4,0),('yagdamla',-.34,.1,.075,.2,0),('gonca',-.72,.14,.22,.2,-20)]),
 dict(k=('BUĞDAY','WHEAT'), s='atalik-akkunduz-unu', r=('#f2d58c','#bd7f22','#5a350a','#fff3cf'), t=("Yozgat'ta zirai ilaçsız yetişti, Kayseri'de taş değirmende, kepeği ayrılmadan öğütüldü.","Grown in Yozgat without pesticides, stone-milled in Kayseri with the bran left in."),
   z=(['Akkunduz buğdayı','Taş değirmen','Kimyasal gübresiz'],['Akkunduz wheat','Stone mill','No chemical fertiliser']),
   u=[('basak',-.56,-.1,.46,.4,-14),('basak2',.58,-.12,.48,.5,16),('basak2',.38,-.16,.3,-.4,34),('basak',-.36,-.2,.28,-.5,20)],
   yz=[('tabak',.27,.655,.20,.15,.462,.27),('tabak',.725,.705,.33,.84,.505,.36)]),
 dict(k=('ÇAY','TEA'), s='ecobe-jeju-green-tea-foam-cleanser', r=('#cfe59a','#5d8c35','#1e3d14','#f5ffdd'), t=('Yeşil çay özü ve doğal içerikler cildi nazikçe ve etkili biçimde temizler.','Green tea extract and natural ingredients gently and thoroughly cleanse the skin.'),
   z=(['Jeju yeşil çayı','Okaliptüs yaprağı','Çam yaprağı'],['Jeju green tea','Eucalyptus leaf','Pine leaf']),
   u=[('cay',-.58,-.12,.34,.5,-16),('okaliptus',.62,-.12,.38,.4,10),('kopuk',.46,.2,.2,.3,0),('cam',-.4,-.28,.24,-.5,24),('kabarcik',-.38,.2,.12,.5,0),('kabarcik3',.34,-.33,.13,-.3,0)]),
 dict(k=('SAKİN','CALM'), s='ecobe-green-calming-clear-toner', r=('#bfe9e4','#37989a','#0c4349','#effffc'), t=('Ölü deri hücrelerini nazikçe arındırır, Calming 5 Complex™ cildinizi gün boyu yatıştırır.','Gently exfoliates dead skin cells while Calming 5 Complex™ soothes your skin all day.'),
   z=(['Centella asiatica','Lavanta','Papatya'],['Centella asiatica','Lavender','Chamomile']),
   u=[('centella2',-.58,-.06,.38,.4,-8),('lavanta',.58,-.1,.42,.5,10),('papatya',-.38,-.3,.15,-.4,0),('papatya',.4,.22,.17,.4,20),('centella',.34,-.28,.17,-.6,30)]),
 dict(k=('SU','WATER'), s='ecobe-hyaluronic-acid-boosting-ampoule', r=('#b9dcf7','#2f78c4','#0b2f66','#f0f9ff'), t=('8 katmanlı Hiyalüronik Asit ile cildinizi derinlemesine nemlendirir.','Deeply hydrates with 8 layers of Hyaluronic Acid.'),
   z=(['Hiyalüronik asit','Şakayık özü','Pantenol'],['Hyaluronic acid','Peony extract','Panthenol']),
   u=[('su1',-.5,-.06,.42,.4,0),('su2',.56,-.1,.44,.5,8),('damla',.38,.2,.1,.4,0),('damla2',-.34,-.3,.12,-.3,0),('zerre',.34,-.3,.24,-.4,0),('sakayik',-.72,.2,.24,.2,-10)]),
 dict(k=('GÜNEŞ','SUN'), s='ecobe-vitamin-c-serum', r=('#ffe79a','#ef9a17','#8a4300','#fffbe0'), t=('Yoğun C Vitamini, koyu leke ve dengesiz görünümlü bölgelerin daha aydınlık görünmesine yardımcı olur.','Rich in Vitamin C, helps brighten dark spots and uneven areas on the skin.'),
   z=(['C vitamini','Limon özü','Kakadu eriği'],['Vitamin C','Lemon extract','Kakadu plum']),
   u=[('limon',-.56,-.08,.34,.5,-14),('limon2',.6,-.06,.34,.4,12),('erik',.38,.2,.2,.3,0),('limon',.36,-.31,.15,-.5,40),('limon2',-.4,-.3,.14,-.4,-20)]),
 dict(k=('KORU','GUARD'), s='ecobe-ceramide-cream', r=('#f6dfc6','#c98d5c','#5f3415','#fff7ec'), t=('Seramid Kompleksi cilt bariyerini güçlendirir.','The Ceramide Complex strengthens the skin barrier.'),
   z=(['Seramid kompleksi','Niasinamid','Skualan'],['Ceramide complex','Niacinamide','Squalane']),
   u=[('surme',-.58,-.06,.42,.5,-8),('krem',.58,-.1,.3,.4,0),('krem',-.36,-.3,.13,-.5,0),('surme',.42,.21,.22,.2,30)]),
 dict(k=('İPEK','SILK'), s='ecobe-peptide-eye-cream', r=('#eccbe6','#a25a9f','#47164c','#fff0fc'), t=('İpeksi doku, 13 peptit ile ince çizgilerin görünümünü iyileştirmeye yardımcı olur.','Silky texture helps refine fine lines with 13 peptides.'),
   z=(['13 peptit','Shea yağı','Jojoba'],['13 peptides','Shea butter','Jojoba']),
   u=[('ipek',-.56,-.06,.5,.5,-6),('ipek',.58,-.1,.46,.4,150),('shea',.4,.21,.2,.3,0),('sakayik',-.38,-.3,.15,-.5,0)]),
 dict(k=('MASKE','MASK'), s=None, r=('#c6cf9f','#6b7140','#272b12','#fbffe6'), t=('Dört vegan ampul maske: aloe, cica, kolajen ve hiyalüronik asit.','Four vegan ampoule sheet masks: aloe, cica, collagen and hyaluronic acid.'),
   z=(['Aloe','Cica','Kolajen','Hiyalüronik asit'],['Aloe','Cica','Collagen','Hyaluronic acid']),
   u=[('aloe',-.7,-.12,.34,.5,-10),('havuc',.72,-.1,.27,.4,0),('centella',.58,.2,.2,.3,10),('aloe2',-.52,.22,.24,.2,0),('damla',.44,-.33,.09,-.3,0)]),
]
MASKELER = ['ecobe-aloe-vegan-ampoule-sheet-mask','ecobe-cica-vegan-ampoule-sheet-mask','ecobe-collagen-vegan-ampoule-sheet-mask','ecobe-hyaluronic-acid-vegan-ampoule-sheet-mask']

SIRA = [('ecobe-jeju-green-tea-foam-cleanser',('Temizle','Cleanse'),3),('ecobe-green-calming-clear-toner',('Hazırla','Prepare'),4),('ecobe-aloe-vegan-ampoule-sheet-mask',('Maske','Mask'),9),('ecobe-vitamin-c-serum',('Serum','Serum'),6),('ecobe-peptide-eye-cream',('Göz çevresi','Eyes'),8),('ecobe-ceramide-cream',('Krem','Cream'),7)]

KAT = [('Tümü','All'),('Turkish Local','Turkish Local'),('Skincare','Skincare'),('Face Mask','Face Mask'),('Healthy','Healthy'),('Deodorant / Parfume','Deodorant / Parfume')]

HAK = dict(
 baslik=('Güzelliğin ilhamı doğadan','Beauty inspired by nature'),
 p1=("2026'da kurulan Bevira Beauty, yüksek kaliteli, doğal ve sağlık odaklı cilt bakımı ve kozmetik ürünleri sunmaya adanmış premium bir sağlık ve güzellik perakendecisi ve yaşam tarzı markasıdır.","Established in 2026, Bevira Beauty is a premium health and beauty retailer and lifestyle brand dedicated to providing high-quality, natural and health-focused skincare and cosmetic products."),
 p2=('Yenilikçi dünya güzellik rutinleri ile özgün Türk güzellik geleneklerini bir araya getiriyoruz. Özenle seçilmiş ürün portföyümüz ve çok kanallı yaklaşımımızla, günlük bakım ritüellerinde şeffaflık, etkinlik ve sorumlu tedarik arayan bilinçli tüketicilere hizmet veriyoruz.','We bridge the gap between innovative global beauty routines and authentic Turkish beauty traditions. Through a carefully curated product portfolio and an omnichannel approach, we serve health-conscious consumers seeking transparency, efficacy and responsible sourcing in their daily beauty rituals.'),
 maddeler=[
  (('Misyonumuz','Our mission'),('Sağlıklı cilt, doğal güzellik','Healthy skin, natural beauty'),('Doğal güzelliği öne çıkaran ve uzun vadeli cilt sağlığını destekleyen, özenle seçilmiş güzellik ürünleri ve kozmetiklerle herkesin sağlıklı, ışıltılı bir cilde ulaşmasına destek olmak.','To help everyone achieve healthy, radiant skin through thoughtfully curated beauty products and cosmetics designed to enhance natural beauty while supporting long-term skin health.')),
  (('Vizyonumuz','Our vision'),('Bilinçli güzelliğin geleceği','The future of conscious beauty'),('Yenilikçi Kore cilt bakımı felsefesini özgün Akdeniz güzellik gelenekleriyle buluşturan, sade ve bilinçli bir bakım anlayışını yayan, etik ve doğal güzelliğin güvenilir adresi olmak.','To become a trusted destination for ethical and natural beauty, connecting innovative Korean skincare philosophy with authentic Mediterranean beauty traditions and promoting a mindful, skinimalist approach to wellness.')),
  (('Felsefemiz','Our philosophy'),('Daha az karmaşa, daha çok bakım','Less complexity, more care'),('Güzelliğin basit, etkili ve bilinçli olması gerektiğine inanıyoruz. Özenle seçilmiş içeriklere, amacı belli rutinlere ve cildinizle uyum içinde çalışan ürünlere odaklanıyoruz.','We believe beauty should be simple, effective and intentional. Our approach focuses on carefully selected ingredients, purposeful routines and products that work in harmony with your skin.')),
  (('Sözümüz','Our commitment'),('Ayak izi daha hafif bir güzellik','Beauty with a lighter footprint'),('Sürdürülebilirlik, Bevira Beauty felsefesinin temel bir parçasıdır. Susuz güzellik konseptleri ve biyobozunur ambalaj gibi girişimlerle çevreye etkisi daha düşük çözümleri desteklemeyi amaçlıyor, tedarik ve ürün geliştirmede daha sorumlu yollar aramayı sürdürüyoruz.','Sustainability is an essential part of the Bevira Beauty philosophy. We seek to support lower-impact beauty solutions through initiatives such as waterless beauty concepts and biodegradable packaging, while continuously exploring more responsible approaches to sourcing and product development.')),
 ],
 kanal=[
  (('Online deneyim','Online experience'),('Doğrudan tüketiciye satış platformumuz, özenle seçilmiş güzellik ürünlerini bilgilendirici içerikler, cilt bakımı rehberliği ve glass-skin ile doğal güzellik rutinlerine dair bilgilerle birlikte sunar.','Our D2C platform provides carefully selected beauty products alongside educational content, skincare guidance and insights into glass-skin and natural beauty routines.')),
  (('Mağaza deneyimi','Retail presence'),('Kişiye özel cilt bakımı danışmanlığı ve cilt analizi deneyimleriyle kişisel bir güzellik deneyimi sunmak için tasarlanmış butik mağazalar.','Boutique physical locations designed to create a personalized beauty experience, including individual skincare consultations and diagnostic experiences.')),
 ],
 soz=('Doğanın yenilikle buluştuğu, geleneğin güzelliğin geleceğine dönüştüğü yer.','Where nature meets innovation, and tradition becomes the future of beauty.'))
