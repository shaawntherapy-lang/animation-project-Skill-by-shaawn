# blender -b sRES.blend -P ciz.py -- bas son adim W ornek cikti
import bpy,sys,math,os
a=sys.argv[sys.argv.index('--')+1:]; f0,f1,st,W,N=map(int,a[:5]); O=a[5]; s=bpy.context.scene
for o in bpy.data.objects: o.hide_render=o.name not in('alan','sise')
D=bpy.data.objects['alan']; B=bpy.data.objects['sise']
B.is_holdout=True
for q in ('camera','diffuse','glossy','transmission','shadow'): setattr(B,'visible_'+q,q=='camera')
B.display_type='SOLID'; B.scale=(.9,.9,1); B.modifiers.clear(); B.animation_data_clear(); B.location=(0,0,1.06); D.modifiers.clear(); D.location=(0,0,0)
import gzip,struct,numpy as np
K=a[6]
def oku(f):
    b=gzip.open(f'{K}/mesh/fluid_mesh_{f:04d}.bobj.gz').read(); n=struct.unpack('i',b[:4])[0]; v=np.frombuffer(b,np.float32,n*3,4).reshape(-1,3).copy(); o=4+n*12; m=struct.unpack('i',b[o:o+4])[0]; o+=4+m*12; t=struct.unpack('i',b[o:o+4])[0]; T=np.frombuffer(b,np.int32,t*3,o+4).reshape(-1,3)
    
    v*=6.0; v[:,2]+=1.15
    return v,T
def koy(f):
    v,T=oku(f); M=D.data; M.clear_geometry(); M.vertices.add(len(v)); M.vertices.foreach_set('co',v.ravel()); M.loops.add(T.size); M.loops.foreach_set('vertex_index',T.ravel().copy()); M.polygons.add(len(T)); M.polygons.foreach_set('loop_start',np.arange(0,T.size,3,dtype=np.int32)); M.polygons.foreach_set('use_smooth',np.ones(len(T),bool)); M.update(calc_edges=True)
    if f==f0: print('BB',v.min(0),v.max(0))
mm=D.modifiers.new('sm','SMOOTH'); mm.iterations=3; mm.factor=.5
m=bpy.data.materials.new('su'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear()
out=n.new('ShaderNodeOutputMaterial'); g=n.new('ShaderNodeBsdfGlass'); g.inputs['IOR'].default_value=1.33; g.inputs['Roughness'].default_value=.0; g.inputs['Color'].default_value=(1,.93,.945,1)
t=n.new('ShaderNodeBsdfTransparent'); mx=n.new('ShaderNodeMixShader'); geo=n.new('ShaderNodeNewGeometry'); sp=n.new('ShaderNodeSeparateXYZ'); r=n.new('ShaderNodeMapRange'); r.interpolation_type='SMOOTHSTEP'
r.inputs['From Min'].default_value=.045; r.inputs['From Max'].default_value=.16
l.new(geo.outputs['Position'],sp.inputs[0]); l.new(sp.outputs['Z'],r.inputs['Value']); l.new(r.outputs['Result'],mx.inputs['Fac']); l.new(t.outputs[0],mx.inputs[1]); l.new(g.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],out.inputs[0])
D.data.materials.clear(); D.data.materials.append(m)
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; n=w.node_tree.nodes; l=w.node_tree.links; bg=n['Background']; tc=n.new('ShaderNodeTexCoord'); sx=n.new('ShaderNodeSeparateXYZ'); cr=n.new('ShaderNodeValToRGB'); mr=n.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=-1
l.new(tc.outputs['Generated'],sx.inputs[0]); l.new(sx.outputs['Z'],mr.inputs['Value']); l.new(mr.outputs['Result'],cr.inputs[0]); l.new(cr.outputs[0],bg.inputs[0])
e=cr.color_ramp.elements; e[0].position=.0; e[0].color=(.30,.055,.10,1); e[1].position=1; e[1].color=(1,.9,.9,1)
for p,c in((.42,(.55,.13,.2,1)),(.56,(1,.62,.66,1)),(.72,(.95,.45,.52,1))): x=e.new(p); x.color=c
def alan(loc,sz,en,c=(1,1,1)):
    L=bpy.data.lights.new('a','AREA'); L.energy=en; L.size=sz[0]; L.shape='RECTANGLE'; L.size_y=sz[1]; L.color=c; o=bpy.data.objects.new('a',L); s.collection.objects.link(o); o.location=loc
    from mathutils import Vector
    o.rotation_euler=(Vector((0,0,.6))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
alan((-4.5,-2.5,4),(1.2,4),900); alan((4.8,-1,3),(.8,4),700,(1,.95,.9)); alan((0,5,3.5),(6,1.2),900)
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); s.collection.objects.link(co); s.camera=co; c.lens=85; c.sensor_width=36
p=math.radians(8); d=5.9*85/36; zc=1.28
co.location=(0,-d*math.cos(p),zc+d*math.sin(p)); co.rotation_euler=(math.pi/2-p,0,0)
s.render.engine='CYCLES'; s.cycles.samples=N; s.cycles.use_denoising=True; s.cycles.max_bounces=12; s.cycles.transparent_max_bounces=24; s.cycles.transmission_bounces=10; s.cycles.caustics_refractive=False; s.cycles.caustics_reflective=False
s.render.film_transparent=True; s.cycles.film_transparent_glass=True; s.cycles.film_transparent_roughness=.15
s.view_settings.view_transform='Standard'; s.render.resolution_x=W; s.render.resolution_y=int(W*.62); s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; s.render.use_persistent_data=True
for f in range(f0,f1+1,st):
    y=f'{O}/s{f:03d}.png'
    if os.path.exists(y): continue
    koy(f); s.render.filepath=y; bpy.ops.render.render(write_still=True)
