# ürün bölgesi tam çözünürlükte (etiketler okunsun): kenarlı render -> r2/
import sys,os; sys.path.insert(0,'/home/user/marka3d'); import bpy,model as M,sahne2 as N
from mathutils import Vector
a=sys.argv[sys.argv.index('--')+1:]; L=[int(x) for x in a[1].split(',')]; th=int(a[0]); NK=31
N.hepsi(); M.render_ayar(spp=20,yuzde=100); s=bpy.context.scene; r=s.render; r.threads_mode='FIXED'; r.threads=th; c=s.camera; os.makedirs('r2',exist_ok=True); print('COZ',r.resolution_x,r.resolution_y,r.resolution_percentage)
r.use_border=True; r.use_crop_to_border=False; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=.02,.98,.22,.56
# gün batımı ışığı paketi turuncuya çekiyor: gerçek fotoğraf rengine dengele
for m in bpy.data.materials:
    if m.name.startswith('Paket') and m.use_nodes:
        b=m.node_tree.nodes.get('Principled BSDF'); k=b.inputs['Base Color'].links
        if k:
            o=k[0].from_socket; g=m.node_tree.nodes.new('ShaderNodeMix'); g.data_type='RGBA'; g.blend_type='MULTIPLY'; g.clamp_result=False; g.inputs[0].default_value=1; g.inputs[7].default_value=(.97,1.10,1.38,1); m.node_tree.links.new(o,g.inputs[6]); m.node_tree.links.new(g.outputs[2],b.inputs['Base Color'])
A=Vector((0,-14.6,3.05)); B=Vector((.55,-12.3,2.62))
for i in L:
    f=f'r2/{i:03d}.png'
    if os.path.exists(f): continue
    t=i/(NK-1); t=t*t*(3-2*t)*.6+t*.4; s.frame_set(75+i//1); c.location=A.lerp(B,t); c.data.dof.focus_distance=-c.location.y-.4; r.filepath=os.path.abspath(f)
    N.tel(N.yol('halka',420,i*.10)); bpy.ops.render.render(write_still=True); print('KARE',i,flush=True)
