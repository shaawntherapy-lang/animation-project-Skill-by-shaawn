"""Kamera arkası: gerçek Blender penceresini sürer, ekran görüntüsü alır.
1) blender -b -P bts_ui.py -- kaydet <dosya.blend> [D|B]      2) xvfb-run blender <dosya.blend> -P bts_ui.py -- cek <klasör> <kare,kare|baş-son>"""
import bpy, sys, os, subprocess, pathlib, math
from mathutils import Vector, Quaternion
A = sys.argv[sys.argv.index("--")+1:]; HERE = pathlib.Path(__file__).resolve().parent
if A[0] == "kaydet":
    src = (HERE/"scene.py").read_text().split("if SEL and \"-\" not in SEL:")[0]; blend = str(pathlib.Path(A[1]).resolve())
    sys.argv = sys.argv[:sys.argv.index("--")+1]+[A[2] if len(A) > 2 else "D", "/tmp/bts", "100", "32"]; exec(compile(src, str(HERE/"scene.py"), "exec"), {"__file__": str(HERE/"scene.py"), "__name__": "__main__"})
    bpy.context.scene.frame_set(40 if A[2:] == ["B"] else 122); names = {"bottle": "Bottle_Glass", "label": "Bottle_Label", "cap": "Gold_Cap", "straw": "Straw", "tube": "JejuTube", "pool": "Water", "nz": "Nozzle", "r": "Rose", "rl": "Rose_Leaf", "tl": "Tea_Leaf", "p": "Petal"}
    for o in bpy.data.objects:
        if o.type == "MESH":
            k = o.data.name.split(".")[0]; o.name = names.get(k, {"Cylinder": "Stone_Base", "Icosphere": "Pebble", "Plane": "Backdrop", "Sphere": "Drop"}.get(k, k))
    bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=blend); print("OBJ", len(bpy.data.objects)); sys.exit()
OUT = A[1]; pathlib.Path(OUT).mkdir(parents=True, exist_ok=True); FR = list(range(int(A[2].split("-")[0]), int(A[2].split("-")[1])+1)) if "-" in A[2] else [int(x) for x in A[2].split(",")]
FR = [n for n in FR if not os.path.exists(f"{OUT}/u_{n:04d}.png")]          # kaldığı yerden sürer
P = bpy.context.preferences; P.view.ui_scale = 1.35; P.view.show_splash = False; P.view.smooth_view = 0; P.view.show_statusbar_stats = True
def ez(a, b, x): t = min(1, max(0, (x-a)/(b-a))); return t*t*(3-2*t)
def setup():
    w = bpy.context.window_manager.windows[0]; s = w.screen; v = max((a for a in s.areas if a.type == "VIEW_3D"), key=lambda a: a.width*a.height); return w, s, v
COL = {"Bottle": (.95, .93, .95), "Gold": (1, .70, .25), "Nozzle": (1, .8, .4), "Straw": (.8, .8, .8), "Jeju": (.62, .92, .50), "Rose_L": (.30, .75, .35), "Tea": (.35, .85, .35), "Rose": (1, .38, .52), "Petal": (1, .45, .58), "Stone": (.85, .80, .72), "Pebble": (.70, .66, .60)}
ORDER = [("Stone",), ("Bottle", "Straw"), ("Gold", "Nozzle"), ("Jeju",), ("Pebble",), ("Rose",), ("Tea",), ("Petal",)]
T1, T2, END = 80, 145, 225
def prepare(k):
    w = bpy.context.window_manager.windows[0]
    bpy.context.scene.eevee.taa_samples = 4
    if k < 2:
        a = next(a for a in w.screen.areas if a.type == ("PROPERTIES", "OUTLINER")[k])
        with bpy.context.temp_override(window=w, screen=w.screen, area=a, region=a.regions[-1]): bpy.ops.screen.area_close()
        return
    for o in bpy.data.objects:
        o.color = (*next((c for k, c in COL.items() if o.name.startswith(k)), (.5, .5, .5)), 1)
    vl = w.view_layer; vl.objects.active = bpy.data.objects["Bottle_Glass"]
def pose(n):
    """30 fps kare: 0-T1 tel kafes (nesneler sırayla gelir), T1-T2 kil, T2-END malzeme."""
    w, s, v = setup(); sp = v.spaces.active; r = sp.region_3d; sh = sp.shading; ov = sp.overlay; wire, mat = n < T1, n >= T2; sh.type = "WIREFRAME" if wire else "MATERIAL" if mat else "SOLID"
    ov.show_stats = True; ov.show_extras = False; ov.show_relationship_lines = False; ov.show_floor = not mat; ov.show_axis_x = ov.show_axis_y = not mat; ov.show_cursor = False; ov.show_object_origins = False; sp.show_region_ui = False; sp.lens = 75
    if wire: sh.wireframe_color_type = "OBJECT"; sh.show_xray_wireframe = True; sh.xray_alpha_wireframe = .25
    elif not mat: sh.light = "MATCAP"; sh.color_type = "SINGLE"; sh.single_color = (.78, .75, .73); sh.show_cavity = True; sh.cavity_type = "BOTH"
    else: sh.use_scene_lights = True; sh.use_scene_world = True
    for o in bpy.data.objects:
        if o.type != "MESH": continue
        i = next((i for i, g in enumerate(ORDER) if o.name.startswith(g)), None); o.hide_set(not mat if i is None and not o.name.startswith("Backdrop.") else o.name.startswith("Backdrop.") if i is None else n < 4+i*7)
    k = n/END; az = math.radians(-48+66*ez(0, .78, k)*1.0-15*ez(.70, 1, k)); el = math.radians(26-19*ez(.05, .9, k)); r.view_perspective = "PERSP"
    di = Vector((math.sin(az)*math.cos(el), -math.cos(az)*math.cos(el), math.sin(el))); r.view_location = (.02, 0, .74); r.view_rotation = di.to_track_quat("Z", "Y"); r.view_distance = 4.5-.75*ez(0, 1, k); v.tag_redraw()
st = {"i": 0, "p": 0, "r": 0}
def tick():
    try: return step()
    except Exception: import traceback; traceback.print_exc(); sys.stderr.flush(); os._exit(1)
def step():
    if st["r"] < 3: prepare(st["r"]); st["r"] += 1; return .4          # her alan kapanışından sonra pencere kendini yenilesin
    if st["i"] >= len(FR): bpy.ops.wm.quit_blender(); return None
    n = FR[st["i"]]; w, s, v = setup()
    if st["p"] == 0:
        for o in w.view_layer.objects: o.select_set(False)
        pose(n); st["p"] = 1; return .02
    bpy.ops.wm.redraw_timer(type="DRAW_WIN_SWAP", iterations=(4 if n >= T2 else 2)+(12 if st["i"] == 0 else 0))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "x11grab", "-draw_mouse", "0", "-video_size", f"{w.width}x{w.height}", "-i", os.environ["DISPLAY"], "-frames:v", "1", f"{OUT}/u_{n:04d}.png"])
    print("SHOT", n, flush=True); st["i"] += 1; st["p"] = 0; return .01
bpy.app.timers.register(tick, first_interval=2.5)
