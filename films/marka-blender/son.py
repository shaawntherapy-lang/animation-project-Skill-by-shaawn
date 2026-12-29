# son render: yavaş kamera; ana kareler -> minterpolate
import sys,os,math; sys.path.insert(0,'/home/user/marka3d'); import bpy,model as M,sahne2 as N
from mathutils import Vector
a=sys.argv[sys.argv.index('--')+1:]; i0,ad,th=map(int,a[:3]); NK=31
N.hepsi(); M.render_ayar(spp=20,yuzde=60); s=bpy.context.scene; s.render.threads_mode='FIXED'; s.render.threads=th; c=s.camera; os.makedirs('r1',exist_ok=True)
A=Vector((0,-14.6,3.05)); B=Vector((.55,-12.3,2.62))
for i in range(i0,NK,ad):
    f=f'r1/{i:03d}.png'
    if os.path.exists(f): continue
    t=i/(NK-1); t=t*t*(3-2*t)*.6+t*.4; s.frame_set(75+i//1); c.location=A.lerp(B,t); c.data.dof.focus_distance=-c.location.y-.4; s.render.filepath=os.path.abspath(f)
    N.tel(N.yol('halka',420,i*.10)); bpy.ops.render.render(write_still=True); print('KARE',i,flush=True)
