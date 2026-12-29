import sys; sys.path.insert(0,'/home/user/marka3d'); from motor import *; import sahne2 as N
def g():   # gül: yaprak yaprak
    sil(); golge(); m=N.mat_gul(); mt=N.mat_yesil(); bakis((0,0,.3),3.2,20,24); S['x'],S['y']=420,640; yield
    yield from ekle('grid','grid'); o=bpy.context.object; yield from tus('S','S',n=1); yield from yaz('.3'); yield from tus('RET','Enter',n=1); yield from tus('TAB','Tab',n=2); yield from mv(S['x']+80,S['y']+50,3); yield from tus('O','O  Proportional',n=2); yield from surukle('MIDDLEMOUSE',S['x']-70,S['y']+20,5); yield from tus('TAB','Tab',n=1); bpy.data.objects.remove(o)
    # tek yaprağın bükülmesi
    V1,F=N.petal(20); V0=V1.copy(); c=V1.mean(0); V0=np.stack([(V1[:,1]-c[1])*1.2,np.zeros(len(V1)),(V1[:,2]-c[2])*1.3],1)+c; V0[:,1]=c[1]; o=M.mesh('Yaprak',V0,F,mat=m); sec(o); b0=(tuple(c),1.9,24,16); b1=((0,0,.25),2.3,70,34)
    golge(tel=True); isaret('G  Z')
    for f in range(20):
        t=ez((f+1)/20); degis(o,V0+(V1-V0)*t,F,smooth=True); bakis(*b0); S['x'],S['y']=ara((S['x'],S['y']),px(V1[(f*13)%len(V1)]*t+V0[(f*13)%len(V1)]*(1-t)),.8); S['b']=f%4<2; yield
    golge(tel=False); bpy.data.objects.remove(o); n=34; L=[]; T=104; i=0; sira=list(range(n-1,-1,-1)); sira=[20]+[k for k in range(n) if k!=20]
    for f in range(T):
        t=(f+1)/T; bakis(*[ara(p,q,ez(t)) for p,q in zip(b0,((0,0,.22),2.55,300,40))])
        while i<n and i<=n*t**1.1: V,F=N.petal(sira[i]); q=M.mesh('Yaprak',V,F,mat=m); L.append(q); sec(q); i+=1; isaret('Shift D' if i%2 else 'R Z 137.5')
        S['x'],S['y']=ara((S['x'],S['y']),px(L[-1].data.vertices[75].co),.6); S['b']=f%3==0; yield
    S['b']=0; isaret('Ctrl J'); [bpy.data.objects.remove(q) for q in L]; r=N.gul(); sec(r); C=N.canak()
    b2=((0,0,.22),2.55,300,40); b3=((0,0,-.25),3.6,372,14)
    def e(i,t):
        if i%3==0 and i//3<len(C): _,V,F=C[i//3]; q=M.mesh('Canak',V,F,mat=mt); sec(q); S['b']=1
        else: S['b']=0
        S['x']+=rng.uniform(-14,14); S['y']-=4
    yield from gez(b2,b3,24,e); yield from surukle('MIDDLEMOUSE',S['x']-120,S['y']+30,8)
basla(g)
