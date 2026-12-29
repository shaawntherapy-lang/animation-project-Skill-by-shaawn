import sys; sys.path.insert(0,'/home/user/marka3d'); from motor import *; import sahne2 as N
def g():   # altın tel: düğüm -> düz -> ağaç
    sil(); golge(cavity=False); N.mat_tel(); n=220; b0=((0,0,1.6),6.2,8,8); bakis(*b0); S['x'],S['y']=400,700; yield
    yield from ekle('bez','bez'); bpy.data.objects.remove(bpy.context.object); P=N.yol('dugum',n); isaret('E'); T=62
    for f in range(T):   # eğri çizilerek uzar
        k=max(4,int(n*((f+1)/T))); q=np.concatenate([P[:k],np.repeat(P[k-1:k],n-k,0)]); o=N.tel(q); sec(o); bakis((0,0,1.6),6.2-.6*ez(f/T),8+22*ez(f/T),8+6*ez(f/T)); S['x'],S['y']=px(P[k-1]); S['b']=f%4<3; (isaret('E' if f%16 else 'Shift D') if f%8==0 else None); yield
    S['b']=0; yield from tus('TAB','Tab',n=3); yield from tus('TAB','Tab',n=1); D=N.yol('duz',n)
    isaret('S Z')
    for f in range(44):
        t=ez((f+1)/44); Q=P*(1-t)+N.yol('duz',n,f*.07)*t; N.tel(Q); bakis((0,0,1.6),5.6+1.4*t,30-30*t,14-8*t); S['x'],S['y']=ara((S['x'],S['y']),px(Q[int((f*37)%n)]),.5); S['b']=f%5<3; (isaret('G' if f%22 else 'S') if f%11==0 else None); yield
    for f in range(26): N.tel(N.yol('duz',n,3.1+f*.07)); S['x']+=rng.uniform(-12,12); S['y']+=rng.uniform(-9,9); S['b']=f%4==0; bakis((0,0,1.6),7,-.2*f,6); yield
    S['b']=0
    # fraktal ağaç
    L=N.agac_L(); L=[(k,p-Vector((N.AX,N.AY,0)),q-Vector((N.AX,N.AY,0)),a,b) for k,p,q,a,b in L]; V,F=M.agac_mesh(L[:1]); A=M.mesh('Gul_Agaci',V,F,mat=N.mat_tel(1.6,'Altin_Dal')); R=N.yol('duz',n,4.9); b1=((0,0,1.6),7,-5,6); b2=((0,0,2.1),10.2,34,10); T=62
    for f in range(T):
        t=(f+1)/T; k=max(1,int(len(L)**t)); V,F=M.agac_mesh(L[:k]); degis(A,V,F,smooth=True); sec(A); bakis(*[ara(p,q,ez(t)) for p,q in zip(b1,b2)]); Q=R.copy(); Q[:,2]=R[:,2]*(1-ez(min(1,t*1.6)))+.05; N.tel(Q); S['x'],S['y']=ara((S['x'],S['y']),px(L[k-1][2]),.7); S['b']=f%3<2; (isaret('E  R  S') if f%9==0 else None); yield
    # çiçekler
    kay=N.gul('Gul_Kaynak',14,1.,False,5,4); O=N.agac_guller(L,1.,3,kay); [bpy.context.scene.collection.objects.unlink(o) for o in O]; T=50; j=0; b3=((0,0,2.3),8.6,86,8)
    for f in range(T):
        t=(f+1)/T; bakis(*[ara(p,q,ez(t)) for p,q in zip(b2,b3)])
        while j<len(O)*t: bpy.context.scene.collection.objects.link(O[j]); j+=1
        sec(O[j-1]); S['x'],S['y']=ara((S['x'],S['y']),px(O[j-1].location),.8); S['b']=f%3<2; (isaret('Shift D') if f%10==0 else None); yield
    S['b']=0; yield from bekle(4)
basla(g)
