import sys; sys.path.insert(0,'/home/user/marka3d'); from motor import *; import sahne2 as N
def g():   # taş döşeme + dokuz ürün + halka
    sil(); golge('SOLID','TEXTURE'); mt=N.mat_tas(); P=N.doseme(); P.sort(key=lambda p:abs(p[1][:,1].mean()+1)); b0=((0,-1.5,0),15,-30,42); b1=((0,0,.6),11,-14,20); bakis(*b0); S['x'],S['y']=520,640; yield
    V,F=M.birlestir(P); o=M.mesh('Tas_Doseme',V[:8],F[:6],smooth=False,mat=mt); T=44
    for f in range(T):
        t=(f+1)/T; k=max(1,int(len(P)*t)); degis(o,V[:8*k],F[:6*k]); sec(o); bakis(*[ara(p,q,ez(t)) for p,q in zip(b0,b1)]); S['x'],S['y']=ara((S['x'],S['y']),px(P[k-1][1].mean(0)),.8); S['b']=f%3<2; (isaret('Shift D') if f%8==0 else None); yield
    S['b']=0; bpy.data.objects.remove(o); o=N.dose(P); sira=['un','gulsuyu','kopuk','toner','serum','krem','gulyagi','goz','ampul']; b2=((0,-.1,.95),5.7,12,9)
    for i,n in enumerate(sira):
        u=N.un() if n=='un' else N.urun(n); sec(u); h=u.location.copy(); s=h+Vector((rng.choice((-1,1))*.9,-.5,.9)); isaret('G')
        for f in range(12):
            t=ez((f+1)/12); u.location=s.lerp(h,t); u.rotation_euler=(0,0,.7*(1-t)*(1 if i%2 else -1)); gt=(i*12+f)/(len(sira)*12); bakis(*[ara(p,q,ez(gt)) for p,q in zip(b1,b2)]); S['x'],S['y']=ara((S['x'],S['y']),px(u.location+Vector((0,-.2,.6))),.8); S['b']=f<9; (isaret('R Z') if f==7 else None); yield
        S['b']=0; yield
    Q=N.yol('halka',300); T=44; b3=((0,0,.75),7.4,-6,16); isaret('E')
    for f in range(T):
        t=(f+1)/T; k=max(3,int(300*t)); N.tel(np.concatenate([Q[:k],np.repeat(Q[k-1:k],300-k,0)])); bakis(*[ara(p,q,ez(t)) for p,q in zip(b2,b3)]); S['x'],S['y']=px(Q[k-1]); S['b']=f%4<3; (isaret('E') if f%12==0 else None); yield
    S['b']=0; yield from bekle(4)
basla(g)
