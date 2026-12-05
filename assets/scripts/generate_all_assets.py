import bpy
import math

print("=== STARTING 3D ASSET GENERATION PIPELINE (ZACK D FILMS STYLE) ===")

# Clear scene
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

# 1. Generate Character Eyeball / Cornea Asset (for "Never Blink" short)
bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, location=(0, 0, 0))
eyeball = bpy.context.active_object
eyeball.name = "Asset_Eyeball"

# Add Subdivision surface for smooth organic look
mod_subsurf = eyeball.modifiers.new(name="Subdiv", type='SUBSURF')
mod_subsurf.levels = 2

# 2. Generate Eyelid / Shell Asset (Translucent Cornea Layer)
bpy.ops.mesh.primitive_uv_sphere_add(radius=1.05, location=(0, 0, 0))
shell = bpy.context.active_object
shell.name = "Asset_Cornea_Shell"

# Assign transparent material simulation properties
mat = bpy.data.materials.new(name="Glass_Cornea")
mat.use_nodes = True
nodes = mat.node_tree.nodes
nodes.clear()

node_output = nodes.new(type='ShaderNodeOutputMaterial')
node_principled = nodes.new(type='ShaderNodeBsdfPrincipled')
node_principled.inputs['Transmission Weight'].default_value = 1.0
node_principled.inputs['Roughness'].default_value = 0.05
node_principled.inputs['IOR'].default_value = 1.45

mat.node_tree.links.new(node_principled.outputs['BSDF'], node_output.inputs['Surface'])
shell.data.materials.append(mat)

# 3. Generate Arena / Chair Support Asset
bpy.ops.mesh.primitive_cylinder_add(radius=2.0, depth=0.2, location=(0, 0, -1.5))
chair = bpy.context.active_object
chair.name = "Asset_Tracking_Chair"

# Save generated blend file
bpy.ops.wm.save_as_mainfile(filepath="/data/user/0/ai.antigem/files/home/projects/zack-d-films-recreation/assets/models/zack_assets_generated.blend")
print("All 3D assets successfully generated and saved to assets/models/zack_assets_generated.blend")
