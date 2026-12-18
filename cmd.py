# id: 2
import unreal as u
s = u.get_editor_subsystem(u.EditorActorSubsystem)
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
