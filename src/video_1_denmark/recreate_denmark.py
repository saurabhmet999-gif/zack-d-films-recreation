import bpy
import math

print("=== STARTING RECONSTRUCTION PIPELINE: VIDEO 1 (Why Denmark Grew) ===")

# Clear existing objects
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

# 1. Setup Camera for 9:16 Vertical Short (360x640)
cam_data = bpy.data.cameras.new(name="ZackCamData")
cam_data.lens = 40
cam_obj = bpy.data.objects.new(name="ZackCam", object_data=cam_data)
bpy.context.scene.collection.objects.link(cam_obj)
bpy.context.scene.camera = cam_obj

cam_obj.location = (0, -12, 8)
cam_obj.rotation_euler = (math.radians(50), 0, 0)

# 2. Setup Cinematic Studio Lighting
light_data_key = bpy.data.lights.new(name="KeyLight", type='AREA')
light_data_key.energy = 1500
light_obj_key = bpy.data.objects.new(name="KeyLightObj", object_data=light_data_key)
bpy.context.scene.collection.objects.link(light_obj_key)
light_obj_key.location = (5, -5, 10)

# 3. Create Terrain Base using standard grid operator
bpy.ops.mesh.primitive_grid_add(size=10, x_subdivisions=64, y_subdivisions=64, location=(0,0,0))
terrain = bpy.context.active_object
terrain.name = "DenmarkTerrain"

# Add Displace modifier
mod_disp = terrain.modifiers.new(name="Topography", type='DISPLACE')
tex = bpy.data.textures.new("TerrainTex", type='CLOUDS')
tex.noise_scale = 2.5
mod_disp.texture = tex
mod_disp.strength = 1.2

# Add Solidify modifier for 3D cross-section thickness
mod_solid = terrain.modifiers.new(name="CutawayThickness", type='SOLIDIFY')
mod_solid.thickness = 0.8

print("Video 1 3D scene geometry, camera, and lighting configured successfully!")
