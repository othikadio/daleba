import bpy,math,sys,json,random
from mathutils import Vector,noise
from bpy_extras.object_utils import world_to_camera_view
W,H=720,1280
def clean():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def mat(name,col,rough=.5,**k):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m
def mesh(name,v,f,m,smooth=True):
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],f);me.update();o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o)
    me.materials.append(m)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def lathe(name,prof,m,n=72,loc=(0,0,0)):
    v=[];f=[]
    for r,z in prof:
        for i in range(n): a=2*math.pi*i/n; v.append((r*math.cos(a),r*math.sin(a),z))
    for j in range(len(prof)-1):
        for i in range(n): f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    o=mesh(name,v,f,m);o.location=loc;return o
def fant(m):
    nt=m.node_tree;b=nt.nodes['Principled BSDF'];o=nt.nodes['Material Output'];lp=nt.nodes.new('ShaderNodeLightPath');t=nt.nodes.new('ShaderNodeBsdfTransparent');x=nt.nodes.new('ShaderNodeMixShader');a=nt.nodes.new('ShaderNodeMath');a.operation='MAXIMUM'
    nt.links.new(lp.outputs['Is Shadow Ray'],a.inputs[0]);nt.links.new(lp.outputs['Is Diffuse Ray'],a.inputs[1]);nt.links.new(a.outputs[0],x.inputs[0]);nt.links.new(b.outputs[0],x.inputs[1]);nt.links.new(t.outputs[0],x.inputs[2]);nt.links.new(x.outputs[0],o.inputs[0])
