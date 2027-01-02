# Builds every character, weapon and pickup for DIAPER DEMOLITION.
#   Blender -b --factory-startup --python-exit-code 1 -P make_models.py -- ../assets/models.glb
# Objects are named kind_part; each part's origin is its joint. Front is -Y (becomes +Z in the game).
import bpy, sys, math
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True); OUT=sys.argv[-1]; mats={}; PI=math.pi
C=dict(white='F4F1E8',black='16161C',gray='7C858F',dgray='3A4048',silver='B9C2CB',red='D8342B',orange='F2812A',yellow='F7C325',gold='FFC21A',green='3FA648',lime='9BD23C',dgreen='1F6B45',teal='1FA3A0',blue='2B6FD6',navy='22356F',sky='7CC8F0',ice='CFEFFA',purple='7A3FB8',violet='B384E8',pink='F58FB4',hot='E63F86',brown='7A4A2A',tan='D9B27A',wood='A86E3C',
 s1='F6C9A0',s2='8A5434',s3='E3A876',s4='FAD9BC',s5='B9774A',cheek='F2938A',gYellow='FFE24A',gRed='FF4A30',gCyan='5CF2FF',gLime='B8FF4A',gOrange='FF8A1E',gPurple='D07BFF',trim='E04A3A',blonde='F8DF8A',dblonde='C99A3C',choco='4B2A17',cocoa='8B5A34',dcocoa='5E3A20',hairb='5A3419',satin='C08A55',s6='E4B28A',lbrown='9C6A3E',dlbrown='80522E',denim='2F6FD0',ddenim='1F4C9C',basalt='2E262C',ash='54464C')
def mat(n):
    if n not in mats:
        m=mats[n]=bpy.data.materials.new(n); m.use_nodes=True; h=C[n]; c=[int(h[i:i+2],16)/255 for i in(0,2,4)]; c=[x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c]
        b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(*c,1)
    return mats[n]
act=lambda:bpy.context.object
def sel(o): bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
def apply(o): sel(o); bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
def fin(o,m,ang=.7):
    o.data.materials.clear(); o.data.materials.append(mat(m))
    for p in o.data.polygons: p.use_smooth=True
    sel(o); e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=ang; bpy.ops.object.modifier_apply(modifier='e'); return o
def box(sx,sy,sz,loc,m,bev=.05,rot=(0,0,0),seg=2):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,0)); o=act(); o.scale=(sx,sy,sz); apply(o)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=min(bev,min(sx,sy,sz)*.49); b.segments=seg; bpy.ops.object.modifier_apply(modifier='b')
    o.rotation_euler=rot; o.location=loc; apply(o); return fin(o,m)
def cyl(r,h,loc,m,r2=None,rot=(0,0,0),v=14,bev=0):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r if r2 is None else r2,depth=h,location=loc,rotation=rot); o=act(); apply(o)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=1; b.limit_method='ANGLE'; bpy.ops.object.modifier_apply(modifier='b')
    return fin(o,m)
def ball(r,loc,m,sc=(1,1,1),rot=(0,0,0),s=12):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=s,ring_count=max(6,s*2//3),radius=r,location=(0,0,0)); o=act(); o.scale=sc; apply(o); o.rotation_euler=rot; o.location=loc; apply(o); return fin(o,m,3)
def tor(R,r,loc,m,rot=(0,0,0),a=18,b=6): bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=a,minor_segments=b,location=loc,rotation=rot); o=act(); apply(o); return fin(o,m,3)
def rod(a,b,r,m,r2=None,v=10):
    a,b=Vector(a),Vector(b); d=b-a; o=cyl(r,d.length,(0,0,0),m,r2,v=v); o.rotation_mode='QUATERNION'; o.rotation_quaternion=Vector((0,0,1)).rotation_difference(d); o.location=(a+b)/2; apply(o); return o
def stud(x,y,z,m,r=.13,h=.09): return cyl(r,h,(x,y,z+h/2),m,v=12)
# a studded toy brick: footprint sx,sy, base centre at loc
def brick(sx,sy,sz,loc,m,nx=2,ny=2,r=None,bev=.03):
    x,y,z=loc; r=r or min(sx/nx,sy/ny)*.3; o=[box(sx,sy,sz,(x,y,z+sz/2),m,bev,seg=1)]
    return o+[stud(x+(i-(nx-1)/2)*sx/nx,y+(j-(ny-1)/2)*sy/ny,z+sz,m,r,r*.6) for i in range(nx) for j in range(ny)]
def join(n,obs,org=(0,0,0)):
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active=obs[0]
    if len(obs)>1: bpy.ops.object.join()
    o=act(); o.name=n; bpy.context.scene.cursor.location=org; bpy.ops.object.origin_set(type='ORIGIN_CURSOR'); return o

# ---------- the six babies (2.3 units tall)
def baby(i,skin,suit,extra):
    k=f'baby{i}'
    for s,n in((-1,'legR'),(1,'legL')): join(f'{k}_{n}',[cyl(.2,.34,(s*.25,0,.33),skin),box(.38,.56,.24,(s*.25,-.08,.12),extra.get('shoe',suit),.1),box(.3,.1,.1,(s*.25,-.33,.14),'white',.04)]+([cyl(.235,.26,(s*.25,0,.4),extra['leg']),tor(.225,.035,(s*.25,0,.28),'sky')] if 'leg' in extra else []),(s*.25,0,.52))
    b=[box(1.02,.84,.5,(0,0,.68),'white',.2,seg=3),tor(.36,.05,(0,0,.93),'white'),box(.92,.7,.5,(0,0,1.1),suit,.16,seg=3),box(.2,.06,.12,(.33,-.42,.78),'gold',.03),box(.2,.06,.12,(-.33,-.42,.78),'gold',.03)]
    b+=[stud(x,-.35,1.18,'gold',.055,.001) for x in(0,)]; b+=[cyl(.07,.05,(0,-.36,z),'gold',rot=(PI/2,0,0),v=10) for z in(1.05,1.22)]
    b+=extra.get('body',[]); slv=suit if extra.get('sleeve') else skin
    join(f'{k}_body',b,(0,0,.6))
    for s,n in((-1,'armR'),(1,'armL')): join(f'{k}_{n}',([cyl(.165,.07,(s*.54,0,.92),'white')] if extra.get('sleeve') else [])+[ball(.19,(s*.52,0,1.22),suit),cyl(.15,.36,(s*.54,0,1.04),slv),ball(.18,(s*.54,0,.82),skin,(1,1,.95)),ball(.075,(s*.42,-.1,.84),skin)],(s*.5,0,1.24))
    h=[box(1.34,1.16,1.06,(0,0,1.92),skin,.32,seg=4)]
    for s in(-1,1):
        h+=[ball(.15,(s*.68,0,1.88),skin),ball(.17,(s*.31,-.53,1.96),'white',(1,.5,1.2)),ball(.115,(s*.29,-.59,1.95),'black',(1,.5,1.2)),ball(.04,(s*.25,-.65,2.02),'white',s=8),ball(.12,(s*.46,-.5,1.72),'cheek',(1,.45,.7)),box(.26,.07,.07,(s*.32,-.57,2.24),extra['brow'],.02,(0,s*.35,0))]
    h.append(ball(.075,(0,-.61,1.82),skin)); h+=extra['head']; join(f'{k}_head',h,(0,0,1.42))
def smile(): return [box(.34,.05,.13,(0,-.57,1.64),'black',.05),box(.09,.05,.06,(-.04,-.59,1.68),'white',.01)]
def paci(c): return [box(.36,.08,.2,(0,-.6,1.64),c,.06),tor(.1,.03,(0,-.68,1.61),'white',(PI/2,0,0),12)]
bk=brick

hair=[ball(.24,(x,y,z),'black',s=10) for x,y,z in((-.42,-.1,2.45),(0,-.2,2.52),(.42,-.1,2.45),(-.3,.3,2.48),(.3,.3,2.48),(-.6,.3,2.2),(.6,.3,2.2),(0,.55,2.2),(-.35,.55,1.95),(.35,.55,1.95))]
def tuxedo(suit,lapel):
    t=[box(.4,.06,.46,(0,-.355,1.1),'white',.03)]+[box(.13,.07,.44,(s*.2,-.375,1.13),lapel,.03,(0,s*.32,0)) for s in(-1,1)]+[box(.17,.09,.15,(s*.11,-.42,1.28),'black',.04,(0,s*.25,0)) for s in(-1,1)]+[ball(.05,(0,-.45,1.28),'black',s=8)]
    return t+[cyl(.03,.03,(0,-.395,z),'black',rot=(PI/2,0,0),v=8) for z in(1.13,1.0)]+[box(.13,.04,.09,(.34,-.37,1.2),'white',.02,(0,.2,0))]+[box(.36,.08,.55,(s*.22,.42,.82),suit,.05,(.18,0,0)) for s in(-1,1)]
# a brown tuxedo: white shirt, satin lapels, bow tie, pocket square and tails
keep=hair
hair=bk(.9,.95,.16,(0,.05,2.4),'hairb',3,3)+bk(.34,.95,.22,(0,.05,2.56),'hairb',1,3)+bk(.3,.6,.2,(0,.05,2.84),'brown',1,2)+[box(1.38,.3,.7,(0,.5,2.05),'hairb',.1)]
baby(0,'s1','cocoa',dict(brow='hairb',body=tuxedo('cocoa','dcocoa'),sleeve=1,head=hair+smile()))
hair=keep
baby(1,'s2','choco',dict(brow='black',body=tuxedo('choco','satin'),sleeve=1,head=hair+smile()))
hair=bk(1.2,1.05,.18,(0,.06,2.4),'yellow',3,3)+[box(1.38,.3,.8,(0,.48,2.0),'yellow',.1)]
for s in(-1,1): hair+=[cyl(.14,.12,(s*.74,.15,2.3),'hot',rot=(0,PI/2,0)),ball(.27,(s*.98,.15,2.32),'yellow',(1,.9,1.1)),ball(.17,(s*1.12,.15,2.02),'yellow')]
hair+=[box(1.36,.1,.1,(0,-.56,2.46),'dgray',.03)]+[cyl(.17,.12,(s*.24,-.6,2.48),'gCyan',rot=(PI/2,0,0)) for s in(-1,1)]+[tor(.18,.04,(s*.24,-.64,2.48),'dgray',(PI/2,0,0)) for s in(-1,1)]
baby(2,'s4','blue',dict(brow='yellow',head=hair+paci('hot')))
hair=bk(1.1,1,.2,(0,.05,2.4),'blonde',3,3)+[box(1.4,.32,.95,(0,.48,1.95),'blonde',.12)]+[box(.2,.5,.8,(s*.68,.28,1.98),'blonde',.08) for s in(-1,1)]+[tor(.36,.06,(0,-.05,2.68),'teal')]+[cyl(.09,.3,(math.cos(a)*.36,math.sin(a)*.36-.05,2.85),'teal',.01,v=6) for a in[j*PI/3 for j in range(6)]]+[ball(.07,(0,-.43,2.7),'gCyan')]
baby(3,'s3','teal',dict(brow='dblonde',head=hair+paci('teal')))
hair=[box(1.42,1.24,.5,(0,.02,2.3),'brown',.2,seg=3),box(1.3,.24,.8,(0,.52,2.0),'brown',.1),box(.2,.3,.55,(-.66,0,1.9),'brown',.08),box(.2,.3,.55,(.66,0,1.9),'brown',.08),box(1.44,.1,.12,(0,-.58,2.36),'black',.03),stud(0,0,2.54,'brown',.2,.1)]+[cyl(.19,.12,(s*.26,-.62,2.38),'sky',rot=(PI/2,0,0)) for s in(-1,1)]+[tor(.2,.045,(s*.26,-.66,2.38),'gold',(PI/2,0,0)) for s in(-1,1)]
baby(4,'s5','red',dict(brow='black',head=hair+smile()))
# John: light brown tufty hair, blue overalls over a white shirt, the diaper just peeking out on top
hair=bk(1.16,1.0,.18,(0,.05,2.4),'lbrown',3,3)+[box(1.4,.32,.72,(0,.47,2.06),'lbrown',.12)]+[box(.16,.5,.42,(s*.68,.24,2.16),'lbrown',.07) for s in(-1,1)]
hair+=[box(.34,.2,.24,(x,-.55,z),c,.07,(0,a,0)) for x,z,a,c in((-.42,2.42,.35,'lbrown'),(-.1,2.45,.2,'dlbrown'),(.24,2.44,-.15,'lbrown'),(.5,2.4,-.4,'dlbrown'))]+[box(.3,.55,.22,(x,.02,2.66),c,.08,(0,a,0)) for x,a,c in((-.25,-.35,'lbrown'),(.06,0,'dlbrown'),(.34,.35,'lbrown'))]
ov=[box(1.08,.9,.44,(0,0,.66),'denim',.18,seg=3),box(.6,.08,.48,(0,-.36,1.06),'denim',.04),box(.34,.05,.22,(0,-.41,1.04),'ddenim',.03),box(.3,.05,.04,(0,-.435,1.13),'sky',.01),box(.62,.08,.3,(0,.36,.98),'denim',.04)]
ov+=[box(.13,.07,.34,(s*.25,-.35,1.22),'ddenim',.025) for s in(-1,1)]+[box(.13,.74,.07,(s*.25,0,1.345),'ddenim',.025) for s in(-1,1)]+[box(.13,.07,.44,(s*.2,.36,1.17),'ddenim',.025,(0,s*.22,0)) for s in(-1,1)]+[cyl(.07,.05,(s*.25,-.41,1.22),'gold',rot=(PI/2,0,0),v=12) for s in(-1,1)]+[box(.24,.05,.18,(s*.3,-.45,.7),'ddenim',.03) for s in(-1,1)]
baby(5,'s6','white',dict(brow='dlbrown',leg='denim',shoe='red',sleeve=1,body=ov,head=hair+smile()))

