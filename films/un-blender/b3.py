import sys; sys.path.insert(0,'/home/user/isblender'); from motor import *
def g():
    ortak(dag=1,zem=0,dere=0); golge(cavity=False); K=[M.basak(f'Kaynak_{i}',i+1,link=False) for i in range(3)]; b0=((0,7,0),23,-30,34); b1=((.3,8.5,1.2),19,8,15); bakis(*b0); S['x'],S['y']=600,900; yield
    z=M.zemin(); sec(z); isaret('Grid'); yield from bekle(5); w=M.dere(); sec(w); yield from mv(*px((-1.5,2,0)),6); c=M.cakil(); sec(c); yield from bekle(4)
    T=M.tarla_yerleri(); col=M.koleksiyon('Tarla'); i=0; n=100
    for f in range(n):
        t=(f+1)/n; bakis(*[ara(p,q,ez(t)) for p,q in zip(b0,b1)]); hd=int(len(T)*(.0006*f+(t**2.4)*.94)) if f<n-1 else len(T); 
        if hd>i:
            M.tarla_ekle(T[i:hd],K,col,i); i=hd; hedef=px(T[max(0,i-1-rng.randrange(min(i,1+i//4)))][:3]); S['x'],S['y']=ara((S['x'],S['y']),hedef,.45); S['b']=f%2
        if f%16==0: isaret('Alt D' if f%32 else 'R Z')
        if f%5==0 and i>3:
            for o in col.objects:
                if o.select_get(): o.select_set(False)
            for o in list(col.objects)[-max(1,(hd//30)):]: o.select_set(True)
        yield
    S['b']=0
    bpy.context.view_layer.update(); [o.select_set(False) for o in bpy.context.view_layer.objects if o]
    yield from surukle('MIDDLEMOUSE',S['x']+110,S['y']-8,8)
basla(g)
