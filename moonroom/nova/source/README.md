# Moonroom Nova

Copy the ai folder into garrysmod/data/starfall and open ai/moonroom.txt in the Starfall editor. Keep all 16 adjacent mesh files. Place the chip on level ground with about 295 units clear ahead.

The chip fetches baked textures from pinned GitHub revisions. The render.renderscene permission enables the moving window. The included texture copies are for editing and backup. Playing the chip still requires network access.

## Editing

Open blender/Moonroom-Atelier.blend in Blender 5.3 for the editable furniture, lights and room. The scene uses a static window for previews. The Starfall chip draws the moving view with the meshes and textures in window. The two ice layers are also in blender/IceField.blend.

The optional CUDA bake script writes new textures into blender/nova. From the blender directory run `blender -b -P bake.py -- 6` to bake the workstation section. The published room combines multiple bake passes. Changing geometry or UVs also requires updating the matching mesh export.

The complete ZIP includes the baked OBJ and MTL files in room and the Blender renders in previews.