# ---------- weapons: grip at origin, pointing -Y. 'trim' turns gold and glows at full upgrade
fw=(PI/2,0,0)
def stick(x=0,z=0,y0=.3,y1=-.4): return [cyl(.1,y0-y1,(x,(y0+y1)/2,z),'red',rot=fw,v=12),cyl(.105,.07,(x,y0-.12,z),'trim',rot=fw,v=12),cyl(.105,.07,(x,y1+.12,z),'trim',rot=fw,v=12),rod((x,y1,z),(x+.03,y1-.18,z+.06),.022,'white',v=6),ball(.05,(x+.03,y1-.2,z+.07),'gOrange',s=8)]
join('dynamite_all',stick(-.11,0)+stick(.11,0)+stick(0,.18)+[box(.5,.12,.44,(0,-.05,.07),'dgray',.05)])
join('stick_all',stick())
# diaper launcher: a changing-table cannon with a hopper of clean ones and a not-so-clean one loaded
def nappy(x,y,z,k=1,c='white'): return [box(.5*k,.3*k,.13*k,(x,y,z),c,.05*k,seg=3),box(.24*k,.3*k,.15*k,(x,y,z-.01*k),'sky',.04*k)]
m=[cyl(.25,1.3,(0,-.2,.2),'white',rot=fw,v=18,bev=.02)]+[cyl(.262,.12,(0,y,.2),c,rot=fw,v=18) for y,c in((-.45,'sky'),(-.15,'pink'),(.15,'sky'))]+[cyl(.31,.14,(0,.48,.2),'trim',rot=fw,v=18),cyl(.27,.3,(0,-.95,.2),'white',.37,rot=(PI/2,0,0),v=18),tor(.37,.05,(0,-1.1,.2),'trim',fw),cyl(.3,.05,(0,-1.07,.2),'dgray',rot=fw,v=18)]
m+=[ball(.25,(0,-1.1,.2),'white',(1,.75,.9)),ball(.09,(.06,-1.28,.24),'gLime',(1,.5,1),s=8),box(.12,.18,.28,(0,.08,-.1),'dgray',.03),box(.62,.42,.08,(0,.12,.48),'trim',.03)]+[q for i in range(3) for q in nappy(0,.12,.58+.13*i)]
join('missiles_all',m)
# the thing it fires: a rolled-up diaper, tabs flapping, trailing a green pong
join('missile_all',[ball(.23,(0,0,0),'white',(1.05,1.15,.85)),box(.5,.26,.2,(0,.08,.03),'white',.08,seg=3),tor(.2,.045,(0,.02,0),'sky',fw),box(.17,.2,.05,(.27,-.02,.09),'trim',.02,(0,.5,0)),box(.17,.2,.05,(-.27,-.02,.09),'trim',.02,(0,-.5,0)),ball(.1,(0,-.22,.03),'gLime',(1.2,.5,.9),s=8),ball(.08,(.05,.3,.02),'gLime',s=8),ball(.05,(-.06,.4,.05),'gLime',s=8)])
m=[box(.36,.62,.34,(0,.05,.14),'lime',.12,seg=3),ball(.27,(0,.42,.26),'pink',(1,1,.75)),cyl(.09,.2,(0,.68,.26),'pink',.13,rot=(-PI/2,0,0)),cyl(.08,.5,(0,-.45,.16),'trim',rot=fw),cyl(.34,.42,(0,-.82,.16),'trim',.09,rot=(-PI/2,0,0),v=18),cyl(.27,.04,(0,-1.03,.16),'gLime',rot=fw,v=18),box(.12,.18,.28,(0,.1,-.14),'dgray',.03),cyl(.11,.36,(.26,.05,.2),'gLime'),cyl(.12,.06,(.26,.05,.4),'gray'),cyl(.12,.06,(.26,.05,.0),'gray'),stud(-.08,-.1,.31,'lime',.07,.06),stud(.08,-.1,.31,'lime',.07,.06)]
join('fart_all',m)
m=[box(.36,.8,.36,(0,.05,.18),'blue',.07),box(.42,.2,.42,(0,.35,.18),'trim',.06),cyl(.1,.7,(0,-.6,.18),'silver',rot=fw),cyl(.15,.12,(0,-.98,.18),'trim',rot=fw),cyl(.09,.06,(0,-1.04,.18),'gCyan',rot=fw),box(.12,.18,.3,(0,.12,-.1),'dgray',.03)]+[tor(.17,.035,(0,-.42-.17*i,.18),'gCyan',fw) for i in range(3)]+[stud(x,y,.36,'blue',.07,.06) for x in(-.09,.09) for y in(.1,-.15)]
join('laser_all',m)
m=[cyl(.055,.3,(0,.05,0),'navy',rot=fw),box(.36,.08,.1,(0,-.12,0),'trim',.03),ball(.075,(0,.22,0),'trim',s=8),box(.15,.5,.05,(0,-.4,0),'silver',.02),box(.106,.106,.05,(0,-.65,0),'silver',.01,(0,0,PI/4))]
join('dagger_all',m)
# machine gun: six barrels, a big drum and a carry handle
m=[box(.4,.7,.36,(0,.12,.18),'orange',.08),box(.46,.14,.42,(0,-.2,.18),'trim',.05),cyl(.27,.3,(0,.08,-.12),'navy',rot=(0,PI/2,0),v=18,bev=.03),cyl(.12,.34,(0,.08,-.12),'trim',rot=(0,PI/2,0)),box(.12,.18,.28,(0,.4,-.08),'dgray',.03),box(.26,.3,.24,(0,.58,.16),'navy',.06)]
m+=[cyl(.05,.95,(math.cos(a)*.13,-.7,.18+math.sin(a)*.13),'silver',rot=fw,v=8) for a in[j*PI/3 for j in range(6)]]+[cyl(.21,.08,(0,-.55,.18),'trim',rot=fw,v=16),cyl(.21,.1,(0,-1.08,.18),'trim',rot=fw,v=16)]+[box(.08,.34,.07,(0,.08,.54),'dgray',.02)]+[box(.08,.07,.16,(0,y,.45),'dgray',.02) for y in(-.06,.22)]+[stud(x,.38,.36,'orange',.07,.06) for x in(-.09,.09)]
join('gun_all',m); join('bullet_all',[cyl(.05,.34,(0,0,0),'gYellow',rot=fw,v=8),cyl(.05,.16,(0,-.24,0),'trim',.01,rot=fw,v=8)])
join('rattle_all',[cyl(.05,.5,(0,-.1,0),'sky',rot=fw),tor(.1,.04,(0,.2,0),'sky',(0,PI/2,0)),ball(.24,(0,-.5,0),'pink'),tor(.24,.04,(0,-.5,0),'white',fw)])

# ---------- the Bucketeers: wind-up soldiers with upside-down sand pails for heads
def pail(z,R,h,c,rim,eye,k=1): # upside-down bucket, wide rim at the bottom, carry handle on top
    o=[cyl(R,h,(0,0,z+h/2),c,R*.74,v=18),tor(R,.06*k,(0,0,z+.04),rim),cyl(R*.8,.05*k,(0,0,z+h),rim,v=18),stud(0,0,z+h,rim,R*.3,.1*k),cyl(R*.97,.2*k,(0,0,z+h*.28),'black',R*.92,v=18)]
    o+=[cyl(.15*k,.12*k,(0,-R*.92,z+h*.42),'black',rot=fw),cyl(.11*k,.14*k,(0,-R*.95,z+h*.42),eye,rot=fw)]
    bpy.ops.mesh.primitive_torus_add(major_radius=R*.95,minor_radius=.035*k,major_segments=16,minor_segments=6,location=(0,.03,z+h*.5),rotation=(PI/2+.9,0,0)); t=act(); apply(t); o.append(fin(t,'silver',3)); return o
def trooper(k,suit,c,rim,eye,s=1,fat=1,arms=None,back=None):
    P=lambda v:tuple(x*s for x in v)
    for d,n in((-1,'legR'),(1,'legL')): join(f'{k}_{n}',[box(.26*s,.28*s,.42*s,P((d*.22*fat,0,.32)),'dgray',.05),box(.34*s,.5*s,.2*s,P((d*.22*fat,-.07,.1)),suit,.06)],P((d*.22*fat,0,.5)))
    b=[cyl(.42*s*fat,.72*s,P((0,0,.86)),suit,.36*s*fat,v=14,bev=.04),tor(.42*s*fat,.05*s,P((0,0,.56)),rim),box(.3*s,.1*s,.24*s,P((0,-.38*fat,.95)),rim,.03),cyl(.05*s,.1*s,P((0,-.44*fat,.95)),eye,rot=fw,v=10)]
    b+=[cyl(.05*s,.2*s,P((0,.46*fat,.9)),'silver',rot=fw,v=8),box(.36*s,.05*s,.16*s,P((-.12,.56*fat,.9)),'gold',.03),box(.16*s,.05*s,.16*s,P((.16,.56*fat,.9)),'gold',.03)]
    if back: b+=back
    join(f'{k}_body',b,P((0,0,.6))); join(f'{k}_head',pail(1.24*s,.46*s,.78*s,c,rim,eye,s),P((0,0,1.24)))
    for d,n in((-1,'armR'),(1,'armL')):
        a=[ball(.15*s,P((d*.46*fat,0,1.12)),rim),cyl(.09*s,.36*s,P((d*.48*fat,0,.93)),'dgray',v=10),ball(.12*s,P((d*.48*fat,0,.72)),suit)]
        if arms and arms.get(n): a+=arms[n](d*.48*fat*s,.72*s)
        join(f'{k}_{n}',a,P((d*.46*fat,0,1.12)))
