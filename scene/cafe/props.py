"""Botanicals, handmade café ceramics, lamps, stools and tables."""
from math import sin, cos, pi, tau


def plant(s, x, y, z, h, pot='jade'):
    """Folded lanceolate leaves, scaled as one plant."""
    F = s.rng
    def p(a,b,c):
        return x+a*h,y+b*h,z+c*h
    s.cyl(p(0,0,.158),.148*h,.316*h,pot,12,.2*h)
    for level,r,m in ((.05,.161,pot),(.28,.205,'brass'),(.321,.209,pot)):
        s.cyl(p(0,0,level),r*h,.021*h,m)
    s.cyl(p(0,0,.333),.187*h,.014*h,'soot')
    for i in range(21):
        a = i*2.395
        span = F.uniform(.156,.392) * (1-i*.031)
        high = (.532 + i*.019 + F.uniform(-.078,.078))
        w = F.uniform(.029,.077)
        def point(t, side, elevation):
            r=(.08+t*.92)*span
            return p(cos(a)*r-sin(a)*side, sin(a)*r+cos(a)*side,elevation)
        m = F.choice(('fern','leaf','lime','fern'))
        base, shoulder = point(0,0,.33), point(.224,0,(high+.38)*.5)
        s.tube(base,shoulder,.0065*h,'fern',n=5)
        peak = point(.57,0,high+.032)
        left, right = [point(.57,d*w,high+.009) for d in (-1,1)]
        end = point(1,0,high - F.uniform(-.066,.15))
        s.mesh([shoulder,left,right,peak,end],[(0,1,3),(0,3,2),(1,4,3),(3,4,2)],m)


def cup(s, x, y, z, m='bone', handle=1, filled=True, saucer=True):
    if saucer:
        s.cyl((x,y,z+.007),.066,.014,m,18,.084)
        s.cyl((x,y,z+.014),.074,.003,'gold',18)
        s.cyl((x,y,z+.016),.072,.003,m,18)
        z+=.017
    s.rings([(0,.029,.029),(.008,.031,.031),(.022,.042,.042),(.055,.05,.05),
             (.071,.051,.051),(.071,.046,.046),(.017,.029,.029)],m,18,offset=(x,y,z))
    for t in (.058,.066):
        s.cyl((x,y,z+t),.0512,.002,'brass',18)
    s.path([(x+handle*u,y,z+v) for u,v in ((.046,.053),(.066,.056),(.073,.046),
                                           (.07,.033),(.057,.023),(.04,.024))],.0055,m)
    if filled:
        s.cyl((x,y,z+.064),.046,.004,'coffee',18)
        s.cyl((x,y,z+.066),.042,.001,'caramel',18)
        for j in range(4):
            for sign in (-1,1):
                s.oval((x+sign*.011,y-.015+j*.009,z+.0666),(.013-j*.001,.0038,.0006),'linen',
                       (0,0,-sign*.41),n=9,bands=4)
        s.tube((x,y-.024,z+.067),(x,y+.023,z+.067),.0018,'bone')


def pastry(s,x,y,z,kind):
    if kind==0:
        # Croissant laminated segments
        for j in range(-3,4):
            w = abs(j)
            s.oval((x+j*.019,y-.004*j*j,z+.031-w*.004),(.024-w*.002,.04-.006*w,.03-.005*w),
                   'pastry' if j%2 else 'crust',(0,j*.07,-j*.24),n=10,bands=5)
    elif kind==1:
        s.cyl((x,y,z+.015),.044,.03,'crust',14,.052)
        s.cyl((x,y,z+.033),.052,.011,'butter',14)
        for j in range(6):
            a = tau*j/6
            s.oval((x+.028*cos(a),y+.028*sin(a),z+.048),(.016,.016,.015),'lacquer',n=8,bands=4)
        s.cyl((x,y,z+.052),.021,.032,'bone',8,.003)
    else:
        s.cyl((x,y,z+.024),.041,.048,'leather',12,.052)
        s.oval((x,y,z+.047),(.054,.054,.034),'pastry',n=10,bands=5)
        for j in range(7):
            a=tau*j/7
            s.oval((x+.031*cos(a),y+.03*sin(a),z+.073),(.007,.008,.005),'coffee',n=6,bands=4)


def side_table(s,x,y,r=.468):
    s.cyl((x,y,.219),r*.59,.055,'oxide',20,r*.49)
    s.cyl((x,y,.546),.059,.638,'jet')
    for z in (.26,.75,.825):
        s.cyl((x,y,z),.079,.034,'brass')
    s.cyl((x,y,.87),r*.85,.056,'walnut',24,r*.986)
    s.cyl((x,y,.909),r,.022,'brass',24)
    s.cyl((x,y,.945),r,.052,'oak',24)
    s.cyl((x,y,.974),r*.968,.006,'cherry',24)


def chair(s,x,y,angle,stool=False):
    # Front in local -Y, seat .64 or .91 above ground.
    s.part('Swivel stool' if stool else 'Bentwood chair',(x,y,0),angle)
    z=.898 if stool else .604
    if stool:
        s.cyl((0,0,.21),.235,.04,'oxide',16,.205)
        s.cyl((0,0,.53),.047,.652,'steel')
        s.halo((0,0,.483),.174,.016,'brass',n=16)
        for d in (-1,1):
            s.tube((0,0,.49),(d*.174,0,.49),.013,'brass')
        s.cyl((0,0,z-.069),.096,.098,'jet',12,.182)
    else:
        for i in (-1,1):
            for j in (-1,1):
                s.tube((i*.182,j*.164,z-.019),(i*.211,j*.203,.192),.024,'walnut',.017)
            s.path([(i*.185,.13,z-.037),(i*.203,.212,z+.197),(i*.186,.27,z+.371)],.019,'brass')
            s.tube((i*.19,.178,.391),(i*.19,-.178,.391),.01,'brass')
        s.box((0,.251,z+.295),(.474,.068,.206),'walnut',(-.186,0,0),.025)
        s.box((0,.221,z+.295),(.425,.056,.173),'vinyl',(-.186,0,0),.021)
    s.cyl((0,0,z-.018),.236,.049,'walnut',16)
    s.cyl((0,0,z+.012),.232,.017,'brass',16)
    s.cyl((0,0,z+.044),.231,.058,'vinyl',16,.208)


