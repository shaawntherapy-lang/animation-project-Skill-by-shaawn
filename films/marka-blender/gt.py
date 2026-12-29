import sys,math; sys.path.insert(0,'/home/user/marka3d'); import bpy,model as M,sahne2 as N
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
N.gul(); N.gok(); N.isik().rotation_euler=(.7,0,-.6); c=M.kamera(); c.data.dof.use_dof=False; c.location=(1.2,-2.4,1.9); from mathutils import Vector; c.rotation_euler=(Vector((0,0,.25))-c.location).to_track_quat('-Z','Y').to_euler(); M.render_ayar(600,600,10,100); bpy.context.scene.render.filepath='/home/user/marka3d/log/g.png'; bpy.ops.render.render(write_still=True)