# hand items are built pointing down the arm, so a raised arm aims them forward
def squirt(c,g,l=.5): return lambda x,z:[box(.2,.22,.26,(x,0,z-.12),c,.05),cyl(.07,l,(x,0,z-.25-l/2),'silver',v=10),cyl(.1,.08,(x,0,z-.25-l),g,v=10)]
def shovel(k=1): return lambda x,z:[cyl(.05*k,1.0*k,(x,0,z-.35*k),'wood',v=8),box(.42*k,.08*k,.5*k,(x,0,z-1.05*k),'silver',.05),box(.3*k,.08*k,.08*k,(x,0,z+.15*k),'wood',.03)]
def lid(x,z): return [cyl(.75,.12,(x-.2,-.0,z-.2),'yellow',v=20,bev=.03),tor(.72,.06,(x-.2,0,z-.27),'blue'),cyl(.2,.1,(x-.2,0,z-.3),'blue')]
def bomb(x,z): return [ball(.27,(x,0,z-.25),'black'),cyl(.08,.1,(x,0,z-.53),'gray',v=8),ball(.06,(x,0,z-.6),'gOrange',s=8)]

# ---------- bosses
def legs(k,c,c2,x,z,w=1):
    for d,n in((-1,'legR'),(1,'legL')): join(f'{k}_{n}',[cyl(.42*w,z,(d*x,0,z*.55),c2,v=14)]+brick(1.1*w,1.6*w,.6,(d*x,-.2,0),c),(d*x,0,z))
def arm(k,n,d,x,z,c,c2,L,tool): join(f'{k}_{n}',[ball(.55,(d*x,0,z),c),cyl(.3,L,(d*x,0,z-L/2),c2),tor(.32,.08,(d*x,0,z-L*.5),c),ball(.42,(d*x,0,z-L),c)]+tool(d*x,z-L),(d*x,0,z))
# 1 Sergeant Scoop: red pail, giant moustache, shovel
legs('scoop','brown','dgray',.75,1.2)
join('scoop_body',[cyl(1.25,1.9,(0,0,2.1),'brown',1.05,v=18,bev=.1),tor(1.25,.14,(0,0,1.25),'gold'),box(.5,.2,.5,(0,-1.18,1.4),'gold',.06)]+[cyl(.12,.1,(0,-1.18+.04*i,1.9+.35*i),'gold',rot=fw) for i in range(3)]+[box(.5,.12,.12,(.6,-.98,2.6-.17*i),c,.03) for i,c in enumerate(('red','gold','sky'))]+[box(.2,.2,1.0,(0,1.5,2.2),'gold',.05),box(1.2,.16,.5,(0,1.6,2.2),'gold',.08)],(0,0,1.3))
join('scoop_head',pail(3.05,1.25,1.8,'red','white','gYellow',2.4)+[box(.95,.4,.34,(s*.48,-1.28,3.32),'black',.15,(0,s*.25,0)) for s in(-1,1)],(0,0,3.05))
arm('scoop','armR',-1,1.55,2.8,'red','dgray',1.3,shovel(2.4)); arm('scoop','armL',1,1.55,2.8,'red','dgray',1.3,lambda x,z:[cyl(.5,.7,(x,0,z-.4),'orange',.65),tor(.63,.07,(x,0,z-.75),'yellow')])
# 2 Duke Dozer: bulldozer
b=brick(3,4,1.3,(0,.2,1.0),'yellow',3,4)+[box(2.2,.2,.6,(0,2.2,1.7),'black',.05)]
for s in(-1,1):
    b+=[box(.95,4.6,1.5,(s*1.85,.2,.8),'black',.7,seg=4)]+[cyl(.5,1.0,(s*1.87,y,.8),'yellow',rot=(0,PI/2,0)) for y in(-1.2,.2,1.6)]+[box(1.05,.16,.12,(s*1.85,-1.8+.45*i,1.56),'gray',.02) for i in range(10)]+[cyl(.16,1.6,(s*.9,1.8,3),'silver'),cyl(.2,.2,(s*.9,1.8,3.8),'gOrange')]
join('dozer_body',b); join('dozer_head',pail(2.45,1.0,1.4,'orange','black','gRed',2)+[cyl(1.3,.14,(0,0,3.9),'black',v=20),cyl(.75,.8,(0,0,4.3),'black',v=20),tor(.77,.08,(0,0,4.05),'red')],(0,0,2.4))
join('dozer_armR',[box(5,.4,2.0,(0,-2.9,1.1),'silver',.08),box(5.1,.5,.25,(0,-2.95,.2),'gray',.05)]+[box(.35,.45,.45,(-2.1+1.05*i,-3.05,.15),'red',.05) for i in range(5)]+[box(.3,2.2,.3,(s*1.3,-1.9,1.0),'gray',.05) for s in(-1,1)],(0,-1,1))
# 3 Admiral Sprinkle: bathtub captain riding a duck ring
b=[tor(1.7,.62,(0,0,.9),'yellow',a=26,b=10),ball(.72,(0,-2.1,1.9),'yellow'),box(.7,.6,.2,(0,-2.8,1.85),'orange',.08)]+[ball(.12,(s*.32,-2.7,2.15),'black',s=8) for s in(-1,1)]+[cyl(1.35,1.5,(0,0,1.7),'white',1.2,v=20,bev=.08),box(.4,.2,1.2,(0,-1.25,1.9),'blue',.05)]+[cyl(.1,.08,(s*.45,-1.24,z),'gold',rot=fw) for s in(-1,1) for z in(1.6,2.1)]+[box(.9,.4,.16,(s*1.2,0,2.5),'gold',.05) for s in(-1,1)]
join('sprinkle_body',b); join('sprinkle_head',pail(2.55,1.05,1.4,'sky','white','gCyan',2)+[cyl(1.15,.3,(0,0,4.0),'white',1.3,v=20),box(1.6,.9,.12,(0,-.8,3.9),'navy',.04),cyl(.2,.5,(0,0,4.3),'silver')],(0,0,2.5))
join('sprinkle_spin',[cyl(.12,2.6,(0,0,4.65),'silver',rot=(0,PI/2,0)),cyl(.25,.3,(0,0,4.65),'red')]+[cyl(.22,.4,(s*1.35,0,4.65),'gCyan',rot=(0,PI/2,0)) for s in(-1,1)],(0,0,4.6))
for d,n in((-1,'armR'),(1,'armL')): arm('sprinkle',n,d,1.5,2.4,'white','sky',.9,lambda x,z:[cyl(.3,.7,(x,0,z-.4),'silver',.42),cyl(.34,.1,(x,0,z-.76),'gCyan')])
# 4 Nip and Tuck: frosty twins
for k,c,c2,e in(('nip','ice','blue','gCyan'),('tuck','white','purple','gPurple')):
    legs(k,c2,'silver',.6,.9,.85)
    join(k+'_body',[ball(1.15,(0,0,1.8),c,(1,.95,.95),s=16),tor(1.0,.16,(0,0,2.55),c2),box(.4,.2,1.0,(.5,-.95,2.1),c2,.06,(0,.2,0))]+[cyl(.12,.1,(0,-1.1,1.5+.35*i),c2,rot=fw) for i in range(3)],(0,0,1))
    join(k+'_head',pail(2.7,.95,1.3,c2,c,e,1.9)+[cyl(.16,.6,(math.cos(a)*.95,math.sin(a)*.95,2.5),'ice',.01,(PI,0,0),v=7) for a in[j*PI/5 for j in range(10)]]+brick(1.1,1.1,.3,(0,0,4.0),'white'),(0,0,2.7))
    for d,n in((-1,'armR'),(1,'armL')): arm(k,n,d,1.25,2.3,c2,c,.9,lambda x,z:[cyl(.36,1.1,(x,0,z-.6),'ice',.03,(PI,0,0),v=8)])
# 5 Chief Kiln: walking oven with crane claws
legs('kiln','dgray','black',1.0,1.3,1.2)
b=brick(3.4,2.6,2.6,(0,0,1.3),'red',4,3)+[box(2.2,.3,1.4,(0,-1.3,2.4),'black',.1),box(1.9,.3,1.05,(0,-1.36,2.4),'gOrange',.08)]+[box(.14,.2,1.2,(-.75+.5*i,-1.5,2.4),'dgray',.03) for i in range(4)]+[cyl(.4,1.6,(s*1.1,.8,4.6),'dgray') for s in(-1,1)]+[cyl(.42,.15,(s*1.1,.8,5.4),'gRed') for s in(-1,1)]
join('kiln_body',b,(0,0,1.3)); join('kiln_head',pail(4.05,.95,1.2,'dgray','orange','gOrange',2)+[box(.5,.25,.2,(s*.45,-.85,5.0),'orange',.05,(0,s*.4,0)) for s in(-1,1)],(0,0,4))
claw=lambda x,z:[tor(.4,.1,(x,0,z-.3),'orange',(0,0,0))]+[box(.24,.3,.95,(x+s*.38,0,z-.75),'silver',.06,(0,-s*.25,0)) for s in(-1,1)]+[box(.3,.24,.95,(x,.38,z-.75),'silver',.06)]
for d,n in((-1,'armR'),(1,'armL')): arm('kiln',n,d,2.1,3.3,'orange','dgray',1.6,claw)
# 6 Baron Von Bucket
legs('baron','gold','black',.95,1.5,1.15)
b=[cyl(1.7,2.4,(0,0,2.7),'purple',1.35,v=20,bev=.1),tor(1.7,.18,(0,0,1.6),'gold'),box(.7,.25,.7,(0,-1.6,1.9),'gold',.08),cyl(.45,.2,(0,-1.45,3.0),'gPurple',rot=fw),tor(.47,.09,(0,-1.5,3.0),'gold',fw),tor(1.35,.3,(0,0,3.85),'white')]+[box(3.4,.18,3.6,(0,1.75,2.2),'hot',.08,(.18,0,0)),box(3.4,.14,.3,(0,2.06,.5),'gold',.05,(.18,0,0))]
join('baron_body',b,(0,0,1.6)); h=pail(4.05,1.4,2.0,'black','gold','gPurple',2.8)+[cyl(1.05,.4,(0,0,6.15),'gold',1.15,v=20)]+[cyl(.22,.7,(math.cos(a)*1.0,math.sin(a)*1.0,6.65),'gold',.02,v=6) for a in[j*PI/4 for j in range(8)]]+[ball(.15,(math.cos(a)*1.13,math.sin(a)*1.13,6.2),'gRed',s=8) for a in[j*PI/4 for j in range(8)]]+[box(.9,.2,.16,(s*.45,-1.5,4.4),'white',.06,(0,-s*.45,0)) for s in(-1,1)]
join('baron_head',h,(0,0,4.05))
arm('baron','armR',-1,2.0,3.5,'gold','black',1.4,lambda x,z:[cyl(.55,1.3,(x,0,z-.7),'purple',.7),tor(.68,.12,(x,0,z-1.35),'gold'),cyl(.5,.1,(x,0,z-1.36),'gPurple')])
arm('baron','armL',1,2.0,3.5,'gold','black',1.4,shovel(2.2))

