# id: 3
import unreal as u
s = u.get_editor_subsystem(u.EditorActorSubsystem)
for a in s.get_all_level_actors():
    if a.get_actor_label() == "bridge-test":
        a.set_actor_scale3d(u.Vector(8, 8, 8))
u.log("bridge command 3 ran")
