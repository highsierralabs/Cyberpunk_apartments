"""Looped casts built from the project's original faceted character models."""
import bpy, math, random
from collections import defaultdict
from math import sin, cos, pi, tau, sqrt
from mathutils import Matrix, Vector, Euler
from scene.cafe.shapes import Shop
from scene.cafe.people import head, shoes, seated_legs, arm, hand
import kit as k

class Pose(Shop):
    """Collect the whole pose with one topology, then blend across sampled joint poses."""
    def __init__(self, phase, role, first):
        self.k=k
        self.phase=phase
        self.role=role
        self.first=first
        self.matrix=Matrix.Identity(4)
        self.batches=defaultdict(lambda:([],[]))
        self.stock={m.name[6:]:m for m in bpy.data.materials if m.name.startswith('Koi • ')}
        self.rng=random.Random(2943)
    def group(self,*a): pass
    def flush(self): pass
    def box(self,pos,size,m,rot=None,bevel=0):
        super().box(pos,size,m,rot,0)
    def text(self,*a,**kw):
        if self.first: return super().text(*a,**kw)
    def collect(self):
        coords,faces,mats,indices=[],[],[],[]
        for mat,(vs,fs) in self.batches.items():
            base=len(coords)
            coords.extend(vs)
            if self.first:
                indices.extend([len(mats)]*len(fs))
                mats.append(self.stock[mat])
                faces.extend([tuple(base+i for i in f) for f in fs])
        return coords,faces,mats,indices

def loop(ob,period,steps,offset=0):
    keys=ob.data.shape_keys
    keys.use_relative=False
    for block in keys.key_blocks:
        block.interpolation='KEY_LINEAR'
    keys.driver_add('eval_time').driver.expression=f'((frame-1+{offset})%{period})*{10*steps}/{period}'

def ease(x):
    x=min(1,max(0,x))
    return x*x*(3-2*x)

def elbow(a,b,pole,l1,l2):
    a,b=Vector(a),Vector(b)
    axis=b-a
    d=max(.001,axis.length)
    axis.normalize()
    ortho=Vector(pole)
    ortho=(ortho-axis*ortho.dot(axis)).normalized()
    u=(l1*l1-l2*l2+d*d)/(2*d)
    return a+axis*u+ortho*sqrt(max(.0009,l1*l1-u*u))