# 7 King Cinderpail: a walking volcano. Basalt bricks, lava seams, a crown of flames, a lava cannon and a hammer
legs('king','basalt','ash',1.15,1.7,1.35)
b=brick(4.0,3.0,1.2,(0,0,1.6),'basalt',4,3)+[box(3.7,2.7,.22,(0,0,2.9),'gOrange',.05)]+brick(4.5,3.3,1.2,(0,0,3.0),'ash',4,3)+[box(4.1,3.0,.22,(0,0,4.3),'gRed',.05)]+[box(4.7,3.4,.6,(0,0,4.7),'basalt',.1)]
b+=[box(1.5,.25,1.1,(0,-1.65,3.6),'basalt',.1),cyl(.42,.25,(0,-1.8,3.6),'gYellow',rot=fw),tor(.46,.1,(0,-1.86,3.6),'gold',fw)]+[box(.16,.12,1.0,(s*1.45,-1.64,3.55),'gOrange',.03,(0,s*.35,0)) for s in(-1,1)]+[box(.16,.12,.9,(s*1.1,-1.5,2.2),'gRed',.03,(0,-s*.4,0)) for s in(-1,1)]
for s in(-1,1): b+=[cyl(.95,1.1,(s*2.2,.2,5.3),'basalt',.5,v=12),cyl(.42,.14,(s*2.2,.2,5.88),'gOrange',v=12)]+[cyl(.12,.5,(s*2.2+math.cos(a)*.2,.2+math.sin(a)*.2,6.1),'gYellow',.01,v=6) for a in(0,2.1,4.2)]
b+=[box(4.0,.2,3.8,(0,1.95,2.9),'red',.08,(.16,0,0)),box(4.0,.16,.35,(0,2.26,1.1),'gOrange',.05,(.16,0,0))]
join('king_body',b,(0,0,1.7))
h=pail(5.0,1.5,2.1,'basalt','gOrange','gYellow',3)+[tor(1.24,.1,(0,0,5.95),'gRed'),cyl(1.2,.4,(0,0,7.25),'gold',1.3,v=20),cyl(1.0,.1,(0,0,7.47),'gOrange',v=20)]
h+=[cyl(.27,1.0+.35*(j%2),(math.cos(j*PI/4)*1.05,math.sin(j*PI/4)*1.05,7.9+.17*(j%2)),('gOrange','gYellow')[j%2],.01,v=6) for j in range(8)]+[cyl(.45,1.5,(0,0,8.1),'gRed',.01,v=8)]
h+=[box(1.0,.25,.22,(s*.5,-1.55,6.75),'gold',.06,(0,s*.45,0)) for s in(-1,1)]+[box(.24,.2,.3,(-.75+.3*i,-1.5,5.3),'white',.04) for i in range(6)]
join('king_head',h,(0,0,5.0))
arm('king','armR',-1,2.75,4.7,'ash','basalt',1.7,lambda x,z:[cyl(.62,1.6,(x,0,z-.8),'basalt',.8),tor(.66,.1,(x,0,z-.5),'gOrange'),tor(.8,.14,(x,0,z-1.6),'gold'),cyl(.62,.1,(x,0,z-1.62),'gYellow')])
arm('king','armL',1,2.75,4.7,'ash','basalt',1.7,lambda x,z:[cyl(.14,2.4,(x,0,z-.7),'gold',v=10),box(1.5,2.1,1.2,(x,0,z-2.1),'basalt',.1),box(1.56,.3,1.26,(x,-.55,z-2.1),'gOrange',.04),box(1.56,.3,1.26,(x,.55,z-2.1),'gOrange',.04)])

# ---------- the seven worlds' own enemies. About 2.2 tall, the big ones 3.6. Front is -Y
def eyes(y,z,dx=.2,r=.13,e='white',brow='black'):
    o=[]
    for s in(-1,1): o+=[ball(r,(s*dx,y,z),e,s=10),ball(r*.55,(s*dx*.92,y-r*.72,z),'black',s=8)]+([box(r*2.3,.07,.08,(s*dx,y-r*.5,z+r*1.15),brow,.02,(0,s*-.4,0))] if brow else [])
    return o
def lg(k,c,c2,x=.22,z=.5,w=.26):
    for d,n in((-1,'legR'),(1,'legL')): join(f'{k}_{n}',[box(w,w,z*.85,(d*x,0,z*.6),c,.04),box(w*1.25,w*1.8,z*.38,(d*x,-w*.25,z*.19),c2,.05)],(d*x,0,z))
def am(k,x,z,c,c2,L=.4,R=None,Lt=None,r=.12):
    for d,n,t in((-1,'armR',R),(1,'armL',Lt)): join(f'{k}_{n}',[ball(r*1.25,(d*x,0,z),c,s=10),cyl(r*.75,L,(d*x,0,z-L/2),c2,v=10),ball(r,(d*x,0,z-L),c,s=10)]+(t(d*x,z-L) if t else []),(d*x,0,z))
gunny=lambda c,g,l=.4,r=.09:lambda x,z:[cyl(r*1.5,.24,(x,0,z-.12),c,v=12),cyl(r,l,(x,0,z-.2-l/2),c,v=12),cyl(r*1.35,.08,(x,0,z-.2-l),g,v=12)]
def wings(k,x,z,w,l,c,y=.1,t=.06):
    for d,n in((-1,'wingR'),(1,'wingL')): join(f'{k}_{n}',[box(w,l,t,(d*(x+w/2),y,z),c,.03),stud(d*(x+w*.35),y,z+t/2,c,.09,.06),stud(d*(x+w*.7),y,z+t/2,c,.09,.06)],(d*x,y,z))
