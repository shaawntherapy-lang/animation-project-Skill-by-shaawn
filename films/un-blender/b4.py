import sys; sys.path.insert(0,'/home/user/isblender'); from motor import *
def g():
    ortak(dag=1,tarla=500 if False else 0); golge(); ah=bpy.data.materials['Eski_Ahsap']; ks=bpy.data.materials['Kesme_Tas']; c=(M.MX,M.MY,.5); b0=(c,8.5,-34,24); b1=((M.MX,M.MY-.2,.8),8.2,26,16); bakis(*b0); S['x'],S['y']=400,700; yield
    # duvar: taş taş
    P=[]; rows=[M.tas_sirasi(k) for k in range(12)]; tas=[]
    for V,F in rows:
        for i in range(0,len(V),8): tas.append((V[i:i+8],[tuple(v-i for v in f) for f in F[i//8*6:i//8*6+6]]))
    VV=np.concatenate([t[0] for t in tas]); FF_=[tuple(v+8*i for v in f) for i,t in enumerate(tas) for f in t[1]]; w=M.mesh('Degirmen_Duvar',VV[:8],FF_[:6],smooth=False,mat=ks); n=56
    for f in range(n):
        t=(f+1)/n; k=max(1,int(len(tas)*t**1.25)); bakis(*[ara(p,q,ez(t)*.55) for p,q in zip(b0,b1)]); degis(w,VV[:8*k],FF_[:6*k]); sec(w); S['x'],S['y']=ara((S['x'],S['y']),px(tas[k-1][0].mean(0)),.6); S['b']=f%2; (isaret('Shift D') if f%12==0 else None); yield
    S['b']=0; bm=[ara(p,q,.55) for p,q in zip(b0,b1)]
    a=M.mesh('Alinlik',*M.alinlik(),smooth=False,mat=ks); sec(a); yield from bekle(3)
    cp=[M.cati_parca(k) for k in range(16)]; ps=[]
    for k in range(8):
        for V,F in(cp[k],cp[k+8]):
            for i in range(0,len(V),8): ps.append((V[i:i+8],[tuple(v-i for v in f) for f in F[i//8*6:i//8*6+6]]))
    VV=np.concatenate([t[0] for t in ps]); FF_=[tuple(v+8*i for v in f) for i,t in enumerate(ps) for f in t[1]]; r=M.mesh('Cati',VV[:8],FF_[:6],smooth=False,mat=ah); n=30
    for f in range(n):
        t=(f+1)/n; k=max(1,int(len(ps)*t)); bakis(*[ara(p,q,ez(t)) for p,q in zip(bm,b1)]); degis(r,VV[:8*k],FF_[:6*k]); sec(r); S['x'],S['y']=ara((S['x'],S['y']),px(ps[k-1][0].mean(0)),.6); S['b']=f%2; yield
    S['b']=0; q=M.mesh('Pencere',*M.pencere(),smooth=False,mat=ah); sec(q); yield from mv(*px((M.MX-1,M.MY-1,.7)),4)
    # su çarkı: halka, kol, kanat
    C=M.carki_parcalari(); b2=((M.WX,M.WY,M.WZ),4.1,10,8); yield from gez(b1,b2,8); L=[]; o=None
    sira=C[:4]+[C[-1]]+C[4:-1]; n=62; j=0; ofs=np.array([M.WX,M.WY,M.WZ])
    for f in range(n):
        hd=len(sira)*((f+1)/n)
        while j<hd and j<len(sira): L.append(sira[j]); j+=1
        V,F=M.birlestir(L)
        if o: bpy.data.objects.remove(o)
        o=M.mesh('Su_Carki',V,F,smooth=False,mat=ah); o.location=ofs; sec(o); bakis(*[ara(p,q,ez((f+1)/n)) for p,q in zip(b2,((M.WX,M.WY,M.WZ),4.4,-28,14))]); S['x'],S['y']=ara((S['x'],S['y']),px(ofs+L[-1][1].mean(0)*1.0),.7); S['b']=f%2; (isaret('R Y 15') if f%10==8 else None); yield
    S['b']=0; yield from tus('R','R',n=1); yield from tus('Y','Y',n=1)
    cx,cy=px(ofs); 
    for k in range(12): a=k/12*2.2; S['x'],S['y']=cx+190*math.cos(a),cy+190*math.sin(a); yield
    yield from tik(); o.rotation_euler=(0,0,0)
    u=M.mesh('Oluk',*M.oluk(),smooth=False,mat=ah); sec(u); b3=((-.4,8.6,1.2),13.5,4,12); b4=((M.WX,M.WY,M.WZ),4.4,-28,14)
    def e(i,t):
        if i==5: sec(M.selale())
        if i==0: isaret('Extrude')
        S['x']+=6
    yield from gez(b4,b3,14,e)
    # fraktal ağaç
    D=M.agac_dallari(); T=M.mesh('Ceviz_Agaci',*M.agac_mesh(D[:1]),mat=ah); b5=((2.4,9,1.9),9.5,24,8); n=40
    for f in range(n):
        t=(f+1)/n; k=max(1,int(len(D)**t)); V,F=M.agac_mesh(D[:k]); degis(T,V,F,smooth=True); sec(T); bakis(*[ara(p,q,ez(t)) for p,q in zip(b3,b5)]); S['x'],S['y']=ara((S['x'],S['y']),px(D[k-1][2]),.6); S['b']=f%2; (isaret('E  R  S') if f%10==0 else None); yield
    S['b']=0; Y=None; v,ff,uv=M.yapraklar(D)
    for f in range(14):
        k=int(len(ff)*((f+1)/14)); 
        if Y: bpy.data.objects.remove(Y)
        Y=M.mesh('Yapraklar',v[:4*k],ff[:k],uv=uv[:4*k],mat=M.mat_yaprak()); sec(Y); S['x']+=rng.uniform(-40,40); S['y']+=rng.uniform(-30,30); S['b']=f%2; yield
    S['b']=0; yield from surukle('MIDDLEMOUSE',S['x']-120,S['y']+10,7)
basla(g)
