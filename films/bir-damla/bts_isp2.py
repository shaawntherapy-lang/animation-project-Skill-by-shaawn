"""v2 Isparta sahnesi (v2_sahne.py) için gerçek Blender penceresi: fareyle çevirme, nesne seçip taşıma. İmleç konumu imlec_*.json'a yazılır.
xvfb-run blender isp2.blend -P bts_isp2.py -- <klasör> <kare,kare|baş-son>"""
import bpy, sys, os, json, math, subprocess, pathlib, time
from mathutils import Vector
from bpy_extras.view3d_utils import location_3d_to_region_2d as proj
A = sys.argv[sys.argv.index("--")+1:]; OUT = A[0]; pathlib.Path(OUT).mkdir(parents=True, exist_ok=True)
FR = list(range(int(A[1].split("-")[0]), int(A[1].split("-")[1])+1)) if "-" in A[1] else [int(x) for x in A[1].split(",")]
FR = [n for n in FR if not os.path.exists(f"{OUT}/u_{n:04d}.png")]
T1, T2, T3, END = 34, 72, 238, 262; st = {"i": 0, "p": 0, "r": 0}; X = {}
P = bpy.context.preferences; P.view.ui_scale = 1.35; P.view.show_splash = False; P.view.smooth_view = 0; P.view.show_statusbar_stats = True
def ez(a, b, x): t = min(1, max(0, (x-a)/(b-a))); return t*t*(3-2*t)
def lerp(a, b, t): return a+(b-a)*t
def W():
    w = bpy.context.window_manager.windows[0]; v = max((a for a in w.screen.areas if a.type == "VIEW_3D"), key=lambda a: a.width*a.height); return w, w.screen, v
def prepare(k):
    w = bpy.context.window_manager.windows[0]
    if k < 2:
        a = next(a for a in w.screen.areas if a.type == ("PROPERTIES", "OUTLINER")[k])
        with bpy.context.temp_override(window=w, screen=w.screen, area=a, region=a.regions[-1]): bpy.ops.screen.area_close()
        return
    bpy.context.scene.eevee.taa_samples = 2; g = lambda *p: [(o, o.location.copy()) for o in bpy.data.objects if o.name.startswith(p)]
    bpy.data.objects["Isparta_Field"].color = (.95, .55, .62, 1)
    X.update(kids=g("Child"), gul=g("Rose_Bush_R"), kus=g("Bird"), kart=[o for o in bpy.data.objects if o.name.startswith(("Child", "Rose", "Bird", "Petal"))], act=None)
def key(n, pts):
    for (a, x), (b, y) in zip(pts, pts[1:]):
        if n <= b: return lerp(x, y, ez(a, b, n))
    return pts[-1][1]
MV = {"kids": (112, 152, [(116, -1.25), (132, .42), (144, 0)], 0), "gul": (156, 194, [(160, 1.05), (176, -.42), (188, 0)], 0), "kus": (198, 232, [(202, -2.6), (216, 1.1), (227, 0)], 0)}   # sağa sola sürükleme (x)
def cam(n):
    az = key(n, [(4, -26), (32, 20), (38, 20), (68, -14), (76, -14), (106, 12), (T3, 12)]); el = key(n, [(4, 34), (32, 24), (38, 24), (68, 17), (76, 17), (106, 21), (T3, 21)]); d = key(n, [(0, 7.4), (76, 5.6), (106, 4.7), (T3, 4.4)])
    return math.radians(az), math.radians(el), d, Vector((.12+.22*ez(76, 106, n), 3.1, .62+.28*ez(76, 106, n)))