# 1 grass: sprout, ladybug, snail, bee, old stump
lg('sprout','dgreen','brown'); am('sprout',.44,1.1,'green','lime',.36,gunny('brown','gYellow'))
join('sprout_body',[cyl(.32,.66,(0,0,.86),'wood',.46,v=14),tor(.46,.07,(0,0,1.18),'orange'),cyl(.42,.06,(0,0,1.2),'brown')],(0,0,.6))
join('sprout_head',[ball(.42,(0,0,1.62),'lime',(1,.95,1))]+eyes(-.36,1.68)+[box(.24,.05,.06,(0,-.41,1.45),'black',.02),cyl(.05,.3,(0,0,2.12),'green',v=8)]+[ball(.15,(math.cos(a)*.22,math.sin(a)*.22,2.3),'hot',(1,1,.5),s=8) for a in[j*PI/3 for j in range(6)]]+[ball(.13,(0,0,2.34),'gYellow',s=8)],(0,0,1.25))
lg('beetle','black','black',.36,.38,.16)
join('beetle_body',[ball(.72,(0,.12,.72),'red',(.95,1.15,.8),s=16),box(.05,1.5,.05,(0,.12,1.3),'black',.01)]+[ball(.15,(s*x,y,z),'black',(1,1,.5),s=8) for s in(-1,1) for x,y,z in((.35,-.25,1.17),(.42,.4,1.1),(.62,.05,.95))]+[box(.5,.1,.1,(s*.75,y,.35),'black',.03,(0,s*.5,0)) for s in(-1,1) for y in(-.25,.2,.6)],(0,0,.5))
join('beetle_head',[ball(.36,(0,-.75,.75),'black')]+eyes(-1.02,.85,.17,.13,brow=None)+[rod((s*.12,-.8,1.05),(s*.3,-1.0,1.45),.03,'black',v=6) for s in(-1,1)]+[ball(.08,(s*.3,-1.0,1.48),'gRed',s=8) for s in(-1,1)]+[cyl(.07,.35,(s*.17,-1.15,.58),'white',.01,rot=(PI/2,0,0),v=8) for s in(-1,1)],(0,-.5,.75))
join('snail_body',[box(.75,1.5,.36,(0,.05,.2),'tan',.15,seg=3),cyl(.68,.6,(0,.3,.95),'brown',rot=(0,PI/2,0),v=20,bev=.08),cyl(.48,.68,(0,.3,.95),'orange',rot=(0,PI/2,0),v=18),cyl(.26,.76,(0,.3,.95),'brown',rot=(0,PI/2,0),v=14),cyl(.12,.82,(0,.3,.95),'gYellow',rot=(0,PI/2,0),v=10)],(0,0,.2))
join('snail_head',[cyl(.24,.9,(0,-.6,.75),'tan',v=12),ball(.32,(0,-.62,1.25),'tan')]+eyes(-.75,1.72,.18,.14)+[cyl(.045,.4,(s*.17,-.65,1.5),'tan',v=8) for s in(-1,1)]+[box(.26,.05,.05,(0,-.93,1.15),'black',.01)],(0,-.6,.4)); am('snail',.42,.8,'tan','tan',.2,gunny('green','gLime',.25))
join('bee_body',[ball(.5,(0,.1,1.0),'yellow',(.9,1.25,.9),s=16)]+[tor(.45-.03*abs(i),.08,(0,.1+.3*i,1.0),'black',(PI/2,0,0)) for i in(-1,0,1)]+[cyl(.1,.4,(0,.85,1.0),'black',.01,rot=(-PI/2,0,0),v=8)],(0,0,1))
join('bee_head',[ball(.36,(0,-.62,1.12),'black')]+eyes(-.9,1.18,.17,.14,'gRed',None)+[rod((s*.12,-.65,1.4),(s*.25,-.8,1.7),.025,'black',v=6) for s in(-1,1)]+[ball(.07,(s*.25,-.8,1.72),'yellow',s=8) for s in(-1,1)],(0,-.5,1.1)); wings('bee',.2,1.42,.75,.5,'ice'); am('bee',.3,.7,'black','black',.2,gunny('yellow','gRed',.2))
lg('stump','brown','dgreen',.5,.8,.5); am('stump',1.05,2.1,'brown','wood',.8,lambda x,z:gunny('brown','gLime',.5,.17)(x,z)+[ball(.2,(x+.2,.1,z+.3),'green',s=8)],lambda x,z:[box(.6,.6,.6,(x,0,z-.25),'dgray',.08)],.22)
join('stump_body',[cyl(.95,2.0,(0,0,1.75),'brown',.85,v=12,bev=.05),cyl(.8,.08,(0,0,2.8),'tan',v=16),tor(.5,.05,(0,0,2.84),'wood'),tor(.25,.05,(0,0,2.84),'wood')]+[box(.14,.1,1.2,(math.cos(a)*.92,math.sin(a)*.92,1.7),'wood',.03,(0,0,a+PI/2)) for a in[j*PI/3+.3 for j in range(6)]]+[ball(.3,(s*.7,.2,2.7),'green',(1.2,1,.6)) for s in(-1,1)],(0,0,.8))
join('stump_head',eyes(-.85,2.2,.33,.24,'gYellow','dgreen')+[box(.8,.15,.24,(0,-.9,1.65),'black',.05)]+[box(.14,.1,.14,(x,-.98,1.72),'tan',.02) for x in(-.25,0,.25)]+[cyl(.09,.9,(.2,0,3.2),'brown',v=8),ball(.4,(.2,0,3.75),'green',(1,1,.8)),ball(.12,(.45,-.25,3.8),'red',s=8)],(0,0,2))
# 2 sea: diver, crab, urchin, puffer, shark
lg('diver','navy','orange'); am('diver',.46,1.12,'navy','navy',.36,gunny('yellow','gCyan',.35,.12))
join('diver_body',[cyl(.36,.7,(0,0,.88),'navy',.4,v=14,bev=.04),box(.46,.1,.2,(0,-.36,.9),'yellow',.04)]+[cyl(.16,.62,(s*.18,.42,.98),'yellow',v=12) for s in(-1,1)],(0,0,.6))
join('diver_head',[ball(.5,(0,0,1.68),'gold',s=16),cyl(.33,.14,(0,-.44,1.7),'orange',rot=fw,v=16),cyl(.27,.16,(0,-.46,1.7),'black',rot=fw,v=16),cyl(.13,.1,(.48,0,1.7),'orange',rot=(0,PI/2,0))]+[cyl(.13,.1,(-.48,0,1.7),'orange',rot=(0,PI/2,0)),ball(.08,(-.1,-.55,1.74),'gCyan',s=8),ball(.08,(.1,-.55,1.74),'gCyan',s=8),cyl(.12,.12,(0,0,2.2),'orange')],(0,0,1.25))
lg('crab','red','orange',.5,.4,.18)
join('crab_body',[ball(.75,(0,.05,.72),'red',(1.15,.85,.62),s=16)]+[stud(x,y,1.08,'red',.12,.09) for x in(-.25,.25) for y in(-.1,.25)]+[box(.55,.12,.12,(s*.95,y,.35),'orange',.03,(0,s*.6,0)) for s in(-1,1) for y in(-.2,.15,.45)],(0,0,.5))
join('crab_head',[cyl(.05,.35,(s*.22,-.35,1.25),'red',v=8) for s in(-1,1)]+eyes(-.38,1.48,.22,.15)+[box(.4,.06,.08,(0,-.62,.72),'black',.02)],(0,-.3,1))
pinch=lambda x,z:[ball(.27,(x,0,z-.2),'red',(1,.7,1)),box(.14,.2,.42,(x-.14,0,z-.5),'orange',.04,(0,.25,0)),box(.14,.2,.42,(x+.14,0,z-.5),'orange',.04,(0,-.25,0))]
am('crab',.75,.95,'red','orange',.3,pinch,pinch)
lg('urchin','violet','purple',.28,.45,.2); am('urchin',.7,1.2,'violet','violet',.35,bomb)
join('urchin_body',[ball(.62,(0,0,1.1),'purple',s=16)]+[cyl(.08,.5,(math.cos(a)*math.cos(b)*.78,math.sin(a)*math.cos(b)*.78,1.1+math.sin(b)*.78),'violet',.01,rot=(0,PI/2-b,a),v=6) for b,n in((0,8),(.7,6),(-.7,5)) for a in[j*2*PI/n+b for j in range(n)] if not(math.sin(a)<-.75 and b>-.1)]+[cyl(.08,.5,(0,0,1.9),'violet',.01,v=6)],(0,0,.6))
join('urchin_head',eyes(-.55,1.25,.22,.17,'gYellow','violet')+[box(.36,.08,.12,(0,-.62,.92),'black',.03)],(0,0,1.1))
join('puffer_body',[ball(.68,(0,0,1.0),'yellow',s=16),ball(.6,(0,-.05,.86),'white',(1,1,.9),s=14)]+[cyl(.06,.3,(math.cos(a)*math.cos(b)*.76,math.sin(a)*math.cos(b)*.76,1+math.sin(b)*.76),'orange',.01,rot=(0,PI/2-b,a),v=6) for b,n in((.1,9),(.8,6),(-.6,7)) for a in[j*2*PI/n+b for j in range(n)] if math.sin(a)>-.7]+[box(.08,.45,.5,(0,.85,1.0),'orange',.03)],(0,0,1))
join('puffer_head',eyes(-.56,1.25,.27,.17)+[tor(.13,.06,(0,-.72,.95),'hot',(PI/2,0,0),12)],(0,0,1)); wings('puffer',.6,1.0,.35,.4,'orange')
lg('shark','sky','navy',.5,.8,.5); am('shark',1.1,2.2,'sky','gray',.85,gunny('navy','gCyan',.5,.19),lambda x,z:[cyl(.06,2.4,(x,0,z-.4),'gold',v=8)]+[cyl(.07,.4,(x+i*.22,0,z-1.75),'gold',.01,rot=(PI,0,0),v=6) for i in(-1,0,1)]+[box(.55,.1,.1,(x,0,z-1.5),'gold',.02)],.22)
join('shark_body',[ball(1.0,(0,0,1.75),'gray',(1,.85,1.1),s=16),ball(.85,(0,-.25,1.65),'white',(.9,.85,1.05),s=14),box(.14,.9,.9,(0,.95,2.2),'gray',.05,(.5,0,0)),tor(.95,.12,(0,0,1.15),'gold')],(0,0,.8))
join('shark_head',[ball(.8,(0,-.2,2.9),'gray',(1,1.35,.75),s=16),box(1.0,.9,.18,(0,-.75,2.55),'black',.06),box(.12,.6,.6,(0,.2,3.5),'gray',.04,(-.4,0,0))]+[cyl(.09,.24,(x,-1.13,2.6),'white',.01,rot=(PI,0,0),v=6) for x in(-.4,-.2,0,.2,.4)]+[cyl(.09,.2,(x,-1.08,2.42),'white',.01,v=6) for x in(-.3,-.1,.1,.3)]+eyes(-.95,3.08,.42,.15,'gRed','gray'),(0,0,2.5))
# 3 ice: snowman, penguin, ice knight, narwhal, yeti
lg('snowman','ice','ice',.2,.35,.22); am('snowman',.48,1.12,'brown','brown',.36,gunny('blue','gCyan',.32,.11),r=.09)
join('snowman_body',[ball(.52,(0,0,.72),'white',s=16)]+[ball(.05,(0,-.51,z),'black',s=8) for z in(.62,.82)]+[tor(.33,.09,(0,0,1.18),'red'),box(.16,.1,.45,(.22,-.34,1.0),'red',.03)],(0,0,.4))
join('snowman_head',[ball(.4,(0,0,1.5),'white',s=14),cyl(.07,.4,(0,-.52,1.48),'orange',.01,rot=fw,v=8),cyl(.42,.06,(0,0,1.82),'black',v=18),cyl(.28,.42,(0,0,2.05),'black',v=16),tor(.29,.05,(0,0,1.9),'red')]+eyes(-.34,1.62,.16,.1),(0,0,1.2))
lg('penguin','orange','orange',.22,.25,.2)
join('penguin_body',[ball(.52,(0,0,.85),'navy',(1,.9,1.3),s=16),ball(.43,(0,-.14,.8),'white',(1,.85,1.25),s=14)],(0,0,.4))
join('penguin_head',[ball(.4,(0,-.02,1.65),'navy',s=14),cyl(.12,.34,(0,-.5,1.6),'orange',.02,rot=fw,v=8),tor(.42,.06,(0,0,1.78),'red'),ball(.1,(0,0,2.1),'white',s=8)]+eyes(-.34,1.74,.16,.11),(0,0,1.4)); am('penguin',.5,1.25,'navy','navy',.5,lambda x,z:[cyl(.12,.8,(x,0,z-.35),'ice',.01,rot=(PI,0,0),v=7)],r=.1)
lg('iceguy','sky','blue'); am('iceguy',.55,1.1,'blue','sky',.35,gunny('ice','gCyan',.3))
join('iceguy_body',brick(.8,.6,.7,(0,0,.52),'sky')+[box(.5,.05,.3,(0,-.32,.9),'gCyan',.02)],(0,0,.6)); join('iceguy_head',brick(.85,.8,.75,(0,0,1.3),'ice')+eyes(-.4,1.72,.2,.12,'gCyan','blue')+[box(.4,.05,.07,(0,-.42,1.48),'navy',.02)],(0,0,1.3))
join('narwhal_body',[ball(.55,(0,.2,.75),'blue',(1,1.35,.95),s=16),ball(.46,(0,.05,.62),'ice',(1,1.2,.9),s=14),box(.9,.35,.1,(0,1.0,.85),'blue',.04)],(0,0,.5)); lg('narwhal','blue','blue',.35,.3,.2)
join('narwhal_head',[ball(.42,(0,-.45,1.0),'blue',s=14),cyl(.09,1.3,(0,-1.0,1.55),'gCyan',.01,rot=(PI/2-.55,0,0),v=8)]+eyes(-.8,1.05,.2,.12),(0,-.3,.9)); am('narwhal',.55,.75,'blue','blue',.25)
lg('yeti','white','sky',.5,.75,.55); am('yeti',1.15,2.35,'white','white',1.0,lambda x,z:[ball(.4,(x,0,z-.1),'sky')]+[cyl(.08,.3,(x+i*.17,-.12,z-.45),'navy',.01,rot=(PI,0,0),v=6) for i in(-1,0,1)],lambda x,z:[ball(.4,(x,0,z-.1),'sky')]+[cyl(.08,.3,(x+i*.17,-.12,z-.45),'navy',.01,rot=(PI,0,0),v=6) for i in(-1,0,1)],.3)
join('yeti_body',[ball(1.05,(0,0,1.8),'white',(1.05,.85,1.1),s=16),ball(.7,(0,-.4,1.7),'ice',(1,.75,1),s=14)]+[cyl(.2,.5,(math.cos(a)*.95,math.sin(a)*.75,1.15),'white',.02,rot=(PI,0,0),v=7) for a in[j*PI/4 for j in range(8)]],(0,0,.8))
join('yeti_head',[ball(.7,(0,-.1,2.95),'white',(1.05,.95,.95),s=16),box(.95,.3,.6,(0,-.62,2.88),'sky',.14,seg=3),box(.55,.1,.16,(0,-.78,2.7),'black',.04)]+[cyl(.07,.2,(s*.18,-.84,2.76),'white',.01,v=6) for s in(-1,1)]+eyes(-.75,3.08,.24,.14,'gCyan','navy')+[cyl(.15,.6,(s*.7,0,3.4),'tan',.02,rot=(0,s*.7,0),v=8) for s in(-1,1)],(0,0,2.5))
# 4 air: pinwheel, gull, balloon bomber, storm cloud, blimp
lg('pinwheel','silver','hot'); am('pinwheel',.42,1.05,'hot','white',.34,gunny('sky','gYellow'))
join('pinwheel_body',[cyl(.3,.72,(0,0,.9),'white',.36,v=14),tor(.34,.06,(0,0,.6),'hot'),box(.2,.1,.2,(0,-.33,1.0),'yellow',.04)],(0,0,.6)); join('pinwheel_head',[ball(.36,(0,.05,1.6),'sky',s=14)]+eyes(-.26,1.55,.15,.11),(0,0,1.25))
join('pinwheel_spinz',[box(.62,.05,.28,(math.cos(a)*.36,-.05+.42,1.75+math.sin(a)*.36),c,.03,(0,-a,0)) for a,c in((0,'hot'),(PI/2,'yellow'),(PI,'teal'),(3*PI/2,'orange'))]+[cyl(.1,.12,(0,.38,1.75),'gYellow',rot=fw,v=10)],(0,.37,1.75))
join('gull_body',[ball(.42,(0,.1,1.0),'white',(.9,1.45,.85),s=14),box(.5,.45,.08,(0,.8,1.02),'gray',.03)],(0,0,1)); join('gull_head',[ball(.3,(0,-.55,1.3),'white',s=12),cyl(.11,.45,(0,-.95,1.24),'orange',.02,rot=fw,v=8),box(.5,.42,.08,(0,-.52,1.56),'navy',.03),box(.42,.2,.05,(0,-.8,1.54),'black',.02)]+eyes(-.78,1.38,.14,.09),(0,-.4,1.2)); wings('gull',.3,1.1,1.0,.5,'gray')
join('balloon_body',[ball(.72,(0,0,2.0),'hot',(1,1,1.1),s=18)]+[box(.16,.05,1.2,(math.cos(a)*.7,math.sin(a)*.7,2.0),'yellow',.02,(0,0,a+PI/2)) for a in[j*PI/3 for j in range(6)]]+[cyl(.02,.8,(x,y,1.0),'wood',v=6) for x in(-.28,.28) for y in(-.2,.2)]+brick(.75,.65,.42,(0,0,.3),'wood',3,2),(0,0,1)); join('balloon_head',[ball(.24,(0,0,.98),'tan',s=12),cyl(.26,.12,(0,0,1.14),'dgreen')]+eyes(-.2,1.0,.1,.08),(0,0,.8)); am('balloon',.32,.85,'dgreen','dgreen',.2,bomb,r=.08)
join('cloud_body',[ball(r,(x,y,z),'gray',s=12) for x,y,z,r in((0,0,1.1,.55),(-.5,.05,1.0,.42),(.5,.05,1.0,.42),(-.25,.1,1.45,.4),(.28,.1,1.42,.42),(0,.3,1.1,.45))]+[box(.16,.08,.4,(s*.3,0,.45),'gYellow',.02,(0,.45,0)) for s in(-1,1)]+[box(.14,.08,.34,(s*.3+.08,0,.18),'gYellow',.02,(0,-.4,0)) for s in(-1,1)],(0,0,1)); join('cloud_head',eyes(-.5,1.2,.22,.17,'gYellow','dgray')+[box(.4,.08,.09,(0,-.56,.9),'black',.03)],(0,0,1))
join('blimp_body',[ball(1.15,(0,.2,2.5),'red',(1,1.75,.95),s=20)]+[tor(1.12,.06,(0,.2+y,2.5),'white',(PI/2,0,0)) for y in(-.35,.35)]+[box(.12,.8,1.2,(0,2.0,2.5),'yellow',.04),box(1.7,.8,.12,(0,2.0,2.5),'yellow',.04)]+brick(.95,1.6,.7,(0,0,.75),'yellow',2,4)+[box(.98,.4,.3,(0,-.5,1.15),'gCyan',.04)],(0,0,1.5)); join('blimp_head',eyes(-1.5,2.75,.4,.24,'white','black')+[box(.9,.12,.2,(0,-1.72,2.3),'black',.05)],(0,0,2.5)); am('blimp',.75,1.0,'dgray','dgray',.35,gunny('dgray','gRed',.45,.15),gunny('dgray','gRed',.45,.15),.15)
join('blimp_spinz',[box(1.1,.05,.18,(0,2.5,2.5),'silver',.02),box(.18,.05,1.1,(0,2.5,2.5),'silver',.02),ball(.12,(0,2.5,2.5),'gYellow',s=8)],(0,2.5,2.5))
# 5 city: hydrant, taxi, cone guard, pigeon, garbage truck
lg('hydrant','dgray','black',.2,.4,.2); am('hydrant',.52,1.15,'red','gray',.34,gunny('silver','gCyan',.35,.12))
join('hydrant_body',[cyl(.36,.95,(0,0,.88),'red',.33,v=16),cyl(.44,.12,(0,0,.44),'yellow',v=16),cyl(.42,.1,(0,0,1.32),'yellow',v=16),cyl(.15,.16,(0,-.36,.85),'silver',rot=fw,v=8)],(0,0,.5)); join('hydrant_head',[ball(.35,(0,0,1.5),'red',(1,1,.95),s=14),cyl(.1,.16,(0,0,1.9),'yellow',v=6)]+eyes(-.3,1.55,.15,.11),(0,0,1.35))
for d,n in((-1,'legR'),(1,'legL')): join(f'taxi_{n}',[cyl(.26,.2,(d*.55,y,.26),'black',rot=(0,PI/2,0),v=14) for y in(-.55,.55)]+[cyl(.12,.24,(d*.55,y,.26),'silver',rot=(0,PI/2,0),v=10) for y in(-.55,.55)],(d*.55,0,.26))
join('taxi_body',brick(1.1,2.0,.5,(0,0,.25),'yellow',2,4)+brick(.95,.95,.5,(0,.15,.75),'yellow',2,2)+[box(.85,.06,.3,(0,-.34,.98),'gCyan',.02)]+[box(.18,.04,.12,(-.45+.18*i,-1.0,.62),('black','white')[i%2],.01) for i in range(6)]+[box(.5,.2,.18,(0,.15,1.4),'gOrange',.03)],(0,0,.4)); join('taxi_head',eyes(-1.0,.86,.3,.16)+[box(.7,.08,.16,(0,-1.02,.42),'black',.03)]+[box(.1,.06,.1,(x,-1.07,.44),'white',.01) for x in(-.2,0,.2)],(0,-.5,.6))
lg('cone','black','orange'); am('cone',.5,1.0,'orange','black',.34,gunny('dgray','gRed',.3)); join('cone_body',[box(.72,.55,.6,(0,0,.82),'dgray',.08),box(.76,.59,.12,(0,0,.86),'gYellow',.02)],(0,0,.6)); join('cone_head',[box(1.0,1.0,.12,(0,0,1.2),'orange',.03),cyl(.42,1.0,(0,0,1.75),'orange',.1,v=18),cyl(.335,.2,(0,0,1.72),'white',.27,v=18)]+eyes(-.36,1.5,.15,.11),(0,0,1.2))
join('pigeon_body',[ball(.46,(0,.1,.95),'gray',(.95,1.35,.9),s=14),ball(.3,(0,-.3,1.1),'teal',s=10),box(.45,.5,.08,(0,.8,.95),'dgray',.03)],(0,0,1)); join('pigeon_head',[ball(.28,(0,-.45,1.5),'dgray',s=12),cyl(.07,.22,(0,-.8,1.45),'yellow',.01,rot=fw,v=8)]+eyes(-.65,1.56,.15,.1,'gOrange'),(0,-.4,1.2)); wings('pigeon',.35,1.1,.8,.55,'dgray'); am('pigeon',.2,.55,'orange','orange',.15,gunny('hot','gRed',.2,.07),r=.07)
for d,n in((-1,'legR'),(1,'legL')): join(f'garbage_{n}',[cyl(.48,.35,(d*1.0,y,.48),'black',rot=(0,PI/2,0),v=16) for y in(-.95,.95)]+[cyl(.22,.4,(d*1.0,y,.48),'yellow',rot=(0,PI/2,0),v=10) for y in(-.95,.95)],(d*1.0,0,.48))
join('garbage_body',brick(1.9,2.2,2.1,(0,.55,.6),'dgreen',3,3)+[box(1.95,.2,.3,(0,.55+i*.6,1.6),'lime',.03) for i in(-1,0,1)]+brick(1.8,1.0,1.5,(0,-1.05,.6),'green',3,2)+[box(1.5,.08,.55,(0,-1.56,1.65),'gCyan',.03)],(0,0,.6)); join('garbage_head',eyes(-1.62,1.72,.42,.22,'white','black')+[box(1.4,.14,.42,(0,-1.6,.95),'black',.05)]+[box(.2,.1,.2,(-.5+.25*i,-1.68,1.05),'silver',.02) for i in range(5)],(0,-1.2,1.2)); am('garbage',1.2,2.2,'dgray','gray',.9,gunny('dgray','gLime',.45,.2),lambda x,z:[ball(.42,(x,0,z-.3),'black',(1,1,1.1)),cyl(.08,.2,(x,0,z+.12),'yellow')],.22)
# 6 metal: nutbot, sawblade, eye, cannon, mech
lg('nutbot','gray','dgray'); am('nutbot',.5,1.12,'silver','gray',.36,gunny('dgray','gCyan'))
join('nutbot_body',[box(.72,.55,.66,(0,0,.88),'silver',.06),cyl(.16,.08,(0,-.3,.92),'gCyan',rot=fw)]+[cyl(.06,.06,(x,-.29,z),'gold',rot=fw,v=6) for x in(-.27,.27) for z in(.64,1.12)],(0,0,.6)); join('nutbot_head',[cyl(.5,.5,(0,0,1.55),'gray',v=6),cyl(.24,.54,(0,0,1.55),'dgray',v=14),cyl(.03,.35,(0,0,1.98),'silver',v=6),ball(.09,(0,0,2.18),'gRed',s=8)]+eyes(-.42,1.58,.17,.12,'gCyan','dgray'),(0,0,1.3))
join('saw_body',[box(.35,.9,.35,(0,.1,.95),'orange',.08),cyl(.14,.8,(0,-.05,.75),'dgray',rot=(0,PI/2,0))],(0,0,.75)); join('saw_head',[box(.7,.55,.5,(0,.1,1.55),'dgray',.1)]+eyes(-.18,1.6,.17,.13,'gRed','orange'),(0,0,1.3))
join('saw_spinx',[cyl(.62,.1,(0,-.05,.68),'silver',rot=(0,PI/2,0),v=24),cyl(.2,.16,(0,-.05,.68),'gOrange',rot=(0,PI/2,0),v=12)]+[box(.08,.24,.24,(0,-.05+math.cos(a)*.64,.68+math.sin(a)*.64),'silver',.01,(a+.4,0,0)) for a in[j*PI/6 for j in range(12)]],(0,-.05,.68))
lg('eye','dgray','navy',.3,.6,.16); join('eye_body',[cyl(.14,.6,(0,0,.9),'gray',v=10),tor(.22,.06,(0,0,.75),'gold')],(0,0,.6)); join('eye_head',[ball(.52,(0,0,1.65),'silver',s=16),cyl(.36,.14,(0,-.44,1.65),'dgray',rot=fw,v=18),cyl(.24,.16,(0,-.48,1.65),'gRed',rot=fw,v=16),cyl(.1,.18,(0,-.5,1.65),'black',rot=fw,v=10),box(.8,.2,.12,(0,-.4,2.05),'dgray',.04)]+[cyl(.13,.1,(s*.52,0,1.65),'gold',rot=(0,PI/2,0),v=6) for s in(-1,1)],(0,0,1.3)); am('eye',.35,1.0,'gray','dgray',.3,gunny('navy','gRed',.7,.07),r=.09)
lg('cannon','dgray','black',.4,.4,.3); join('cannon_body',[box(1.0,.9,.5,(0,0,.65),'navy',.08)]+[cyl(.07,.06,(x,-.46,.65),'gold',rot=fw,v=6) for x in(-.35,0,.35)]+eyes(-.44,.9,.24,.14,'gYellow','gray'),(0,0,.5)); join('cannon_head',[cyl(.36,1.0,(0,-.15,1.45),'gray',.42,rot=(.6,0,0),v=16),tor(.42,.08,(0,-.42,1.86),'gold',(.6,0,0)),cyl(.3,.05,(0,-.44,1.88),'black',rot=(.6,0,0),v=14)],(0,0,1.0)); am('cannon',.65,.8,'gray','dgray',.3,bomb)
lg('mech','gray','orange',.6,1.1,.5); am('mech',1.3,2.5,'orange','gray',.9,gunny('dgray','gRed',.7,.22),gunny('dgray','gRed',.7,.22),.26)
join('mech_body',brick(1.9,1.3,1.3,(0,0,1.15),'silver',4,3)+[box(1.2,.15,.6,(0,-.68,1.75),'dgray',.05)]+[cyl(.17,.12,(x,-.76,1.75),'gOrange',rot=fw) for x in(-.35,0,.35)]+[cyl(.17,1.0,(s*.55,.75,2.5),'dgray') for s in(-1,1)]+[cyl(.15,.1,(s*.55,.75,3.02),'gOrange') for s in(-1,1)],(0,0,1.1)); join('mech_head',brick(1.1,1.0,.85,(0,-.1,2.55),'orange')+[box(.85,.1,.26,(0,-.62,3.05),'black',.04)]+[box(.24,.06,.13,(s*.2,-.68,3.05),'gRed',.02,(0,s*.2,0)) for s in(-1,1)]+[box(.7,.08,.1,(0,-.62,2.72),'silver',.02)],(0,0,2.5))
# 7 lava: imp, flame, coal knight, magma pot, golem
lg('imp','red','black',.2,.45,.2); am('imp',.45,1.05,'red','red',.36,gunny('basalt','gOrange')); join('imp_body',[ball(.42,(0,0,.88),'red',(1,.85,1.05),s=14),ball(.3,(0,-.15,.84),'orange',(1,.85,1),s=12),rod((0,.35,.7),(0,.85,1.05),.05,'red',v=8),cyl(.13,.25,(0,.92,1.15),'gOrange',.01,v=6)],(0,0,.6)); join('imp_head',[ball(.43,(0,0,1.55),'red',(1.1,.95,.95),s=14),box(.4,.06,.12,(0,-.41,1.36),'black',.03)]+[cyl(.05,.12,(s*.12,-.44,1.4),'white',.01,rot=(PI,0,0),v=6) for s in(-1,1)]+[cyl(.12,.45,(s*.33,0,2.05),'basalt',.01,rot=(0,s*.35,0),v=8) for s in(-1,1)]+eyes(-.36,1.65,.18,.13,'gYellow','black'),(0,0,1.25))
join('flame_body',[ball(.46,(0,0,.95),'gOrange',(1,1,1.05),s=14),cyl(.4,.8,(0,.05,1.5),'gOrange',.02,v=10),cyl(.22,.6,(-.28,.1,1.35),'gRed',.01,rot=(0,-.3,0),v=8),cyl(.22,.6,(.28,.1,1.35),'gRed',.01,rot=(0,.3,0),v=8),cyl(.24,.6,(0,.1,.4),'gRed',.01,rot=(PI,0,0),v=8)],(0,0,1)); join('flame_head',[ball(.33,(0,-.18,.95),'gYellow',s=12)]+eyes(-.46,1.08,.17,.12,'black',None)+[box(.24,.06,.12,(0,-.5,.82),'black',.04)],(0,0,1)); am('flame',.5,.95,'gOrange','gRed',.2,gunny('basalt','gYellow',.2),r=.1)
lg('coal','basalt','ash'); am('coal',.55,1.1,'ash','basalt',.35,gunny('basalt','gRed',.3)); join('coal_body',brick(.8,.6,.7,(0,0,.52),'basalt')+[box(.5,.05,.08,(0,-.32,.75+.17*i),'gOrange',.01) for i in range(3)],(0,0,.6)); join('coal_head',[box(.8,.75,.7,(0,0,1.65),'ash',.12),box(.66,.1,.2,(0,-.36,1.68),'black',.03),box(.12,.7,.3,(0,.02,2.12),'gRed',.04)]+[box(.17,.06,.09,(s*.16,-.42,1.68),'gYellow',.02) for s in(-1,1)],(0,0,1.3))
lg('pot','basalt','ash',.32,.4,.25); am('pot',.72,1.0,'basalt','ash',.35,lambda x,z:[ball(.27,(x,0,z-.25),'gOrange'),ball(.15,(x+.08,-.1,z-.35),'gYellow',s=8)]); join('pot_body',[ball(.68,(0,0,.98),'basalt',(1,1,.9),s=16),tor(.55,.12,(0,0,1.42),'ash'),cyl(.52,.1,(0,0,1.42),'gOrange',v=18)]+[ball(.14,(x,y,1.5),'gYellow',(1,1,.7),s=8) for x,y in((-.2,.1),(.22,-.1),(.05,.28))],(0,0,.5)); join('pot_head',eyes(-.6,1.1,.24,.16,'gYellow','gRed')+[box(.5,.08,.14,(0,-.68,.78),'gOrange',.03)],(0,0,1))
lg('golem','basalt','ash',.6,.95,.6); am('golem',1.35,2.4,'ash','basalt',.95,lambda x,z:brick(.75,.8,.7,(x,0,z-.55),'basalt')+[box(.78,.83,.12,(x,0,z-.2),'gOrange',.02)],lambda x,z:brick(.75,.8,.7,(x,0,z-.55),'basalt')+[box(.78,.83,.12,(x,0,z-.2),'gOrange',.02)],.32); join('golem_body',brick(1.6,1.1,.6,(0,0,.95),'basalt',3,2)+[box(1.5,1.0,.14,(0,0,1.62),'gOrange',.02)]+brick(2.1,1.4,.95,(0,0,1.7),'ash',4,3)+[box(.9,.1,.5,(0,-.7,2.15),'gRed',.04),box(.7,.12,.3,(0,-.72,2.15),'gYellow',.04)],(0,0,1)); join('golem_head',brick(1.1,.95,.8,(0,-.1,2.8),'basalt')+[box(.3,.08,.14,(s*.24,-.6,3.25),'gYellow',.02,(0,s*.25,0)) for s in(-1,1)]+[box(.6,.08,.12,(0,-.6,2.98),'gOrange',.02)]+[cyl(.14,.5,(x,0,3.85),'gOrange',.01,v=6) for x in(-.25,0,.25)],(0,0,2.8))
# shields that match the world, and the mini bosses' crown
join('lidgrass_all',[ball(.8,(0,0,0),'green',(.95,.14,1.05),s=16),box(.08,.1,1.5,(0,-.1,0),'lime',.02)]+[box(.5,.08,.06,(s*.25,-.1,z),'lime',.02,(0,s*-.6,0)) for s in(-1,1) for z in(-.35,0,.35)])
join('lidice_all',[box(1.4,.2,1.4,(0,0,0),'gCyan',.06),box(1.15,.24,1.15,(0,0,0),'ice',.05)]+[cyl(.1,.09,(x,-.14,z),'white',rot=fw,v=10) for x in(-.35,.35) for z in(-.35,.35)])
join('lidcity_all',[cyl(.82,.12,(0,0,0),'white',rot=(PI/2,PI/8,0),v=8),cyl(.72,.16,(0,0,0),'red',rot=(PI/2,PI/8,0),v=8),box(.85,.2,.2,(0,0,0),'white',.02)])
join('lidlava_all',[cyl(.82,.16,(0,0,0),'basalt',rot=fw,v=8),tor(.6,.07,(0,-.06,0),'gOrange',fw,8),ball(.2,(0,-.08,0),'gYellow',(1,.5,1),s=10)])
join('crown_all',[cyl(.5,.28,(0,0,.14),'gold',.56,v=18)]+[cyl(.12,.4,(math.cos(a)*.5,math.sin(a)*.5,.45),'gold',.01,v=6) for a in[j*PI/3 for j in range(6)]]+[ball(.08,(math.cos(a)*.55,math.sin(a)*.55,.14),'gRed',s=8) for a in[j*PI/3 for j in range(6)]])
# the boss of Airworld: Commodore Updraft, an airship with a bad temper
join('updraft_body',[ball(2.0,(0,.4,4.3),'violet',(1.05,1.7,.95),s=26)]+[tor(1.98,.1,(0,.4+y,4.3),'gold',(PI/2,0,0),28) for y in(-.7,.7)]+[box(.16,1.4,2.2,(0,3.5,4.3),'hot',.05),box(3.0,1.4,.16,(0,3.5,4.3),'hot',.05)]+brick(2.2,3.2,1.0,(0,0,1.0),'wood',4,5)+[box(2.4,3.4,.18,(0,0,1.9),'gold',.05),cyl(.12,1.0,(-.8,-1,2.3),'gold'),cyl(.12,1.0,(.8,-1,2.3),'gold')]+[cyl(.22,.5,(s*1.15,y,1.45),'dgray',rot=(0,PI/2,0),v=12) for s in(-1,1) for y in(-.8,0,.8)],(0,0,2))
join('updraft_head',pail(1.9,.75,1.05,'navy','gold','gCyan',1.6)+[cyl(.72,.14,(0,0,3.05),'navy',v=18),box(.9,.4,.08,(0,-.55,3.0),'black',.03),cyl(.12,.1,(0,-.62,3.1),'gold',rot=fw)],(0,0,1.9))
join('updraft_spinz',[box(2.6,.08,.35,(0,4.2,4.3),'silver',.03),box(.35,.08,2.6,(0,4.2,4.3),'silver',.03),ball(.28,(0,4.2,4.3),'gYellow',s=10)],(0,4.2,4.3))
for d,n in((-1,'armR'),(1,'armL')): arm('updraft',n,d,1.5,2.1,'gold','navy',.8,lambda x,z:[cyl(.34,.9,(x,0,z-.5),'dgray',.42),tor(.42,.07,(x,0,z-.95),'gold'),cyl(.3,.06,(x,0,z-.95),'gCyan')])

