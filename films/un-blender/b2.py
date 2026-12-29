import sys; sys.path.insert(0,'/home/user/isblender'); from motor import *
def g():
    sil(); M.mat_basak(); golge(cavity=True); bakis((0,0,0),7,20,18); S['x'],S['y']=330,640; yield
    yield from ekle('uv','uv sph'); o=bpy.context.object; sec(o)
    yield from tus('S','S'); yield from tus('X','X',n=1); yield from yaz('0.55'); yield from tus('RET','Enter')
    yield from tus('TAB','Tab',n=3); yield from surukle('MIDDLEMOUSE',S['x']+90,S['y']+30,7); yield from tus('S','S',n=1); yield from tus('Z','Z',n=1); yield from yaz('1.6'); yield from tus('RET','Enter'); yield from tus('TAB','Tab',n=2)
    bpy.data.objects.remove(o); parc=M.basak_parcalari(random.Random(1)); govde=[p for p in parc if p[0] in('tane','kilcik')]; mt=M.mat_basak(); L=[]
    c0=govde[0][1].mean(0); b0=(tuple(c0),.34,20,18); b1=((0,0,1.66),1.12,130,8); N=len(govde); i=0; n=118
    for f in range(n):
        t=(f+1)/n; bakis(*[ara(p,q,ez(min(1,t*1.05))) for p,q in zip(b0,b1)]); hd=max(f/6,N*t**1.35) if f<12 else N*t**1.35
        while i<N and i<=hd:
            k,V,F=govde[i]; q=M.mesh('Tane' if k=='tane' else 'Kilcik',V,F,mat=mt); L.append(q); sec(q); i+=1
        S['x'],S['y']=ara((S['x'],S['y']),px(L[-1].data.vertices[0].co),.75); S['b']=f%3==0
        if f%14==0: isaret('Shift D')
        yield
    while i<N: k,V,F=govde[i]; L.append(M.mesh('Tane',V,F,mat=mt)); i+=1
    S['b']=0; yield from tus('A','A',n=1)
    for q in L: q.select_set(True)
    yield from bekle(3); isaret('Ctrl J')
    for q in L: bpy.data.objects.remove(q)
    V,F=M.birlestir(govde); a=M.mesh('Basak',V,F,mat=mt); sec(a); yield from bekle(4)
    ek=[p for p in parc if p[0] not in('tane','kilcik')]; b2=((0,0,1.08),2.75,175,8)
    def e(i,t):
        if i in(3,9,15): k,V,F=ek[i//6]; q=M.mesh({'sap':'Sap','yaprak':'Yaprak'}[k],V,F,mat=mt); sec(q); S['b']=1
        else: S['b']=0
        S['x']+=rng.uniform(-3,5); S['y']-=3
    yield from gez(b1,b2,24,e)
    for q in list(bpy.data.objects): bpy.data.objects.remove(q)
    a=M.basak(); sec(a); yield from tus('TAB','Tab',n=3); yield from surukle('MIDDLEMOUSE',S['x']-160,S['y']+20,9); yield from tus('TAB','Tab',n=2)
basla(g)