def server(s):
    s.group('Coffee • Emi on bar')
    s.part('Emi',(-3.44,4.4,0))
    O,T,B,P = s.oval,s.tube,s.box,s.path
    for d in (-1,1):
        hip=(d*.091,.031,1.063)
        knee=(d*.105,d*.076,.708)
        ankle=(d*.156,d*.113,.318)
        T(hip,knee,.098,'denim',.079)
        O(knee,(.079,.081,.077),'denim')
        T(knee,ankle,.076,'denim',.056)
        shoes(s,ankle,'jet',yaw=d*.15)
    O((0,.026,1.083),(.174,.129,.15),'denim')
    s.rings([(1.044,.165,.124,0,.025),(1.226,.144,.107),(1.413,.185,.126,0,-.039),
             (1.542,.201,.119,0,-.073),(1.603,.166,.098,0,-.085),(1.639,.091,.081,0,-.086)],'linen',12)
    T((0,-.079,1.573),(0,-.125,1.762),.073,'peach',.066)
    s.rings([(1.608,.15,.112,0,-.086),(1.628,.128,.105,0,-.088),
             (1.649,.089,.083,0,-.098),(1.655,.081,.079,0,-.098)],'teal',14,caps=False)
    # A bib, stitched-edged apron and leather braces on the shoulder line.
    s.rings([(.88,.206,.157,0,.016),(1.06,.192,.15,0,.024),(1.217,.156,.121)],
            'viridian',12,caps=False)
    s.rings([(1.177,.169,.132),(1.222,.168,.132)],'leather',12,caps=False)
    bib=[(-.138,-.066,1.193),(0,-.137,1.193),(.138,-.066,1.193),
         (-.135,-.155,1.391),(0,-.177,1.391),(.135,-.155,1.391),
         (-.131,-.177,1.515),(0,-.208,1.515),(.131,-.177,1.515)]
    s.mesh(bib,[(i,i+1,i+4,i+3) for i in (0,1,3,4)],'viridian')
    P(bib[-3:],.007,'brass')
    for d in (-1,1):
        brace=[(d*.104,-.189,1.476),(d*.117,-.171,1.549),(d*.126,-.137,1.602),
               (d*.121,-.068,1.638),(d*.136,.009,1.571),(d*.11,.043,1.518),
               (d*.031,.094,1.41),(-d*.034,.112,1.313),(-d*.106,.091,1.201)]
        P(brace,.018,'leather')
        for joint in brace[1:-1]:
            O(joint,(.018,.018,.018),'leather',n=8,bands=4)
        O((d*.111,-.197,1.507),(.011,.007,.011),'gold',n=8)
    O((.001,.112,1.363),(.03,.013,.03),'brass',n=9)
    B((-.052,-.207,1.447),(.109,.011,.051),'brass',(.11,0,-.163))
    s.text('E M I',(-.052,-.216,1.447),.026,'jet',-.163)
    B((0,-.141,1.042),(.198,.014,.111),'teal')
    for j in range(3):
        B((.141+j*.014,-.078,1.058),(.015,.088,.268-j*.014),'linen',(0,-.048,0))
    head(s,'server','peach',(0,-.158,1.817+.008*cos(tau*s.phase)),.32+.076*sin(tau*s.phase),.165+.09*cos(tau*s.phase),-.06)
    # Left hand steadies a cup on the ribbed drip mat.
    wrist=(-.144,-.345,1.317)
    arm(s,(-.197,-.075,1.531),(-.273,-.135,1.301),wrist,'linen','peach',True)
    hand(s,wrist,(-.092,-.392,1.286),(-.065,-.422,1.269),(-.053,-.383,1.297),
         'peach',(0,-.006,.01))
    T((-.17,-.302,1.314),(-.154,-.331,1.316),.042,'teal')
    O((-.17,-.315,1.355),(.021,.028,.009),'gold',n=10)
    t=s.phase
    pour=ease((t-.08)/.24)*(1-ease((t-.72)/.20))
    # Keep the milk spout above the cup while the wrist lifts and rolls.
    a=-.12-.54*pour+.045*sin(4*pi*t)
    rot=Matrix.Rotation(a,4,'Y')
    source=Vector((.095*(1-pour)+.004+.01*sin(2*tau*t)*pour,-.402+.008*sin(tau*t),1.442+.055*sin(tau*t)**2))
    jug=Matrix.Translation(source-rot@Vector((-.101,0,.087)))@rot
    delta=jug@(Matrix.Translation((.128,-.402,1.441))@Matrix.Rotation(-.614,4,'Y')).inverted()
    wrist=delta@Vector((.269,-.34,1.481))
    sh=(.191,-.075,1.537)
    arm(s,sh,elbow(sh,wrist,(.56,0,-1),.259,.245),wrist,'linen','peach',True)
    old=s.matrix
    s.matrix=old@delta
    hand(s,(.269,-.34,1.481),(.237,-.424,1.53),(.199,-.421,1.508),(.193,-.382,1.537),'peach',(-.009,0,.011))
    s.matrix=old@jug
    s.rings([(-.083,.069,.069),(-.07,.075,.075),(.026,.069,.069),
             (.077,.063,.063),(.077,.057,.057),(-.062,.062,.062)],'steel',16)
    s.cyl((0,0,.057),.059,.007,'bone',16)
    s.mesh([(-.052,-.037,.076),(-.052,.037,.076),(-.066,0,.018),(-.101,0,.087)],
           [(0,2,3),(3,2,1),(3,1,0)],'silver')
    P([(.058,0,.061),(.113,0,.057),(.12,0,-.028),(.067,0,-.058)],.009,'silver')
    s.matrix=old
    stream=ease((pour-.77)/.2)
    tip=source.lerp(Vector((.003,-.402,1.296)),stream)
    radius=.00001+stream*(.0057+.0011*sin(8*tau*t))
    for i in range(8):
        def arc(u):
            p=source.lerp(tip,u)
            p.z-=.009*u*(1-u)*stream
            p.x-=.018*stream*sin(pi*u)
            return p
        T(arc(i/8),arc((i+1)/8)+Vector((0,0,-.00004)),radius*(1-i*.042),'bone',radius*(1-(i+1)*.042))
    for j in range(2):
        r=.00001+stream*(.008+.004*cos(4*tau*t+j*pi))
        s.halo((.003,-.402,1.296+j*.0008),r,.00001+.0012*stream,'bone')

