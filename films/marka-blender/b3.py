import sys; sys.path.insert(0,'/home/user/marka3d'); from motor import *; import sahne2 as N
def g():   # dağ, tepe, çay ve gül sıraları
    sil(); golge(); M.dag(); o=N.arazi(1.); sec(o); b0=((0,12,0),40,-26,30); b1=((0,13,1),36,8,20); bakis(*b0); S['x'],S['y']=420,760; yield
    V1=np.array([v.co[:] for v in o.data.vertices]); G=np.array([[x,y,N.arazi_z(x,y)] for x,y,_ in V1],np.float32); golge(tel=True); isaret('O  Proportional')
    with ctx(): bpy.ops.object.mode_set(mode='SCULPT')
    m=np.zeros(len(G)); T=54; S['tus']='Grid'; S['bas']=S['n']
    for f in range(T):
        t=(f+1)/T
        for k in range(5): a=(f*5+k)*.21; cx,cy=20*math.sin(a),6+25*t; m=np.clip(m+.55*np.exp(-((G[:,0]-cx)**2+(G[:,1]-cy)**2)/40),0,1)
        if t>.75: m=1-(1-m)*(1-(t-.75)*2)
        V=G.copy(); V[:,2]=G[:,2]*m*(1 if f<T-1 else 1); V=G if f==T-1 else V
        with ctx(): bpy.ops.object.mode_set(mode='OBJECT'); o.data.vertices.foreach_set('co',np.asarray(V,np.float32).ravel()); o.data.update(); bpy.ops.object.mode_set(mode='SCULPT')
        bakis(*[ara(p,q,ez(t)) for p,q in zip(b0,b1)]); S['x'],S['y']=ara((S['x'],S['y']),px((cx,cy,1)),.7); S['b']=f%6<5; (isaret('Clay Strips') if f%20==6 else None); yield
    S['b']=0
    with ctx(): bpy.ops.object.mode_set(mode='OBJECT')
    golge(tel=False); mt=N.mat_yesil(); T=88; k=0; tum=[(k,y) for k in range(N.NS) for y in(1,-1)]; b2=((0,11,1),23,24,17); O=[]
    for f in range(T):
        t=(f+1)/T
        while k<len(tum) and k<len(tum)*t: V,F=N.sira(*tum[k]); q=M.mesh('Cay_Sirasi' if tum[k][1]>0 else 'Gul_Sirasi',V,F,mat=mt); O.append(V); sec(q); k+=1; isaret('Shift D' if k%2 else 'Alt S')
        bakis(*[ara(p,q,ez(t)) for p,q in zip(b1,b2)]); V=O[-1]; S['x'],S['y']=ara((S['x'],S['y']),px(V[int((f*61)%len(V))]),.7); S['b']=f%3<2; yield
    S['b']=0; isaret('Ctrl J'); kay=N.gul('Gul_Kaynak2',12,1.,False,4,3); r=random.Random(5); Q=[N.sira(k,-1)[0] for k in range(12)]; C=M.koleksiyon('Gul_Tarlasi'); N.cay_yapraklari(9000); T=54; b3=((-2,9,.8),15,-14,14)
    for f in range(T):
        for i in range(11): q=Q[int(12*r.random()**1.35)]; p=q[r.randrange(len(q)//9)*9+r.randrange(1,7)]; u=bpy.data.objects.new('Tarla_Gulu',kay.data); s=r.uniform(.09,.16); u.location=p; u.scale=(s,s,s); u.rotation_euler=(r.uniform(.2,1.3),r.uniform(-.5,.5),r.uniform(-.8,.8)); C.objects.link(u)
        sec(u); t=(f+1)/T; bakis(*[ara(p,q,ez(t)) for p,q in zip(b2,b3)]); S['x'],S['y']=ara((S['x'],S['y']),px(u.location),.75); S['b']=f%2; (isaret('Shift D') if f%9==0 else None); yield
    S['b']=0; yield from bekle(3)
basla(g)
