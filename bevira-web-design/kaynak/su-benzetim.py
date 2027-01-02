import bpy,sys,math,os,random
res=int(sys.argv[-1]); O=os.path.dirname(os.path.abspath(__file__)); bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
E1=int(os.environ.get("E1","84")); s.render.fps=60; s.frame_start=1; s.frame_end=E1
def kutu(n,l,d): bpy.ops.mesh.primitive_cube_add(size=1,location=l); o=bpy.context.object; o.name=n; o.scale=d; bpy.ops.object.transform_apply(scale=True); return o
D=kutu('alan',(0,0,1.15),(6.0,6.0,2.9)); m=D.modifiers.new('f','FLUID'); m.fluid_type='DOMAIN'; f=m.domain_settings
f.domain_type='LIQUID'; f.resolution_max=res; f.use_mesh=True; f.mesh_scale=2; f.mesh_particle_radius=1.5; f.cache_directory=O+f'/k{res}'; f.cache_type='ALL'; f.cache_frame_end=E1; f.timesteps_max=5; f.cfl_condition=3.5; f.time_scale=.8; f.flip_ratio=.97
f.particle_randomness=.1; f.use_spray_particles=False
for a in ('front','back','left','right','top','bottom'): setattr(f,'use_collision_border_'+a,a=='bottom')
S=kutu('su',(0,0,-.16),(6,6,.26)); m=S.modifiers.new('f','FLUID'); m.fluid_type='FLOW'; m.flow_settings.flow_type='LIQUID'; m.flow_settings.flow_behavior='GEOMETRY'
bpy.ops.mesh.primitive_cylinder_add(radius=.48,depth=2.6,vertices=64,location=(0,0,1.06)); B=bpy.context.object; B.name='sise'; B.scale=(1,.72,1); bpy.ops.object.transform_apply(scale=True)
m=B.modifiers.new('f','FLUID'); m.fluid_type='EFFECTOR'
random.seed(4); N=52; ph=[random.uniform(0,6.28) for _ in range(6)]
for i in range(N):
    a=2*math.pi*i/N; k=.5+.5*math.sin(11*a+ph[0])*.55+.5*.45*math.sin(5*a+ph[1]); k=max(0,min(1,k+random.uniform(-.18,.18)))
    o=kutu(f'i{i}',(0,0,0),(.1,2*math.pi*.62/N*1.3,.14)); o.location=(.62*math.cos(a),.47*math.sin(a),.02); o.rotation_euler=(0,0,a)
    m=o.modifiers.new('f','FLUID'); m.fluid_type='FLOW'; q=m.flow_settings; q.flow_type='LIQUID'; q.flow_behavior='INFLOW'; q.use_initial_velocity=True; q.subframes=1
    r=2.3+1.5*k; z=5.6+6.2*k; q.velocity_coord=(r*math.cos(a),r*math.sin(a),z)
    for fr,v in((1,False),(7,False),(8,True),(12,True),(13,False)): q.use_inflow=v; q.keyframe_insert('use_inflow',frame=fr)
bpy.context.view_layer.objects.active=D; D.select_set(True); bpy.ops.wm.save_as_mainfile(filepath=O+f'/k{res}.blend')
with bpy.context.temp_override(scene=s,object=D,active_object=D): print(bpy.ops.fluid.bake_all())