# ---------- backpacks: worn on the baby's back, so +Y points away from them. Origin = the back of the shirt
strap=lambda c:[box(.09,.12,.5,(s*.26,-.02,0),c,.03) for s in(-1,1)]
join('jetpack_all',strap('dgray')+[box(.3,.2,.46,(0,.14,0),'silver',.05)]+[cyl(.17,.62,(s*.25,.2,0),'red',v=14,bev=.02) for s in(-1,1)]+[ball(.17,(s*.25,.2,.31),'white',s=12) for s in(-1,1)]+[cyl(.17,.14,(s*.25,.2,-.38),'dgray',.12,v=12) for s in(-1,1)]+[cyl(.09,.16,(s*.25,.2,-.5),'gOrange',.02,rot=(PI,0,0),v=10) for s in(-1,1)]+[stud(0,.14,.23,'gold',.08,.07)])
join('bubble_all',strap('hot')+[box(.62,.26,.56,(0,.15,0),'hot',.1,seg=3),ball(.22,(0,.3,.06),'gCyan',s=14),tor(.22,.04,(0,.26,.06),'white',fw),cyl(.03,.4,(.24,.15,.42),'yellow',v=8),tor(.12,.03,(.24,.15,.7),'yellow',fw,14)])
join('dronepack_all',strap('navy')+[box(.6,.24,.5,(0,.14,-.02),'navy',.06),cyl(.24,.08,(0,.14,.27),'silver',v=18),cyl(.14,.06,(0,.14,.32),'gCyan',v=14),cyl(.02,.45,(.24,.14,.45),'silver',v=6),ball(.05,(.24,.14,.68),'gRed',s=8)]+[cyl(.04,.05,(x,.27,-.1),'gLime',rot=fw,v=8) for x in(-.15,0,.15)])
join('buddy_all',[ball(.24,(0,0,0),'white',(1,1,.9)),ball(.13,(0,-.15,.02),'black',s=10),ball(.06,(0,-.25,.03),'gCyan',s=8),box(.62,.1,.05,(0,0,.2),'navy',.02)]+[cyl(.17,.03,(s*.36,0,.27),'sky',v=14) for s in(-1,1)]+[cyl(.03,.12,(s*.36,0,.22),'dgray',v=8) for s in(-1,1)]+[cyl(.045,.2,(0,-.2,-.16),'dgray',rot=fw,v=8)])
join('milkpack_all',strap('sky')+[box(.66,.3,.36,(0,.16,-.14),'sky',.08)]+[q for s in(-1,1) for q in(cyl(.13,.42,(s*.17,.18,.12),'white',v=12,bev=.02),cyl(.135,.08,(s*.17,.18,.1),'hot',v=12),cyl(.11,.08,(s*.17,.18,.37),'yellow',v=12),ball(.07,(s*.17,.18,.44),'tan',s=8))])
join('shellpack_all',strap('dgreen')+[ball(.46,(0,.12,0),'green',(1,.62,1.12),s=16),tor(.44,.07,(0,.06,0),'tan',fw,20)]+[cyl(.12,.06,(x,.385-abs(x)*.25-abs(z)*.12,z),'dgreen',rot=fw,v=6) for x,z in((0,0),(-.22,.17),(.22,.17),(-.22,-.17),(.22,-.17),(0,.3),(0,-.3))])
join('boompack_all',strap('brown')+[box(.6,.26,.4,(0,.15,-.1),'wood',.05)]+[cyl(.09,.6,(x,.15,.12),'red',v=12) for x in(-.19,0,.19)]+[cyl(.095,.06,(x,.15,.3),'gold',v=12) for x in(-.19,0,.19)]+[ball(.05,(x,.15,.52),'gOrange',s=8) for x in(-.19,0,.19)]+[cyl(.015,.1,(x,.15,.46),'white',v=6) for x in(-.19,0,.19)])
# little pictures for the abilities
join('abregen_all',[ball(.36,(s*.24,0,.75),'gRed',(1,.55,1)) for s in(-1,1)]+[cyl(.53,.72,(0,0,.33),'gRed',.02,rot=(PI,0,0),v=20)]+[box(.4,.12,.12,(0,-.33,.72),'white',.02),box(.12,.12,.4,(0,-.33,.72),'white',.02)])
join('abspeed_all',[box(.5,1.1,.2,(0,-.1,.1),'white',.06),box(.46,.8,.3,(0,-.15,.32),'red',.12,seg=3),cyl(.23,.6,(0,.22,.6),'red',v=14),tor(.23,.05,(0,.22,.9),'white')]+[box(.07,.75-.17*i,.13,(s*.28,.55+.03*i,.45+.17*i),'gYellow',.02,(-.35,0,0)) for s in(-1,1) for i in range(3)])
join('abarmor_all',[box(1.1,.6,.5,(0,0,.72),'white',.16,seg=3),box(.6,.56,.5,(0,0,.4),'white',.16,seg=3)]+[box(.22,.08,.16,(s*.36,-.32,.8),'gold',.03) for s in(-1,1)]+[box(.34,.08,.36,(0,-.33,.58),'gCyan',.06)])
join('abpower_all',[cyl(.07,1.2,(0,0,.6),'silver',rot=(0,PI/2,0))]+[cyl(.38,.2,(s*.5,0,.6),'navy',rot=(0,PI/2,0),v=20,bev=.03) for s in(-1,1)]+[cyl(.27,.16,(s*.68,0,.6),'red',rot=(0,PI/2,0),v=18,bev=.03) for s in(-1,1)])
join('abmax_all',[ball(.4,(0,0,.85),'gYellow',s=16),cyl(.22,.2,(0,0,.42),'gYellow',.28,v=14)]+[cyl(.2,.07,(0,0,.28-.09*i),'gray',v=14) for i in range(3)]+[ball(.09,(0,0,.03),'dgray',s=8)]+[box(.06,.06,.22,(math.cos(a)*.62,0,.85+math.sin(a)*.62),'gOrange',.02,(0,PI/2-a,0)) for a in[j*PI/5 for j in range(6)]])
# Time Out: a toy alarm clock
join('abtime_all',[cyl(.5,.24,(0,0,.6),'blue',rot=(PI/2,0,0),v=28,bev=.04),cyl(.41,.05,(0,-.13,.6),'white',rot=(PI/2,0,0),v=28),tor(.44,.05,(0,-.13,.6),'gold',(PI/2,0,0)),box(.07,.05,.3,(0,-.18,.72),'black',.02),box(.24,.05,.07,(.1,-.18,.6),'black',.02),ball(.06,(0,-.19,.6),'red',s=8)]+[box(.05,.04,.1,(math.sin(a)*.33,-.17,.6+math.cos(a)*.33),'hot',.01,(0,a,0)) for a in[j*PI/2 for j in range(4)]]+[ball(.19,(s*.32,0,1.13),'gold',(1,.8,.75)) for s in(-1,1)]+[cyl(.06,.2,(s*.3,0,.1),'gold',rot=(0,s*-.4,0),v=8) for s in(-1,1)]+[box(.08,.1,.24,(0,0,1.18),'red',.03)])
join('abjump_all',[tor(.3,.055,(0,0,.14+.16*i),'silver',(.16,0,0),20) for i in range(5)]+[cyl(.4,.1,(0,0,.04),'red',v=18),cyl(.4,.12,(0,0,.94),'red',v=18)]+[stud(x,0,1.0,'red',.1,.08) for x in(-.16,.16)])
join('abrage_all',[ball(.48,(0,0,.62),'red',s=16)]+eyes(-.4,.72,.19,.13)+[box(.34,.08,.12,(0,-.46,.4),'black',.04)]+[cyl(.09,.3,(s*.5,0,.95),'white',.02,rot=(0,s*.8,0),v=8) for s in(-1,1)])

