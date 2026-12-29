import sys,time,os; sys.path.insert(0,'/home/user/krem'); import bpy,sahne as S,json
from bpy_extras.object_utils import world_to_camera_view as W; from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:]; j,m,th=int(A[0]),int(A[1]),int(A[2]); G=S.kur(); S.ayar(540,960,12,th)
P=[(p,k,a+k/f) for p,a,b,f in (('A',0,6.0,8),('B',4.5,10.1,8),('C',8.7,16.3,10),('D',14.9,22.6,8),('E',20.9,27.4,3)) for k in range(int((b-a)*f)+2)]
if j==0:
    d={}
    for p,k,t in P:
        if p=='E': S.an(G,t,p); bpy.context.view_layer.update(); c=G['cam']; s=bpy.context.scene; q=Vector((.30,-3.,-.012)); r=(c.matrix_world.to_3x3()@Vector((1,0,0)))*.25; d[k]=[list(W(s,c,q))[:2],(W(s,c,q+r)-W(s,c,q-r)).x,list(W(s,c,q+Vector((0,0,.29))))[:2]]
    json.dump(d,open('/home/user/krem/kap.json','w'))
P=sorted(P,key=lambda x:(x[1]%4!=0,x[1]%2!=0))  # önce kaba, sonra ara kareler
for p,k,t in P[j::m]:
    f=f'/home/user/krem/r/{p}{k:03d}.png'
    if os.path.exists(f): continue
    t0=time.time(); open(f,'w').close(); S.an(G,t,p); bpy.context.view_layer.update(); bpy.context.scene.render.filepath=f[:-4]+'_y.png'; bpy.ops.render.render(write_still=True); os.replace(f[:-4]+'_y.png',f); print('KARE',p,k,round(time.time()-t0,1),flush=True)
print('BITTI',len(P))
