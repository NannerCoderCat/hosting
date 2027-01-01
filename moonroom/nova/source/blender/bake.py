import bpy,os,sys
from pathlib import Path
os.chdir(Path(__file__).parent)
bpy.ops.wm.open_mainfile(filepath=os.path.abspath('Moonroom-Atelier.blend'))
s=bpy.context.scene
prefs=bpy.context.preferences.addons['cycles'].preferences;prefs.compute_device_type='CUDA';prefs.refresh_devices()
for d in prefs.devices:d.use=d.type=='CUDA'
s.cycles.device='GPU'
s.cycles.samples=72;s.cycles.use_adaptive_sampling=False
s.render.bake.use_pass_glossy=False;s.render.bake.use_pass_transmission=False
s.render.bake.margin_type='EXTEND'
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
s.view_settings.exposure=-.78
s.view_settings.exposure=-.85;s.cycles.samples=48;s.render.use_persistent_data=True
Path('opal').mkdir(exist_ok=True)
# Keep the striped gas giant mapped in its own frame.
for m in bpy.data.materials:
 if m.name=='Gas giant':
  tree=m.node_tree
  for n in list(tree.nodes):
   if n.type=='TEX_WAVE':
    co=tree.nodes.new('ShaderNodeTexCoord');ob=next(o for o in s.objects if o.type=='MESH' and o.data.materials[0]==m)
    empty=bpy.data.objects.new('Planet coordinates',None);s.collection.objects.link(empty);empty.matrix_world=ob.matrix_world;empty.scale=(.9144,.2032,.9144);co.object=empty;tree.links.new(co.outputs['Object'],n.inputs[0])
for k in [int(a) for a in sys.argv[sys.argv.index('--')+1:]]:
 objects=[o for o in s.objects if o.get('section')==k]
 bpy.ops.object.select_all(action='DESELECT')
 for o in objects:o.select_set(True)
 bpy.context.view_layer.objects.active=objects[0];bpy.ops.object.join()
 obj=bpy.context.object;obj.name='Layer%d'%k
 im=bpy.data.images.new('Atlas%d'%k,1536,1536,float_buffer=True,alpha=False)
 for m in obj.data.materials:
  if not m:continue
  tree=m.node_tree;node=tree.nodes.new('ShaderNodeTexImage');node.image=im;tree.nodes.active=node
 print('Baking',k,flush=True)
 bpy.ops.object.bake(type='COMBINED',margin=5,use_clear=True)
 im.scale(1024,1024);im.save_render(os.path.abspath('nova/room%d.png'%k),scene=s)
 print('Finished',k,flush=True)