def tables(s):
    s.group('Coffee • window seats')
    s.part('Corner two top')
    side_table(s,-6.252,1.153,.475)
    cup(s,-6.55,1.063,.977,'viridian',-1)
    cup(s,-5.967,1.165,.977,'bone',1)
    s.cyl((-6.229,1.064,.989),.125,.024,'linen',18,.135)
    pastry(s,-6.235,1.087,1.001,0)
    s.tube((-6.38,.963,.986),(-6.155,.913,.986),.005,'steel')
    s.oval((-6.159,.913,.986),(.03,.015,.004),'steel',(0,0,-.214))
    plant(s,-6.302,1.458,.977,.235,'clay')
    s.box((-6.095,1.445,1.04),(.123,.093,.126),'walnut',bevel=.008)
    s.box((-6.095,1.445,1.112),(.091,.036,.072),'linen')
    chair(s,-6.959,1.177,pi/2-.095)
    chair(s,-5.534,1.218,-pi/2+.123)
    s.part('Daybreak landing')
    s.box((-3.066,.452,1.107),(2.88,.478,.093),'oak',bevel=.019)
    s.box((-3.066,.452,1.045),(2.843,.425,.043),'walnut')
    for x in (-4.24,-1.925):
        s.tube((x,.54,.19),(x,.54,1.03),.03,'oxide')
        s.tube((x,.474,.19),(x,.474,.233),.093,'brass')
    plant(s,-1.881,.452,1.154,.38,'jade')
    s.box((-3.943,.43,1.172),(.327,.227,.036),'marine',(0,0,.12))
    s.box((-3.943,.43,1.2),(.302,.211,.025),'linen',(0,0,-.108))
    cup(s,-3.53,.438,1.154,'clay')
    chair(s,-3.84,1.016,0,True)
    chair(s,-2.55,1.016,0,True)
    s.part('Nook')
    side_table(s,.587,2.859,.402)
    plant(s,.588,3.096,.977,.3,'jade')
    chair(s,.582,2.238,pi)
    chair(s,.582,3.497,0)
    s.part('Back corner seating')
    side_table(s,-7.092,4.666,.413)
    plant(s,-7.254,4.619,.977,.285,'jade')
    chair(s,-7.08,4.029,pi)
    chair(s,-7.08,5.305,0)
    s.part('Greenery')
    plant(s,-7.272,2.818,.19,1.53,'clay')
    plant(s,-7.404,6.23,.19,1.387,'teal')
    plant(s,.887,4.737,.19,1.303,'jade')
    for x in (-5.66,-4.597,-3.384):
        chair(s,x,2.814,pi,True)


def lamps(s):
    s.group('Coffee • pools of light')
    for i,(x,y,z) in enumerate([(-6.255,1.154,2.372),(-3.912,.619,2.499),(-2.136,.619,2.499),
                               (-5.695,3.314,2.649),(-3.502,3.314,2.649),(-1.305,3.314,2.649),
                               (.572,2.859,2.386),(-7.115,4.666,2.542)]):
        s.part('Pendant %02d'%(i+1),(x,y,z))
        s.cyl((0,0,3.95-z),.095,.08,'oxide')
        s.tube((0,0,.394),(0,0,3.96-z),.012,'jet')
        s.cyl((0,0,.396),.051,.118,'brass')
        s.cyl((0,0,.311),.087,.072,'oxide',12,.071)
        s.rings([(.04,.247,.247),(.077,.231,.231),(.22,.176,.176),(.28,.09,.09)],
                'silk',16,pi/16)
        s.cyl((0,0,.038),.252,.024,'brass',16)
        s.cyl((0,0,.022),.226,.012,'milk',16)
        s.cyl((0,0,.161),.211,.022,'brass',16,.205)
        s.cyl((0,0,.263),.129,.027,'teal',16,.103)
        for j in range(8):
            u,v=cos(tau*j/8+pi/16),sin(tau*j/8+pi/16)
            s.path([(.248*u,.248*v,.04),(.179*u,.179*v,.22),(.091*u,.091*v,.283)],.004,'brass')
        s.lamp('Pendant %02d'%(i+1),(0,0,-.019),'ffad5d',49 if i in (0,3,4) else 38,.535,(0,0,-1.5))
    s.part('Cove lights')
    for x in (-6.02,-3.31,-.807):
        s.box((x,6.79,3.696),(2.37,.16,.08),'oxide')
        s.box((x,6.79,3.645),(2.32,.124,.026),'milk')
        s.lamp('Work light',(x,6.79,3.586),'ffce92',71,1.98,(x,7.51,1.22))
    s.lamp('Amber bounce',(-5.63,1.867,3.072),'ffc885',63,2.4,(-6.008,1.326,1.06))
    s.lamp('Sidelight',(-6.676,4.61,2.937),'70dbc9',62,2,(-4.041,4.422,1.483))
    s.lamp('Service fill',(-2.96,2.758,3.125),'ffd592',76,1.91,(-3.336,4.52,1.333))
    s.lamp('Print wash',(.141,3.142,3.53),'ff9863',47,1.22,(1.35,3.55,2.19))
