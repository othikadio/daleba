import sys,os,math;sys.path.insert(0,'/tmp/claude-0/s/080754590847/scratchpad/mag')
import sc
from sc import ss
D='/tmp/claude-0/s/080754590847/scratchpad/mag/r/'
G=sys.argv[-1]
def go(s,name,st,box):
    if os.path.exists(D+name+'.png'): return
    sc.dyn(s,*st)
    if box: sc.crop(s,*box)
    else: sc.crop(s,0,440,720,1280)
    sc.shot(s,D+'_'+name+'.png');os.rename(D+'_'+name+'.png',D+name+'.png');print('ok',name,flush=True)
def W(f):
    t=ss(f/16)-ss((f-82)/14); w=max(0,min(1,(f-20)/64)); fl=ss((f-14)/6) if f<78 else 0
    if 78<=f<84: fl=0
    return (w,(.35+.9*t,.32,2.45,fl,1-.85*w),0,0,0)
if G in('U',):
    s=sc.build(False);s.sc.cycles.samples=28;s.sc.render.threads=2
    go(s,'P0',(0,None,0,0,0),None);go(s,'P6',(1,None,1,1,1),None)
else:
    s=sc.build();s.sc.render.threads=2
    s.sc.cycles.samples=28
    if G=='A':
        go(s,'P1',(0,None,0,0,0),None);go(s,'P2',(1,None,0,0,0),None);s.sc.cycles.samples=12
        for f in [*range(30),*range(30,82,2),*range(82,98)]: go(s,f'W{f:03d}',W(f),(140,480,580,970))
    if G=='B':
        for n,a in(('P3',(1,None,1,0,0)),('P4',(1,None,1,1,0)),('P5',(1,None,1,1,1))): go(s,n,a,None)
        s.sc.cycles.samples=12
        for f in range(34): go(s,f'M{f:03d}',(1,None,1,1,ss(f/33)),(390,530,720,910))
        for f in range(84): go(s,f'B{f:03d}',(1,None,1,max(.001,(f+1)/84),0),(140,940,580,1120))
        for f in [*range(0,60,2),59]: go(s,f'C{f:03d}',(1,None,max(.004,(f+1)/60),0,0),(140,780,440,1000))
