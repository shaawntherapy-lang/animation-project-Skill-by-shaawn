import re,json
# ---- yazılar ----
VO=[(.35,0.084,2.62),(4.15,2.884,5.38),(6.85,5.588,10.32),(11.8,10.468,14.24),(15.75,14.404,17.32),(18.95,17.524,19.36),(20.95,19.524,20.62),(22.15,20.724,21.94),(23.3,22.084,23.80)]
json.dump(VO,open('vo.json','w'))
def of(i,x): return round(VO[i][0]+x-VO[i][1],3)
B=[ # yer, satırlar[(kelime, zaman, vurgu)], en, giriş, çıkış
('',[[('Güzellik,',.35,0)],[('hiç',of(0,1.044),0),('karmaşık',of(0,1.284),1)],[('olmadı.',of(0,1.764),0)]],'Beauty was never complicated.',.35,3.75),
('',[[('Doğa,',4.15,1),('her',of(1,3.524),0),('şeyi',of(1,3.684),0)],[('zaten',of(1,4.004),0),('vermişti.',of(1,4.524),0)]],'Nature had already given us everything.',4.15,6.5),
('ISPARTA, TÜRKİYE',[[('Isparta’nın',6.85,0),('gülü',of(2,6.244),1)],[('buharla',of(2,6.964),0),('damıtıldı,',of(2,7.444),0)],[('içine',of(2,8.324),0),('hiçbir',of(2,8.724),0),('şey',of(2,9.124),0)],[('katılmadı.',of(2,9.364),0)]],'Isparta’s rose, steam-distilled. Nothing added.',6.8,11.35),
('YOZGAT, TÜRKİYE',[[('Kadim',11.8,0),('buğday',of(3,10.804),1)],[('zirai',of(3,11.684),0),('ilaçsız,',of(3,12.284),0)],[('taş',of(3,13.044),0),('değirmende.',of(3,13.284),0)]],'Ancient wheat. No pesticides, stone-ground.',11.75,15.55),
('JEJU, KORE',[[('Ve',15.75,0),('Kore’nin',of(4,14.644),0)],[('Jeju',of(4,15.204),0),('adasından,',of(4,15.524),0)],[('yeşil',of(4,16.324),1),('çay.',of(4,16.724),1)]],'And green tea, from Korea’s Jeju Island.',15.85,18.55),
('',[[('Biz,',18.95,0)],[('özenle',of(5,18.084),1),('seçtik.',of(5,18.564),0)]],'We chose with care.',18.95,20.8),
('',[[('Doğal',20.95,1),('içerik.',of(6,19.844),0)],[('Gerçek',22.15,1),('kalite.',of(7,21.204),0)],[('Cildinle',23.3,0),('uyum',of(8,22.724),1),('içinde.',of(8,22.964),0)]],'Natural ingredients. Genuine quality.<br>In harmony with your skin.',20.95,26.1)]
H=[];T=[]
for i,(yer,sat,en,a,b) in enumerate(B):
    w=0; h=[]
    for l in sat:
        x=[]
        for k,t,v in l: x.append(f'<span id="k{i}_{w}"{" class=v" if v else ""}>{k}</span>'); T.append(f'gor("#k{i}_{w}",{t-.06:.3f});'); w+=1
        h.append('<div>'+''.join(x)+'</div>')
    d=round(b-a+.02,3) if i<6 else round(26.1-a,3)
    H.append(f'<div id="y{i}" data-track-kind="captions" class="clip yazi{" son" if i==6 else ""}" style="top:{262 if yer else 296}px" data-start="{a-.05:.2f}" data-duration="{d+.05:.2f}" data-track-index="{2+i%2}">'+(f'<div class="yer" id="p{i}">{yer}</div>' if yer else '')+'<div class="tr">'+''.join(h)+f'</div><div class="en" id="e{i}">{en}</div></div>')
    if yer: T.append(f'tl.fromTo("#p{i}",{{opacity:0,x:-26}},{{opacity:1,x:0,duration:.9,ease:"power2.out"}},{a:.3f});')
    T.append(f'tl.fromTo("#e{i}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:.7,ease:"power2.out"}},{a+.12:.3f});')
    if i<6: T.append(f'tl.to("#y{i}",{{opacity:0,y:-22,filter:"blur(6px)",duration:.38,ease:"power2.in"}},{b-.42:.3f});')
f=open('film/index.html').read()
f=re.sub(r'<!--YAZI-->.*?(?=</div>\n<script src="assets/veri.js">)|<!--YAZI-->',lambda m:'<!--YAZI-->\n'+'\n'.join(H)+'\n',f,count=1,flags=re.S)
f=re.sub(r'/\*TL\*/.*?let hazir',lambda m:'/*TL*/\nconst gor=(q,t)=>tl.fromTo(q,{opacity:0,y:34,filter:"blur(9px)"},{opacity:1,y:0,filter:"blur(0px)",duration:.5,ease:"power3.out"},t);\n'+'\n'.join(T)+'\nlet hazir',f,flags=re.S)
f=f.replace("window.ATLA=t=>{tl.seek(t);renderAt(t)}","window.ATLA=t=>{tl.seek(t);document.querySelectorAll('.clip').forEach(e=>{const a=+e.dataset.start;e.style.visibility=t>=a&&t<a+ +e.dataset.duration?'visible':'hidden'});renderAt(t)}")
open('film/index.html','w').write(f)
