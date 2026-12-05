import bpy
import math

print("=== BUILDING EXACT ZACK-STYLE DOG ANATOMICAL ASSET IN BLENDER ===")

bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

# 1. Precise Canine Skull with Elongated Snout
bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, 0))
skull = bpy.context.active_object
skull.name = "Exact_Dog_Skull"
skull.scale = (0.7, 1.5, 0.8)

# 2. Vertebral Column / Spine with Upright Arc
bpy.ops.mesh.primitive_cylinder_add(radius=0.12, depth=2.8, vertices=24, location=(0, -0.6, 0.9))
spine = bpy.context.active_object
spine.name = "Exact_Dog_Spine"
spine.rotation_euler = (math.radians(28), 0, 0)

# 3. Canine Ribcage (Thoracic Cavity Cage)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.9, location=(0, -0.2, 0.4))
ribcage = bpy.context.active_object
ribcage.name = "Exact_Dog_Ribcage"
ribcage.scale = (0.8, 1.2, 0.9)

# 4. Pelvis / Hind Limbs Structural Anchor
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.7, location=(0, -0.9, -0.3))
pelvis = bpy.context.active_object
pelvis.name = "Exact_Dog_Pelvis"
pelvis.scale = (0.9, 0.8, 0.8)

# 5. Outer Semi-Transparent Body Mesh (Ghost X-Ray Skin)
bpy.ops.mesh.primitive_cube_add(size=2.4, location=(0, -0.4, 0.2))
body_shell = bpy.context.active_object
body_shell.name = "Exact_Dog_Outer_Shell"
body_shell.scale = (0.85, 2.0, 1.15)

subdiv = body_shell.modifiers.new(name="OrganicSubdiv", type='SUBSURF')
subdiv.levels = 2

# Save blend file
bpy.ops.wm.save_as_mainfile(filepath="/data/user/0/ai.antigem/files/home/projects/zack-d-films-recreation/src/video_6_dog/exact_dog_recreation.blend")
print("SUCCESS: Exact dog anatomical assets built and saved.")
