import onnxruntime as ort,numpy as np,sys,os
from PIL import Image
o=ort.SessionOptions();o.intra_op_num_threads=4
s=ort.InferenceSession('rvm.onnx',o,providers=['CPUExecutionProvider'])
d,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);os.makedirs(d+'m',exist_ok=True)
r=[np.zeros([1,1,1,1],np.float32)]*4
seq=[a]*4+list(range(a,b))
for k,i in enumerate(seq):
    im=Image.open(f'{d}/{i:03d}.jpg');x=np.asarray(im.resize((720,1280)),np.float32).transpose(2,0,1)[None]/255
    f,p,*r=s.run(None,{'src':x,'r1i':r[0],'r2i':r[1],'r3i':r[2],'r4i':r[3],'downsample_ratio':np.array([.4],np.float32)})
    if k>=4: Image.fromarray((p[0,0]*255).astype(np.uint8)).save(f'{d}m/{i:03d}.png')
