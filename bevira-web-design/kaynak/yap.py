# Siteyi üretir: python3 kaynak/yap.py  ->  site/index.html
import json, html, re, os, sys
K=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,K); from icerik import *
C=os.path.join(K,'..','site'); J=json.load(open(K+'/urunler.json')); Y=json.load(open(K+'/yasal.json')); e=html.escape
P={u['slug']:u for u in J}
def iki(t,et='span'): return f'<{et} lang="tr">{e(t[0])}</{et}><{et} lang="en">{e(t[1])}</{et}>' if t[0]!=t[1] else e(t[0])
def tl(x): x=float(x); s=f'{x:,.2f}'.replace(',','_').replace('.',',').replace('_','.'); return s[:-3] if s.endswith(',00') else s
def fiyat(s):
    u=P[s]; a=f'<b>{tl(u["fiyat"])} TL</b>'
    if float(u['liste'])>float(u['fiyat']): a+=f'<del>{tl(u["liste"])} TL</del>'
    return f'<p class="fiyat">{a}</p>'
def yok(s): return s=='ecobe-hyaluronic-acid-boosting-ampoule'
def al(s,sinif='dugme'): return f'<span class="tukendi">{iki(("Tükendi","Sold out"))}</span>' if yok(s) else f'<a class="{sinif}" href="{CANLI}{s}">{iki(("Satın al","Buy"))}</a>'
def ic(s): return f'<button class="ince" data-urun="{s}">{iki(("İncele","Details"))}</button>'
def olcu(im):
    from PIL import Image; w,h=Image.open(f'{C}/g/u/{im}.webp').size; return f'width="{w}" height="{h}"'
def res(s,ek=''): im=U[s]['img']; return f'<img src="g/u/{im}.webp" {olcu(im)} alt="{e(U[s]["ad"][0])}" loading="lazy" decoding="async"{ek}>'
# --- dünyalar
W=''; ix=''
for i,d in enumerate(D):
    s=d['s']; ad=U[s]['ad'] if s else ('EcoBe Vegan Ampul Maskeler','EcoBe Vegan Ampoule Masks'); h='h1' if i==0 else 'h2'
    if s: sag=f'{fiyat(s)}<div class="is">{al(s)}{ic(s)}</div>'
    else: sag='<div class="dortlu">'+''.join(f'<button data-urun="{m}">{iki(a)}</button>' for m,a in zip(MASKELER,(('Aloe','Aloe'),('Cica','Cica'),('Kolajen','Collagen'),('Hiyalüronik asit','Hyaluronic acid'))))+f'</div>{fiyat(MASKELER[0])}'
    W+=f'<article class="dunya" data-i="{i}"><div class="sol"><{h}>{iki(ad)}</{h}><p>{iki(d["t"])}</p></div><ul class="icinde">'+''.join(f'<li>{iki(z)}</li>' for z in zip(*d['z']))+f'</ul><div class="sag">{sag}</div></article>'
    kf=U[s or MASKELER[0]]['img']; ix+=f'<button data-git="{i}"><img src="g/k/{kf}.webp" alt="" width="64" height="64"><span>{iki((d["k"][0][0]+d["k"][0][1:].replace("İ","i").replace("I","ı").lower(),d["k"][1].capitalize()))}</span></button>'
# --- bakım sırası
SR=''.join(f'<li class="r-{s}"><button data-urun="{s}">{res(s)}<span class="ad"><b>{iki(a)}</b><small>{iki((U[s].get("kisa") or U[s]["ad"]))}</small></span><span class="nasil">{iki(tuple(x.split(chr(10))[0].replace("1. ","") for x in U[s]["k"]))}</span></button></li>' for s,a,r in SIRA)
# --- ürün ızgarası
RENK={d['s']:d['r'] for d in D if d['s']}; 
for m,r in zip(MASKELER,(('#dfeccd','#8fb06a'),('#cfe7dc','#6aa58c'),('#f6d3e4','#c9749f'),('#cfe2f5','#6f9fd0'))): RENK[m]=r
SRA=['yagli-gul-suyu','saf-gul-yagi','atalik-akkunduz-unu','ecobe-jeju-green-tea-foam-cleanser','ecobe-green-calming-clear-toner','ecobe-vitamin-c-serum','ecobe-hyaluronic-acid-boosting-ampoule','ecobe-ceramide-cream','ecobe-peptide-eye-cream']+MASKELER
G=''.join(f'<li data-kat="{e(P[s]["kat"])}" class="r-{s}"><button class="foto" data-urun="{s}" aria-label="{e(U[s]["ad"][0])}">{res(s)}</button><h3>{iki(U[s]["ad"])}</h3><p class="marka">{e(P[s]["marka"])}, {e(P[s]["kat"])}</p>{fiyat(s)}<div class="is">{al(s)}{ic(s)}</div></li>' for s in SRA)
KT=''.join(f'<button data-kat="{"" if i==0 else e(k[0])}" aria-pressed="{"true" if i==0 else "false"}">{iki(k)}</button>' for i,k in enumerate(KAT))
# --- hakkımızda
H=''.join(f'<article><p class="tur">{iki(a)}</p><h3>{iki(b)}</h3><p>{iki(c)}</p></article>' for a,b,c in HAK['maddeler'])
KN=''.join(f'<div><h3>{iki(a)}</h3><p>{iki(b)}</p></div>' for a,b in HAK['kanal'])
# --- yasal
def yasal(k):
    L=Y[k]; o=f'<h2 tabindex="-1">{e(L[0])}</h2>'; lis=False
    for i,x in enumerate(L[1:],1):
        kisa=len(x)<75 and not x.endswith(('.',':',',')) and not x.startswith(('SATICI','ALICI','Web','BEV')); onceki=L[i-1]; mad=(lis or onceki.endswith(':')) and not (kisa and i+1<len(L) and len(L[i+1])>110)
        if mad and not(len(x)>150): 
            if not lis: o+='<ul>'; lis=True
            o+=f'<li>{e(x)}</li>'
            if x.endswith('.'): o+='</ul>'; lis=False
            continue
        if lis: o+='</ul>'; lis=False
        o+=f'<h3>{e(x)}</h3>' if kisa else f'<p>{e(x)}</p>'
    return o+('</ul>' if lis else '')
