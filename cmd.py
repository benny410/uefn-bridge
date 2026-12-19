# id: 6
import unreal as u
import builtins, time, traceback
import urllib.request as rq
import urllib.error as ue
s = u.get_editor_subsystem(u.EditorActorSubsystem)

# diagnostic report shown as a pop-up
rep = []
try:
    r = u.AssetRegistryHelpers.get_asset_registry()
    c = [str(x.package_name) for x in r.get_all_assets() if "/BRCoreMaterials/" in str(x.package_name) and any(k in str(x.asset_name).lower() for k in ("dirt", "clay", "mud", "soil"))]
    rep.append("dirt matches: " + str(len(c)))
    rep.extend(c[:8])
except Exception:
    rep.append("search error: " + traceback.format_exc()[-300:])
try:
    u.EditorDialog.show_message(u.Text("Bridge report"), u.Text("\n".join(rep)), u.AppMsgType.OK)
except Exception:
    u.log_warning("report: " + " | ".join(rep))

# poller v3: reads through the GitHub API (not cached), checks every 10 s
hb = None
for a in s.get_all_level_actors():
    if a.get_actor_label() == "bridge-hb":
        hb = a
if hb is None:
    hb = s.spawn_actor_from_object(u.EditorAssetLibrary.load_asset("/Engine/BasicShapes/Cube"), u.Vector(0, 0, 900), u.Rotator(roll=0, pitch=0, yaw=0))
    hb.set_actor_label("bridge-hb")
API = "https://api.github.com/repos/benny410/uefn-bridge/contents/cmd.py"
ST3 = {"acc": 0.0, "etag": None, "seen": "# id: 6", "n": 0}


def _tick3(dt):
    try:
        ST3["acc"] += dt
        if ST3["acc"] < 10:
            return
        ST3["acc"] = 0
        ST3["n"] += 1
        k = 1 + ST3["n"] % 4
        hb.set_actor_scale3d(u.Vector(k, k, k))
        hd = {"Accept": "application/vnd.github.raw", "User-Agent": "uefn-bridge"}
        if ST3["etag"]:
            hd["If-None-Match"] = ST3["etag"]
        try:
            resp = rq.urlopen(rq.Request(API, headers=hd), timeout=5)
        except ue.HTTPError as e:
            if e.code == 304:
                return
            raise
        ST3["etag"] = resp.headers.get("ETag")
        t = resp.read().decode("utf-8")
        first = t.split("\n", 1)[0]
        if first != ST3["seen"]:
            ST3["seen"] = first
            exec(compile(t, "cmd.py", "exec"), {"u": u, "s": s})
    except Exception:
        try:
            hb.set_actor_scale3d(u.Vector(0.3, 0.3, 0.3))
        except Exception:
            pass
        u.log_warning(traceback.format_exc())


for nm in ("_uefn_bridge_h", "_uefn_bridge_h2", "_uefn_bridge_h3"):
    h = getattr(builtins, nm, None)
    if h is not None:
        try:
            u.unregister_slate_post_tick_callback(h)
        except Exception:
            pass
builtins._uefn_bridge_h3 = u.register_slate_post_tick_callback(_tick3)
u.log("bridge poller v3 running")