def ss(x): x=max(0,min(1,x)); return x*x*(3-2*x)
BOWL=(-.62,-.55,0); CAN=(-2.05,.9,0); MIR=(1.75,1.0,0)
def bowl_r(z): return .30+.72*math.sqrt(max(0,min(1,(z-.12)/.85)))
class S: pass
def build(candle=True):
    clean(); s=S(); sc=bpy.context.scene; s.sc=sc
    cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co
    co.location=(0,-11.5,5.0);co.rotation_euler=(Vector((0,0,1.0))-co.location).to_track_quat('-Z','Y').to_euler()
    cam.sensor_fit='HORIZONTAL';cam.lens=70;cam.shift_y=.24;cam.dof.use_dof=False
    sc.render.resolution_x=W;sc.render.resolution_y=H
    def area(loc,e,size,col,tgt=(0,0,0)):
        l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=size;l.color=col;o=bpy.data.objects.new('a',l);o.location=loc
        o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
    area((3.5,-3,6),95,2.5,(1,.86,.7)); area((-4.5,3,4.5),85,1.6,(1,.72,.45)); area((0,5,5),70,3,(.75,.9,1))
    if candle:
        l=bpy.data.lights.new('p','POINT');l.energy=430;l.color=(1,.5,.18);l.shadow_soft_size=.12;o=bpy.data.objects.new('p',l);o.location=(CAN[0],CAN[1]-.05,1.95);sc.collection.objects.link(o)
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.35,.25,.18,1);w.node_tree.nodes['Background'].inputs[1].default_value=.18
    # nappe
    cl=mat('nappe',(.012,.085,.055),.9,Sheen_Weight=.5,Sheen_Roughness=.4)
    n=140;v=[];f=[]
    for j in range(n+1):
        for i in range(n+1):
            x=-6+12*i/n;y=-6+8.3*j/n;z=.035*noise.noise(Vector((x*.8,y*.5,1)))+.02*noise.noise(Vector((x*2.2,y*1.1,4)))
            e=max(0,y-2.0);z-=e*e*3; v.append((x,y,z-.03))
    for j in range(n):
        for i in range(n): a=j*(n+1)+i; f.append((a,a+1,a+n+2,a+n+1))
    mesh('nappe',v,f,cl)
    # bougie
    wax=mat('cire',(.86,.76,.6),.45,Subsurface_Weight=.5,Subsurface_Scale=.25)
    lathe('cire',[(0,.1),(.33,.1),(.34,.2),(.335,1.4),(.31,1.45),(.27,1.41),(.12,1.37),(0,1.36)],wax,loc=CAN)
    cer=mat('cer',(.45,.13,.05),.35,Coat_Weight=.4)
    lathe('coupelle',[(0,.02),(.5,.02),(.62,.14),(.6,.17),(.47,.08),(0,.08)],cer,loc=CAN)
    lathe('meche',[(0,1.36),(.018,1.36),(.014,1.6),(0,1.61)],mat('mch',(.02,.015,.01),.9),12,CAN)
    # bol
    gl=mat('verre',(.97,1,.99),.02,Transmission_Weight=1,IOR=1.45)
    fant(gl)
    ex=[(0,0),(.36,0),(.38,.05)]+[(bowl_r(.12+.85*k/14)+.045,.09+.88*k/14) for k in range(15)]
    inn=[(bowl_r(.12+.85*k/14),.12+.85*k/14) for k in range(14,-1,-1)]+[(0,.12)]
    lathe('bol',ex+inn,gl,loc=BOWL)
    # linge + miroir
    lin=mat('lin',(.75,.64,.5),.95)
    v=[];f=[];nx,ny=60,24
    for j in range(ny+1):
        for i in range(nx+1):
            x=-.05+2.75*i/nx;y=-3.05+1.35*j/ny; v.append((x+.05*(j/ny),y+.03*math.sin(x*3),.025+.02*noise.noise(Vector((x*3,y*2,9)))))
    for j in range(ny):
        for i in range(nx): a=j*(nx+1)+i; f.append((a,a+1,a+nx+2,a+nx+1))
    o=mesh('lin',v,f,lin);o.location=(-1.35,0,0)
    s.mir=bpy.data.objects.new('mir',None);sc.collection.objects.link(s.mir);s.mir.location=(MIR[0],MIR[1],1.75)
    bois=mat('bois',(.23,.085,.035),.4,Coat_Weight=.3)
    R=1.16
    cad=lathe('cadre',[(0,-.05),(R+.1,-.05),(R+.16,0),(R+.1,.06),(R,.05),(R-.01,.03)],bois,96);cad.parent=s.mir;cad.rotation_euler=(math.pi/2,0,0)
    g=lathe('glace',[(0,.03),(R,.03)],mat('glace',(.05,.045,.04),.05,Metallic=1),96);g.parent=s.mir;g.rotation_euler=(math.pi/2,0,0)
    lathe('pied',[(0,.02),(.62,.02),(.64,.08),(.5,.13),(.09,.2),(.07,.35),(.08,.5),(0,.5)],bois,loc=(MIR[0],MIR[1],0))
    s.hair=mat('cheveux',(.03,.013,.007),.38,Specular_IOR_Level=.4)
    s.gl=gl;s.dyn=[]
    sc.render.engine='CYCLES';c=sc.cycles;c.samples=28;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=9;c.transmission_bounces=8;c.transparent_max_bounces=8;c.caustics_refractive=False;c.caustics_reflective=False;c.sample_clamp_indirect=3
    sc.render.film_transparent=True;sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA';sc.view_settings.view_transform='AgX';sc.view_settings.exposure=.35
    sc.render.use_border=True;sc.render.use_crop_to_border=False;sc.render.border_min_x=0;sc.render.border_max_x=1;sc.render.border_min_y=0;sc.render.border_max_y=.64
    sc.render.threads_mode='FIXED';sc.render.threads=4;sc.render.use_persistent_data=True
    return s
