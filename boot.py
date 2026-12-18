import unreal as u
import urllib.request as rq
import time
import traceback
import builtins

BASE = "https://raw.githubusercontent.com/benny410/uefn-bridge/main/"
ST = {"acc": 0.0, "seen": None}


def _tick(dt):
    ST["acc"] += dt
    if ST["acc"] < 4:
        return
    ST["acc"] = 0
    try:
        t = rq.urlopen(BASE + "cmd.py?t=" + str(time.time()), timeout=5).read().decode("utf-8")
        first = t.split("\n", 1)[0]
        if first != ST["seen"]:
            ST["seen"] = first
            exec(compile(t, "cmd.py", "exec"), {"u": u})
    except Exception:
        u.log_warning(traceback.format_exc())


if getattr(builtins, "_uefn_bridge_h", None) is not None:
    try:
        u.unregister_slate_post_tick_callback(builtins._uefn_bridge_h)
    except Exception:
        pass
builtins._uefn_bridge_h = u.register_slate_post_tick_callback(_tick)
u.log("uefn-bridge running")
