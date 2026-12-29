import sys,time; sys.path.insert(0,'/home/user/krem'); import bpy,sahne as S
A=sys.argv[sys.argv.index('--')+1:]; w=int(A[0]); th=int(A[1]); t0=time.time(); G=S.kur(); S.ayar(w,w*16//9,int(A[2]),th); print('KUR',round(time.time()-t0,1))
for t in map(float,A[3:]): t0=time.time(); S.an(G,t); bpy.context.view_layer.update(); bpy.context.scene.render.filepath=f'/home/user/krem/log/s_{t:05.2f}.png'; bpy.ops.render.render(write_still=True); print('KARE',t,round(time.time()-t0,1),flush=True)