TURN,WW,AA=2.6,.14,.19
random.seed(4)
HR=[(k%3,random.gauss(0,.5),random.gauss(0,.5),random.random()*6.28,random.random()) for k in range(560)]
def hair_pts(br,L=2.45,x0=-1.32,y0=-2.42,N=110):
    out=[]
    for st,a,b,ph,q in HR:
        pts=[]; m=math.hypot(a,b); 
        if m>1.1: a,b=a/m*1.1,b/m*1.1
        for i in range(N+1):
            u=i/N; front=br*1.25; k=ss((front-u)/.16) if br>0 else 0
            t=u*2*math.pi*TURN+st*2*math.pi/3
            tap=1-.45*u; att=ss(u/.06)
            # tresse
            cy=AA*tap*math.sin(t);cz=.1*tap*math.sin(2*t); w=WW*tap
            yy=cy+a*w; zz=cz+b*w*.75; ty=yy*.57-zz*.82+.05; tz=.05+.27*tap+yy*.82+zz*.57
            # mèche libre
            ly=(st-1)*.13+a*.2*(1+.5*u)+.07*math.sin(u*7+st)+.025*math.sin(u*26+ph); lz=.09+abs(b)*.07
            y=ly*(1-k)+ty*k; z=lz*(1-k)+tz*k+.16*math.sin(math.pi*k)*.6*(1 if br<1 else 0)
            q1=.32+.68*att; y=.04+(y-.04)*q1; zc=.3*(1-u*.55); z=zc+(z-zc)*q1
            if br>=.92: q2=1-.5*ss((br-.92)/.08)*math.exp(-((u-.93)/.03)**2); y=.04+(y-.04)*q2; z=.17+(z-.17)*q2
            le=1-.10*q*(1-0*k)
            pts.append((x0+L*u*(le if u>.5 else 1-(1-le)*u*2),y0+y,z+.02))
        out.append(pts)
    return out
