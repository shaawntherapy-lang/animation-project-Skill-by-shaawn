import sys,time; sys.path.insert(0,'/home/user/isblender'); import bpy,model as M
t=time.time(); M.hepsi(); M.render_ayar(spp=24,yuzde=50); bpy.context.scene.render.filepath='/home/user/isblender/log/s.png'; bpy.ops.wm.save_as_mainfile(filepath='/home/user/isblender/sahne.blend'); t1=time.time(); bpy.ops.render.render(write_still=True); print('SURE',t1-t,time.time()-t1)
