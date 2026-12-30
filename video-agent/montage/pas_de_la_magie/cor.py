import sys,json,math;sys.path.insert(0,'/tmp/claude-0/s/080754590847/scratchpad/mag')
import sc
s=sc.build();o=[]
for f in range(34):
    s.mir.rotation_euler=(0,0,math.pi*(1-sc.ss(f/33)));sc.bpy.context.view_layer.update();o.append(sc.corners(s))
json.dump(o,open('/tmp/claude-0/s/080754590847/scratchpad/mag/cor.json','w'))