YA=''.join(f'<template id="y-{k}">{yasal(k)}</template>' for k in Y)
YL=''.join(f'<button data-yasal="{k}">{e(Y[k][0])}</button>' for k in ['garanti-ve-iade-kosullari','satis-sozlesmesi'])+f'<a href="{CANLI}uyelik-sozlesmesi">Üyelik Sözleşmesi</a>'+''.join(f'<button data-yasal="{k}">{e(Y[k][0])}</button>' for k in ['gizlilik-ve-guvenlik','teslimat-kosullari'])
# --- ayrıntı verisi
def icindekiler(u):
    t=html.unescape(re.sub(r'<[^>]+>','',u['ic'])); m=re.search(r'İçindekiler\]\s*(.+)',t,re.S); return re.sub(r'\s*\([\d.,]+ ppm\)','',re.sub(r'\s+',' ',m[1])).strip() if m else ''
V={}
for s in SRA:
    u=P[s]; x=U[s]; f=[g for g in u['foto']] ; V[s]=dict(ad=x['ad'],m=x['m'],k=x.get('k'),h=x.get('h'),img=x['img'],foto=f,ic=icindekiler(u),kod=u['kod'],barkod=u.get('barkod') or '',marka=u['marka'],kat=u['kat'],fiyat=tl(u['fiyat']),liste=tl(u['liste']) if float(u['liste'])>float(u['fiyat']) else '',yok=yok(s),r=RENK[s][:2])
SAHNE=[dict(k=d['k'],r=d['r'],img=[U[s]['img'] for s in ([d['s']] if d['s'] else MASKELER)],u=d['u'],**({'yz':d['yz']} if 'yz' in d else {})) for d in D]
ld=dict([('@context','https://schema.org'),('@type','Organization'),('name','Bevira Beauty'),('legalName','BEVİRA BEAUTY İÇ VE DIŞ TİCARET LİMİTED ŞİRKETİ'),('url',CANLI),('email','commercial@bevirabeauty.com'),('telephone','+90 545 965 4026')])
KY=RENK|{MASKELER[0]:D[9]['r']}; open(C+'/renk.css','w').write('/* yap.py üretir: her ürünün sahne renkleri */\n'+':root{'+''.join('--%s-%s:%s;'%(s,k,v) for s,r in KY.items() for k,v in zip('uas',r))+'}\n'+''.join('.r-%s{'%s+''.join('--%s:var(--%s-%s);'%(k,s,k) for k,_ in zip('uas',r))+'}\n' for s,r in KY.items()))
t=open(K+'/sablon.html').read()
for k,v in dict(DUNYALAR=W,INDEKS=ix,SIRA=SR,URUNLER=G,KATLAR=KT,MADDELER=H,KANAL=KN,YASAL=YA,YASALLINK=YL,BASLIK=iki(HAK['baslik']),P1=iki(HAK['p1']),P2=iki(HAK['p2']),SOZ=iki(HAK['soz']),VERI=json.dumps(V,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'),SAHNE=json.dumps(SAHNE,ensure_ascii=False,separators=(',',':')),LD=json.dumps(ld,ensure_ascii=False),CANLI=CANLI).items(): t=t.replace('{{'+k+'}}',v)
t=re.sub(r'\[\[(.*?)\|(.*?)\]\]',lambda m:iki((html.unescape(m[1]),html.unescape(m[2]))),t); assert '{{' not in t; open(C+'/index.html','w').write(t); print(len(t))
