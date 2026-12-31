# film2.cpp -> film4k.cpp : mantıksal ölçü 1080x1920 kalır, piksel döngüleri Q kat (2160x3840)
import re,sys
src,dst=sys.argv[1:3]; s=re.sub(r'\bQ\b','QQ',open(src).read())
def d(a,b,n=1):
    global s
    c=s.count(a)
    if c!=n: print('UYARI',c,'!=',n,':',a[:90]); 
    s=s.replace(a,b)
exec(open(sys.argv[3]).read())
for ek in sys.argv[4:]: exec(open(ek).read())
open(dst,'w').write(s)