# ---------- close-up weapons (F key). They point down -Y like the other hand items; 'trim' turns gold at the top level
join('mlbat_all',[cyl(.07,.5,(0,.1,0),'navy',rot=fw,v=12),ball(.1,(0,.36,0),'trim',s=10),cyl(.08,1.1,(0,-.65,0),'yellow',.19,rot=(PI/2,0,0),v=16),ball(.19,(0,-1.2,0),'yellow',(1,.6,1)),cyl(.15,.1,(0,-.62,0),'trim',rot=fw,v=16),cyl(.18,.1,(0,-.92,0),'trim',rot=fw,v=16)])
join('mlgloves_all',[ball(.3,(0,-.35,0),'red',(1,1.1,.95),s=16),ball(.13,(.25,-.25,.1),'red',(1,1.5,1)),cyl(.2,.24,(0,0,0),'trim',.23,rot=fw,v=16),box(.3,.05,.16,(0,-.66,.06),'white',.03),tor(.22,.03,(0,.1,0),'white',fw)])
join('mlspoon_all',[cyl(.06,2.3,(0,-.75,0),'silver',rot=fw,v=12),ball(.13,(0,.42,0),'trim',(1,1.3,.7)),ball(.42,(0,-2.2,0),'silver',(.85,1.2,.32),s=16),ball(.32,(0,-2.2,.07),'lime',(.85,1.2,.3),s=14),cyl(.075,.5,(0,.1,0),'trim',rot=fw,v=12)])
join('mlhammer_all',[cyl(.07,1.5,(0,-.45,0),'yellow',rot=fw,v=12),ball(.1,(0,.32,0),'trim',s=10),cyl(.34,.56,(0,-1.25,0),'hot',v=20,bev=.04)]+[cyl(.4,.16,(0,-1.25,z),'trim',v=20,bev=.03) for z in(-.38,.38)]+[tor(.35,.035,(0,-1.25,z),'white',a=20) for z in(-.14,0,.14)])
join('mlsaber_all',[cyl(.1,.5,(0,.05,0),'silver',rot=fw,v=14,bev=.02),cyl(.125,.08,(0,-.17,0),'trim',rot=fw,v=14),cyl(.12,.07,(0,.28,0),'trim',rot=fw,v=14),ball(.05,(0,.04,.1),'gRed',s=8)]+[cyl(.115,.05,(0,y,0),'dgray',rot=fw,v=14) for y in(.0,.12)]+[cyl(.085,1.9,(0,-1.16,0),'gCyan',rot=fw,v=14),ball(.085,(0,-2.11,0),'gCyan',s=12)])
# ---------- power-ups: each floats over a glowing ring
halo=lambda:[tor(.5,.045,(0,0,.04),'gYellow',a=24)]
join('purapid_all',halo()+[ball(.3,(0,0,.62),'hot',s=16),tor(.3,.05,(0,0,.62),'white',(0,PI/2,0))]+[cyl(.06,.3,(s*.42,0,.62),'gOrange',.24,rot=(0,s*PI/2,0),v=10) for s in(-1,1)])
join('pudouble_all',halo()+[ball(.34,(0,0,.5),'gRed',s=16),cyl(.32,.62,(0,0,.88),'gRed',.01,v=14),ball(.2,(0,-.2,.46),'gYellow',s=12),cyl(.1,.4,(.26,0,.78),'gOrange',.01,rot=(0,.3,0),v=8),cyl(.1,.36,(-.27,0,.74),'gOrange',.01,rot=(0,-.35,0),v=8)])
join('pustar_all',halo()+[ball(.25,(0,0,.68),'gYellow',(1,.6,1),s=14)]+[cyl(.17,.42,(math.sin(a)*.34,0,.68+math.cos(a)*.34),'gYellow',.01,rot=(0,a,0),v=8) for a in[j*2*PI/5 for j in range(5)]]+[ball(.045,(s*.08,-.15,.72),'black',(1,.5,1.6),s=8) for s in(-1,1)])
join('pufever_all',halo()+[cyl(.3,.13,(.03*(-1)**i,0,.25+.16*i),'gold',v=18,bev=.02) for i in range(4)]+[cyl(.3,.13,(0,0,1.1),'gYellow',rot=fw,v=18,bev=.02)])
join('pufreeze_all',halo()+[box(.46,.22,.66,(0,0,.82),'gCyan',.1,seg=3),box(.46,.23,.2,(0,0,.62),'white',.06),box(.1,.07,.36,(0,0,.36),'wood',.02)])
join('pustink_all',halo()+[q for q in nappy(0,0,.5,1.5)]+[ball(r,(x,-.02,z),'gLime',s=10) for x,z,r in((0,.72,.17),(.2,.86,.11),(-.17,.92,.1),(.04,1.06,.08))])