def bite(s,side,coat,skin):
    t=s.phase
    u=ease((t-.12)/.285)*(1-ease((t-.565)/.31))
    sh=(side*.209,-.056,1.16)
    # A small piece of glazed bread, brought from the plate to the lips.
    food=Vector((side*(.096-.079*u),-.422+.142*u,1.066+.261*u+.027*sin(pi*u)))
    food.z+=.003*sin(3*tau*t)
    grip=food+Vector((side*.045,.015,-.033))
    wrist=grip+Vector((side*.05,.064,-.003-.056*u))
    joint=elbow(sh,wrist,(side*.92,-.48,-1),.238,.242)
    arm(s,sh,joint,wrist,coat,skin)
    hand(s,wrist,grip,food+Vector((side*.009,-.02,-.019)),food+Vector((-side*.011,.022,-.008)),skin,(.002,0,.013))
    # Chewing is a short lowering of the jaw with a slight nod.
    radius=.032-.009*ease((t-.48)/.06)+.009*ease((t-.94)/.06)
    s.oval(food,(radius*1.14,radius*.87,radius),'crust',(0,.35*side,.15),n=10,bands=5)
    s.oval(food+Vector((0,-.005,.008)),(radius*1.08,radius*.89,radius*.91),'pastry',n=10,bands=5)
    for i in (-1,0,1):
        s.oval(food+Vector((radius*.45*i,-.013,radius*.99)),(.006,.005,.004),'butter',n=6,bands=4)
    return u

def patrons(s):
    s.group('Coffee • the corner conversation')
    for style, pos, rot, coat, skin in (
        ('reader',(-6.959,1.177,0),pi/2-.095,'saffron','umber'),
        ('music',(-5.534,1.218,0),-pi/2+.123,'turquoise','peach')):
        if s.role!=style: continue
        reader=style=='reader'
        s.part('Ren • night paper' if reader else 'Aya • headphones',pos,rot)
        O,T,B,P = s.oval,s.tube,s.box,s.path
        seated_legs(s,style)
        O((0,.007,.771),(.179,.161,.095),'denim' if reader else 'indigo')
        s.rings([(.761,.184,.164,0,.022),(.816,.196,.162,0,.022),
                 (.991,.191,.144,0,-.018),(1.142,.205,.141,0,-.051),
                 (1.202,.177,.112,0,-.069),(1.246,.096,.091,0,-.07)],coat,12)
        T((0,-.075,1.201),(0,-.123,1.38),.078,skin,.067)
        if reader:
            O((0,.069,1.147),(.207,.132,.129),'rust',(.294,0,0))
            O((0,.061,1.195),(.189,.119,.079),'saffron',(.26,0,0))
            P([(0,-.145,.779),(0,-.169,.997),(0,-.205,1.13),(0,-.172,1.21)],.01,'leather')
            for d in (-1,1):
                P([(d*.136,.029,1.248),(d*.131,-.084,1.25),(d*.059,-.177,1.176)],
                  .036,'rust')
                P([(d*.062,-.177,1.192),(d*.074,-.192,1.132),(d*.069,-.182,1.048)],
                  .004,'linen')
                T((d*.072,-.184,1.063),(d*.068,-.185,1.031),.007,'brass')
            u=bite(s,1,coat,skin)
            head(s,style,skin,(0,-.137-.009*u,1.421-.008*u),.132-.07*u+.029*sin(4*tau*s.phase),.102-.18*u,-.054)
            w=(-.157,-.307,1.063)
            arm(s,(-.214,-.054,1.16),(-.279,-.111,.941),w,coat,skin)
            hand(s,w,(-.111,-.352,1.038),(-.081,-.367,1.024),(-.085,-.332,1.062),skin,(0,0,.011))
        else:
            O((0,-.087,1.218),(.142,.134,.066),'rust',(.136,0,0))
            O((0,-.086,1.246),(.126,.119,.053),'saffron',(.121,0,0))
            P([(-.033,-.146,.807),(-.044,-.17,.973),(-.032,-.203,1.145),
               (-.063,-.191,1.201)],.009,'gold')
            T((.119,-.176,1.091),(.094,-.203,1.157),.012,'linen')
            u=bite(s,-1,coat,skin)
            head(s,style,skin,(0,-.152,1.411-.006*u),.124-.07*u+.033*sin(4*tau*s.phase),-.08+.18*u,.082)
            w=(.154,-.333,1.029)
            arm(s,(.203,-.055,1.159),(.266,-.103,.957),w,coat,skin)
            hand(s,w,(.144,-.404,1.021),(.14,-.447,1.002),(.108,-.392,1.019),skin)
            B((.127,-.491,.988),(.087,.163,.017),'jet',(0,0,-.092),.007)
            B((.127,-.491,.998),(.077,.147,.005),'marine',(0,0,-.092))
            for i in range(3):
                B((.117+i*.006,-.529+i*.024,1.001),(.045,.013,.002),'dial' if i==0 else 'teal',(0,0,-.092))



