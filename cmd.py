# id: 5
import unreal as u
import builtins, time, traceback
import urllib.request as rq
s = u.get_editor_subsystem(u.EditorActorSubsystem)

# work: remove test cube, put dirt on infield and mound
for a in s.get_all_level_actors():
    if a.get_actor_label() == "bridge-test":
        s.destroy_actor(a)
r = u.AssetRegistryHelpers.get_asset_registry()
c = [x for x in r.get_all_assets() if "/BRCoreMaterials/" in str(x.package_name) and any(k in str(x.asset_name).lower() for k in ("dirt", "clay", "mud", "soil"))]
c.sort(key=lambda x: "Nanite" not in str(x.asset_name))
u.log("dirt candidates: " + str([str(x.package_name) for x in c[:10]]))
if c:
    m = c[0].get_asset()
    for a in s.get_all_level_actors():
        if a.get_actor_label() in ("stadium-infield", "stadium-mound"):
            a.static_mesh_component.set_material(0, m)

# poller v2 with a visible heartbeat cube
hb = None
for a in s.get_all_level_actors():
    if a.get_actor_label() == "bridge-hb":
        hb = a
if hb is None:
    hb = s.spawn_actor_from_object(u.EditorAssetLibrary.load_asset("/Engine/BasicShapes/Cube"), u.Vector(0, 0, 900), u.Rotator(roll=0, pitch=0, yaw=0))
    hb.set_actor_label("bridge-hb")
BASE = "https://raw.githubusercontent.com/benny410/uefn-bridge/main/"
ST2 = {"acc": 0.0, "seen": "# id: 5", "n": 0}


def _tick2(dt):
    try:
        ST2["acc"] += dt
        if ST2["acc"] < 4:
            return
        ST2["acc"] = 0
        ST2["n"] += 1
        hb.set_actor_scale3d(u.Vector(1 + ST2["n"] % 4, 1 + ST2["n"] % 4, 1 + ST2["n"] % 4))
        t = rq.urlopen(BASE + "cmd.py?t=" + str(time.time()), timeout=5).read().decode("utf-8")
        first = t.split("\n", 1)[0]
        if first != ST2["seen"]:
            ST2["seen"] = first
            exec(compile(t, "cmd.py", "exec"), {"u": u})
    except Exception:
        try:
            hb.set_actor_scale3d(u.Vector(0.3, 0.3, 0.3))
        except Exception:
            pass
        u.log_warning(traceback.format_exc())


for nm in ("_uefn_bridge_h", "_uefn_bridge_h2"):
    h = getattr(builtins, nm, None)
    if h is not None:
        try:
            u.unregister_slate_post_tick_callback(h)
        except Exception:
            pass
builtins._uefn_bridge_h2 = u.register_slate_post_tick_callback(_tick2)
u.log("bridge poller v2 running")
