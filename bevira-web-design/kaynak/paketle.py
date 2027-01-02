# Siteyi birkaç dosyaya toplar (önizleme bağlantısı için): python3 kaynak/paketle.py <çıktı klasörü>
import sys, os, re, base64, glob, json
K = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site'))
O = sys.argv[1]
os.makedirs(O, exist_ok=True)
b = lambda p: base64.b64encode(open(p, 'rb').read()).decode()
P = {os.path.relpath(f, K): b(f) for f in glob.glob(K + '/g/**/*.webp', recursive=True)}
E = {k: P.pop(k) for k in list(P) if k.startswith('g/su2/')}  # büyük ekran karesi: sonradan yüklenir
open(O + '/paket2.js', 'w').write('window.PKEKLE(' + json.dumps(E, separators=(',', ':')) + ')')
JS = """,B={},U={};
window.PKB=p=>B[p]||(B[p]=new Blob([Uint8Array.from(atob(D[p]),c=>c.charCodeAt(0))],{type:'image/webp'}));
window.PKT=p=>D[p]?U[p]||(U[p]=URL.createObjectURL(PKB(p))):p;
window.PKEKLE=e=>Object.assign(D,e);window.PKEK=()=>new Promise(c=>{const s=document.createElement('script');s.src='paket2.js';s.onload=s.onerror=c;document.head.append(s)});
document.querySelectorAll('img[data-p]').forEach(i=>{i.src=PKT(i.dataset.p)});
})();
"""
open(O + '/paket.js', 'w').write('(()=>{const D=' + json.dumps(P, separators=(',', ':')) + JS)
F = re.sub(r'url\(([\w-]+\.woff2)\)', lambda m: 'url(data:font/woff2;base64,' + b(K + '/font/' + m[1]) + ')', open(K + '/font/font.css').read())
open(O + '/stil.css', 'w').write(F + open(K + '/stil.css').read() + open(K + '/renk.css').read())
h = open(K + '/index.html').read()
h = re.sub(r'<link rel="(icon|preload)"[^>]*>\n?', '', h)
h = h.replace('<link rel="stylesheet" href="font/font.css">', '').replace('<link rel="stylesheet" href="renk.css">', '')
h = re.sub(r' src="(g/[^"]+)"', r' data-p="\1"', h)
h = h.replace('<script src="imbik.js">', '<script src="paket.js"></script><script src="imbik.js">')
open(O + '/index.html', 'w').write(h)
for f in ('imbik.js', 'sahne.js', 'uygulama.js'):
    open(O + '/' + f, 'w').write(open(K + '/' + f).read())
print({f: os.path.getsize(O + '/' + f) for f in os.listdir(O)})