def pose(n):
    w, s, v = W(); sp = v.spaces.active; r = sp.region_3d; sh = sp.shading; ov = sp.overlay; wire, mat = n < T1, n >= T2; sh.type = "WIREFRAME" if wire else "MATERIAL" if mat else "SOLID"
    ov.show_stats = True; ov.show_relationship_lines = ov.show_cursor = ov.show_object_origins = False; ov.show_extras = n >= T2; sp.show_region_ui = False; sp.lens = 50; sp.clip_end = 300
    if wire: sh.wireframe_color_type = "OBJECT"; sh.show_xray_wireframe = True; sh.xray_alpha_wireframe = .15
    elif not mat: sh.light = "MATCAP"; sh.color_type = "SINGLE"; sh.single_color = (.78, .75, .73); sh.show_cavity = True; sh.cavity_type = "WORLD"
    else: sh.use_scene_lights = sh.use_scene_world = True
    for o in X["kart"]: o.hide_set(n < 108)
    bpy.data.objects["Sky_Mountains"].hide_set(n < T2)
    if n >= T3: r.view_perspective = "CAMERA"; r.view_camera_zoom = 22; r.view_camera_offset = (0, 0)
    else:
        az, el, d, piv = cam(n); di = Vector((math.sin(az)*math.cos(el), -math.cos(az)*math.cos(el), math.sin(el))); r.view_perspective = "PERSP"; r.view_location = piv; r.view_rotation = di.to_track_quat("Z", "Y"); r.view_distance = d
    act = next((k for k, m in MV.items() if m[0] <= n < m[1]), None); vl = w.view_layer
    for k, (a, b, pts, _) in MV.items():
        for o, l in X[k]:
            o.location = l+Vector((key(n, pts), 0, 0))
            if n >= 108 and o.select_get() != (act == k): o.select_set(act == k)
    vl.objects.active = X[act][min(1, len(X[act])-1)][0] if act else bpy.data.objects["Isparta_Field"]; sp.show_gizmo_object_translate = act is not None
    v.tag_redraw()
def cursor(n):
    """imleç: pencere pikseli (sol üst köken) ve basılı mı"""
    w, s, v = W(); rg = next(r for r in v.regions if r.type == "WINDOW"); r3 = v.spaces.active.region_3d; r3.update()
    def pt(k):
        g = X[k]; c = sum((o.matrix_world@Vector((0, 0, (o.dimensions.z or .1)*.5)) for o, _ in g), Vector())/len(g); q = proj(rg, r3, c); return Vector((rg.x+q.x, w.height-(rg.y+q.y)))
    az, el = (math.degrees(q) for q in cam(min(n, T3-1))[:2]); orb = Vector((500-az*6.5, 640+(el-22)*9)); L = lambda a, b, t: a.lerp(b, t)
    if n < 108: p = orb
    elif n < 116: p = L(orb, pt("kids"), ez(107, 114, n))
    elif n < 148: p = pt("kids")
    elif n < 160: p = L(pt("kids"), pt("gul"), ez(148, 158, n))
    elif n < 190: p = pt("gul")
    elif n < 202: p = L(pt("gul"), pt("kus"), ez(190, 200, n))
    elif n < 229: p = pt("kus")
    else: p = L(X.setdefault("son", pt("kus")) if n < T3 else Vector((620, 420)), Vector((760, 900)), ez(229, 258, n))
    return round(p.x, 1), round(p.y, 1), int(4 <= n < 32 or 38 <= n < 68 or 76 <= n < 106 or 116 <= n < 145 or 160 <= n < 189 or 202 <= n < 228)
def step():
    if st["r"] < 3: prepare(st["r"]); st["r"] += 1; return .4
    if st["i"] >= len(FR): bpy.ops.wm.quit_blender(); return None
    n = FR[st["i"]]; w, s, v = W()
    if st["p"] == 0: pose(n); st["p"] = 1; return .02
    t = time.time(); bpy.ops.wm.redraw_timer(type="DRAW_WIN_SWAP", iterations=2+(6 if st["i"] == 0 else 0)+(30 if n >= T2 and not X.setdefault("sicak", False) else 0)); c = cursor(n); X["sicak"] = X["sicak"] or n >= T2 if "sicak" in X else False
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "x11grab", "-draw_mouse", "0", "-video_size", f"{w.width}x{w.height}", "-i", os.environ["DISPLAY"], "-frames:v", "1", f"{OUT}/u_{n:04d}.png"]); json.dump(c, open(f"{OUT}/c_{n:04d}.json", "w"))
    print("SHOT", n, round(time.time()-t, 1), c, flush=True); st["i"] += 1; st["p"] = 0; return .01
def tick():
    try: return step()
    except Exception: import traceback; traceback.print_exc(); sys.stderr.flush(); os._exit(1)
bpy.app.timers.register(tick, first_interval=2.5)
