# id: 1
import unreal as u
s = u.get_editor_subsystem(u.EditorActorSubsystem)
a = s.spawn_actor_from_object(u.EditorAssetLibrary.load_asset("/Engine/BasicShapes/Cube"), u.Vector(0, 0, 400), u.Rotator(roll=0, pitch=0, yaw=0))
a.set_actor_label("bridge-test")
a.set_actor_scale3d(u.Vector(3, 3, 3))
u.log("bridge command 1 ran")
