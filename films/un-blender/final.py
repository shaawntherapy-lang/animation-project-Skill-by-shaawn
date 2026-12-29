import sys,math; sys.path.insert(0,'/home/user/isblender'); import bpy,model as M
a,b=map(int,sys.argv[sys.argv.index('--')+1:][:2]); M.hepsi(); M.render_ayar(spp=16,yuzde=67); s=bpy.context.scene; s.render.resolution_percentage=67; s.render.resolution_x=1080; s.render.resolution_y=1920; s.render.threads_mode='FIXED'; s.render.threads=int(sys.argv[-1])
c=bpy.data.objects['Kamera']; d=c.data; N=135
P0=((0,-9.3,2.75),(87.6,0,0),8.75); P1=((.62,-7.35,2.12),(89.2,0,4.6),6.85)
import os
S=[f for f in list(range(0,N,2))+list(range(1,N,2)) if not os.path.exists(f"/home/user/isblender/r/{f:03d}.png")][a::2]
for f in S:
    t=f/(N-1); k=t*t*(3-2*t)*.55+.45*t*t if t<1 else 1; s.frame_set(1+f); c.location=[p+(q-p)*k for p,q in zip(P0[0],P1[0])]; c.rotation_euler=[math.radians(p+(q-p)*k) for p,q in zip(P0[1],P1[1])]; d.dof.focus_distance=P0[2]+(P1[2]-P0[2])*k
    s.render.filepath=f'/home/user/isblender/r/{f:03d}.png'; bpy.ops.render.render(write_still=True)
print('OK')