# ---------- pickups and bits
join('nub_all',[cyl(.3,.14,(0,0,0),'gold',rot=fw,v=16,bev=.03),cyl(.17,.24,(0,0,0),'gYellow',rot=fw,v=14)])
join('bottle_all',[cyl(.3,.75,(0,0,.4),'white',v=14,bev=.05),cyl(.31,.14,(0,0,.45),'hot'),cyl(.26,.16,(0,0,.86),'sky'),ball(.14,(0,0,1.02),'tan',(1,1,1.4))])
join('paci_all',[box(.8,.14,.46,(0,0,0),'gold',.12),tor(.24,.07,(0,-.2,-.06),'gYellow',fw),ball(.2,(0,.22,0),'gOrange')])
join('duck_all',[ball(.5,(0,0,.4),'yellow',(1,1.25,.8)),ball(.33,(0,-.4,.95),'yellow'),box(.3,.3,.1,(0,-.75,.9),'orange',.04),ball(.06,(-.16,-.66,1.04),'black',s=8),ball(.06,(.16,-.66,1.04),'black',s=8)]+brick(.4,.4,.05,(0,.1,.78),'yellow'))
join('chunk_all',brick(.9,.44,.4,(0,0,-.2),'white',2,1,.13,0))
join('puff_all',[box(1,1,1,(0,0,0),'white',.28)])
join('generator_all',brick(1.8,1.8,.6,(0,0,0),'dgray')+[cyl(.55,1.8,(0,0,1.5),'gPurple'),tor(.6,.12,(0,0,.9),'gold'),tor(.6,.12,(0,0,2.1),'gold')]+brick(1.5,1.5,.4,(0,0,2.4),'purple'))
print('triangles',sum(len(p.vertices)-2 for o in bpy.data.objects for p in o.data.polygons),'objects',len(bpy.data.objects))
bpy.ops.export_scene.gltf(filepath=OUT,export_format='GLB',export_texcoords=False,export_animations=False,export_apply=True)