def pedestrian(s):
    s.group('Coffee • the morning commuter')
    s.part('Nao • rain slicker',(-8.236,-3.65,0),pi/2-.135)
    O,T,P,B=s.oval,s.tube,s.path,s.box
    for d in (-1,1):
        knee=(d*.109,-.036+d*.054,.649)
        ankle=(d*.123,d*.072,.29)
        T((d*.088,.014,1.021),knee,.101,'denim',.078)
        O(knee,(.078,.081,.078),'denim')
        T(knee,ankle,.074,'denim',.051)
        shoes(s,ankle,'jet',.15,d*.115)
        T(ankle,(d*.121,d*.069,.331),.062,'rust')
    O((0,.022,1.011),(.186,.134,.132),'denim')
    s.rings([(.779,.251,.294,0,.055),(.911,.213,.222,0,.053),
             (1.094,.188,.168,0,.021),(1.19,.168,.137,0,-.011),
             (1.384,.22,.154,0,-.049),(1.511,.207,.131,0,-.074),
             (1.565,.115,.107,0,-.094)],'wax',12)
    s.rings([(.807,.244,.284,0,.058),(.837,.239,.272,0,.057)],'rust',12,caps=False)
    T((0,-.089,1.55),(0,-.136,1.694),.083,'umber')
    O((0,.069,1.474),(.215,.178,.146),'rust',(.284,0,0))
    O((0,-.087,1.555),(.151,.149,.091),'coat')
    P([(0,-.232,.793),(0,-.149,1.142),(0,-.208,1.413),(0,-.186,1.55)],.009,'jet')
    for z in (1.361,1.43,1.499):
        O((-.045,-.20,z),(.012,.007,.012),'gold')
    q=tau*s.phase
    head(s,'walk','umber',(0,-.172,1.726+.007*cos(q)),.44+.054*sin(q),-.238+.045*sin(2*q),-.04)
    # Crossbody bag sits behind the swinging arm.
    P([(-.197,.101,1.023),(-.198,-.079,1.176),(.104,-.218,1.441),
       (.147,-.104,1.563),(.124,.164,1.513),(-.206,.207,1.101)],.023,'indigo')
    B((-.208,.181,1.044),(.166,.346,.31),'marine',(.124,.08,.115),.032)
    B((-.302,.171,1.086),(.05,.359,.191),'coat',(.124,.08,.115),.015)
    B((-.334,.171,1.028),(.017,.061,.08),'brass',(.124,.08,.115))
    B((-.335,.162,1.117),(.013,.216,.018),'dial',(.124,.08,.115))
    loc=Vector((-.128+.012*cos(q),-.5,1.408+.018*sin(q)))
    sh=(-.212,-.063,1.453)
    w=loc+Vector((-.062,.089,-.096))
    arm(s,sh,elbow(sh,w,(-1,0,-1),.29,.272),w,'wax','umber')
    hand(s,w,loc+Vector((-.039,.008,-.059)),loc+Vector((-.013,-.015,-.016)),loc+Vector((-.006,.035,-.011+.022*sin(3*q))),'umber',(0,0,.011))
    old=s.matrix
    s.matrix=old@Matrix.Translation(loc)@Matrix.Rotation(.48+.071*sin(q),4,'X')@Matrix.Rotation(.21,4,'Z')
    B((0,0,0),(.104,.018,.19),'jet')
    B((0,.010,0),(.095,.005,.177),'dial')
    B((0,-.010,0),(.096,.004,.175),'teal')
    for j in range(4):
        B((.009*(-1)**j,.014,.054-.034*j),(.056,.003,.012),'mint' if j%2 else 'marine')
    for j in range(2):
        T((-.032,-.014,.062-.022*j),(-.032,-.019,.062-.022*j),.009,'jet')
    B((0,-.015,-.06),(.034,.004,.004),'mint')
    s.matrix=old
    w=(.199,-.289,1.364)
    arm(s,(.205,-.069,1.455),(.284,-.109,1.191),w,'wax','umber')
    hand(s,w,(.172,-.368,1.366),(.128,-.374,1.371),(.134,-.331,1.403),'umber',(0,0,.013))
    # The runner, stretchers, ferrule and a bound scalloped edge follow the same tilted shaft.
    old=s.matrix
    s.matrix=old @ Matrix.Translation((.143,-.361,1.367)) @ Matrix.Rotation(-.249+.025*sin(q),4,'X') @ Matrix.Rotation(-.105,4,'Y')
    T((0,0,-.18),(0,0,.997),.013,'steel')
    T((0,0,-.134),(0,0,.101),.023,'jet')
    P([(0,0,-.125),(0,0,-.189),(0,-.031,-.219),(0,-.074,-.218),(0,-.094,-.171)],.019,'jet')
    T((0,0,.482),(0,0,.555),.028,'gold')
    T((0,0,.909),(0,0,1.046),.031,'brass',.016)
    s.cyl((0,0,.933),.075,.045,'jet',12,.04)
    N=12
    for i in range(N):
        def panel(t):
            a=(i+t)*tau/N
            drape=sin(pi*t)
            return [(r*cos(a),r*sin(a),z) for r,z in
                    ((.01,.934),(.303,.902-.007*drape),(.54,.801-.015*drape),
                     (.696,.675-.015*drape),(.785-.019*drape,.553+.041*drape))]
        strips=[panel(j/3) for j in range(4)]
        for j in range(3):
            a,b=strips[j:j+2]
            s.mesh(a+b,[(k,k+1,k+6,k+5) for k in range(4)],'iris' if i%4==1 else 'violet')
            T(a[-1],b[-1],.011,'rose' if i%4==1 else 'patina')
            if j==1:
                T(a[-1],(a[-1][0],a[-1][1],a[-1][2]-.027),.0035,'beads')
        rib=strips[0]
        P(rib,.007,'steel')
        T((0,0,.529),rib[2],.007,'steel')
        O(rib[-1],(.014,.014,.017),'gold',n=8)
    s.matrix=old
