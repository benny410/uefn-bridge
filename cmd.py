# id: 7
import unreal as u
import traceback
rep = []
try:
    r = u.AssetRegistryHelpers.get_asset_registry()
    c = [str(x.package_name) for x in r.get_all_assets() if "/BRCoreMaterials/" in str(x.package_name) and any(k in str(x.asset_name).lower() for k in ("dirt", "clay", "mud", "soil"))]
    rep.append("dirt matches: " + str(len(c)))
    rep.extend(c[:10])
except Exception:
    rep.append("search error: " + traceback.format_exc()[-300:])
u.EditorDialog.show_message(u.Text("Bridge report"), u.Text("\n".join(rep)), u.AppMsgType.OK)