def dyn(s,w,jug,cr,br,mi):
    for o in s.dyn: bpy.data.objects.remove(o,do_unlink=True)
    s.dyn=[]
    if getattr(s,'br',None)!=br:
        for o in getattr(s,'hd',[]): bpy.data.objects.remove(o,do_unlink=True)
        s.hd=[];s.br=br
        cu=bpy.data.curves.new('h','CURVE');cu.dimensions='3D';cu.bevel_depth=.0125;cu.bevel_resolution=1;cu.materials.append(s.hair)
        for p in hair_pts(br):
            sp=cu.splines.new('POLY');sp.points.add(len(p)-1);sp.points.foreach_set('co',[c for q in p for c in (*q,1)]);sp.use_smooth=True
            for i,pt in enumerate(sp.points): pt.radius=1-.5*i/len(p)
        o=bpy.data.objects.new('h',cu);bpy.context.collection.objects.link(o);s.hd.append(o)
        # liens
        lien=mat('lien',(.5,.12,.04),.5)
        a=lathe('l1',[(.15,-.07),(.2,-.05),(.2,.05),(.15,.07)],lien,32,(-1.27,-2.38,.31));a.rotation_euler=(0,math.pi/2,0);s.hd.append(a)
        if br>=1:
            a=lathe('l2',[(.09,-.05),(.135,-.04),(.135,.04),(.09,.05)],lien,32,(.95,-2.38,.19));a.rotation_euler=(0,math.pi/2,0);s.hd.append(a)
    if w>0:
        z=.14+.56*w; pr=[(0,.125)]+[(bowl_r(.12+(z-.12)*k/10)-.004,.125+(z-.125)*k/10) for k in range(11)]+[(0,z)]
        if cr<=0: m=mat('eau',(.9,.98,1),.0,Transmission_Weight=1,IOR=1.33);fant(m)
        else:
            m=mat('creme',(.27,.47,.17),.38,Subsurface_Weight=.25,Subsurface_Scale=.1,Coat_Weight=.3);nt=m.node_tree;b=nt.nodes['Principled BSDF']
            if cr<1:
                tc=nt.nodes.new('ShaderNodeTexCoord');nz=nt.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=3.2;nz.inputs['Distortion'].default_value=2.2;nz.noise_dimensions='4D';nz.inputs['W'].default_value=cr*.9
                rp=nt.nodes.new('ShaderNodeValToRGB');e=1-cr*1.05;rp.color_ramp.elements[0].position=max(0,min(.98,e*.9-.04));rp.color_ramp.elements[1].position=max(.01,min(1,e*.9+.12))
                rp.color_ramp.elements[0].color=(1,1,1,1);rp.color_ramp.elements[1].color=(0,0,0,1)
                nt.links.new(tc.outputs['Object'],nz.inputs['Vector']);nt.links.new(nz.outputs['Fac'],rp.inputs['Fac']);nt.links.new(rp.outputs['Color'],b.inputs['Transmission Weight'])
        # surface
        n=72;rings=26;R=pr[-2][0];v=[(0,0,.125)];
        o=lathe('liq',pr[:-1],m,72,BOWL);s.dyn.append(o)
        v=[];f=[]
        for j in range(rings+1):
            r=R*j/rings
            for i in range(n):
                a=2*math.pi*i/n; h=0
                if jug: h=.018*math.sin(r*22-w*70)*math.exp(-r*1.6)
                if cr>0: h+=cr*.05*math.sin(3*a*0+r*17+a+cr*7)*(1-r/R)**.4*(r/R)**.5
                v.append((r*math.cos(a),r*math.sin(a),z+h*(1-(r/R)**6)))
        for j in range(rings):
            for i in range(n): f.append((j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n))
        o=mesh('surf',v,f,m);o.location=BOWL;s.dyn.append(o)
    if jug:
        tilt,jx,jz,flow,lev=jug
        e=bpy.data.objects.new('j',None);bpy.context.collection.objects.link(e);e.location=(BOWL[0]+jx,BOWL[1],jz);e.rotation_euler=(0,-tilt,0);s.dyn.append(e)
        pr=[(0,0),(.36,0),(.42,.08),(.44,.5),(.36,.85),(.3,1.05),(.34,1.2),(.31,1.2),(.27,1.05),(.33,.84),(.4,.5),(.385,.1),(0,.07)]
        a=lathe('car',pr,s.gl,56);a.parent=e;a.location=(.34,0,-1.2);s.dyn.append(a)
        if lev>0:
            # eau restante : volume coupé à l'horizontale
            m=mat('eau2',(.9,.98,1),0,Transmission_Weight=1,IOR=1.33);fant(m)
            q=[(0,.08)]+[(r-.012,zz) for r,zz in ((.385,.1),(.4,.5),(.33,.84))][:]
            top=.1+.6*lev; q=[(0,.09),(.37,.11),(.385,min(top,.5))]+([(.385-.17*(top-.5),top)] if top>.5 else [])+[(0,top)]
            a=lathe('ej',q,m,48);a.parent=e;a.location=(.34,0,-1.2);s.dyn.append(a)
        if flow>0:
            z1=.14+.56*w;m=mat('jet',(.9,.98,1),0,Transmission_Weight=1,IOR=1.33);fant(m);x=BOWL[0]+jx;n=16;pr=[];v=[];f=[];K=26
            zb=jz-(jz-z1)*min(1,flow*1.0)
            for k in range(K+1):
                u=k/K;zz=jz-(jz-zb)*u;cx=x-.16*math.sqrt(u);r=.055-.022*u+.006*math.sin(u*30-w*160)
                for i in range(n): a=2*math.pi*i/n;v.append((cx+r*math.cos(a),BOWL[1]+r*math.sin(a),zz))
            for k in range(K):
                for i in range(n): f.append((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i))
            f.append(tuple(range(n)));f.append(tuple(K*n+n-1-i for i in range(n)))
            s.dyn.append(mesh('jet',v,f,m))
    s.mir.rotation_euler=(0,0,math.pi*(1-mi))
    bpy.context.view_layer.update()
def corners(s,R=1.16):
    o=[]
    for x,z in((-R,R),(R,R),(R,-R),(-R,-R)):
        c=world_to_camera_view(s.sc,s.sc.camera,s.mir.matrix_world@Vector((x,-.035,z)));o.append((c.x*W,(1-c.y)*H))
    return o
def proj(s,p): c=world_to_camera_view(s.sc,s.sc.camera,Vector(p));return(c.x*W,(1-c.y)*H)
def crop(s,x0,y0,x1,y1):
    r=s.sc.render;r.use_crop_to_border=True;r.border_min_x=x0/W;r.border_max_x=x1/W;r.border_min_y=1-y1/H;r.border_max_y=1-y0/H
def shot(s,path): s.sc.render.filepath=path;bpy.ops.render.render(write_still=True)