def build():
    for col in list(bpy.context.scene.collection.children):
        if any(part in col.name for part in ['Emi on bar','corner conversation','morning commuter']):
            for ob in list(col.objects): bpy.data.objects.remove(ob,do_unlink=True)
            bpy.data.collections.remove(col)
    k.group('50 • After hours / cast')
    for role,name,period,offset,func in [
        ('server','Emi / milk and rosetta',120,6,server),
        ('reader','Ren / glazed toast',120,0,patrons),
        ('music','Aya / pastry',144,71,patrons),
        ('walk','Nao / messages in the rain',96,0,pedestrian)]:
        steps=period//4
        for i in range(steps+1):
            s=Pose(i/steps,role,i==0)
            func(s)
            coords,faces,mats,ids=s.collect()
            if not i:
                ob=k.mesh(name,coords,faces,mats[0])
                for m in mats[1:]:ob.data.materials.append(m)
                ob.data.polygons.foreach_set('material_index',ids)
            assert len(coords)==len(ob.data.vertices)
            block=ob.shape_key_add(name=f'{role} / {i:02d}',from_mix=False)
            if i: block.data.foreach_set('co',[u for p in coords for u in p])
        loop(ob,period,steps,offset)
        print('CAST',name,len(coords),flush=True)
    k.light('Phone / pool of blue',(-7.775,-3.82,1.546),'63deff',3.8,.136)
