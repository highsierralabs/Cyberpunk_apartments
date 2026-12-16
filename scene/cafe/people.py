"""Original posed low-poly figures. Local front is -Y, floor is z=.19 in the shop."""
from math import sin, cos, pi, tau
from mathutils import Matrix, Vector


def head(s, style, skin, base, tilt=.08, turn=0, roll=0):
    """Sculpted planar chin, cheeks and crown. Base sits near the center of the skull."""
    old = s.matrix
    s.matrix = (old @ Matrix.Translation(base) @ Matrix.Rotation(turn,4,'Z')
                @ Matrix.Rotation(tilt,4,'X') @ Matrix.Rotation(roll,4,'Y'))
    O, T, P, B = s.oval, s.tube, s.path, s.box
    hair = {'server':'hair','reader':'hair','music':'copper','walk':'indigo'}[style]
    lip = 'cocoa' if skin=='umber' else 'mouth'
    shadow = 'cocoa' if skin=='umber' else 'blush'
    s.rings([(-.151,.049,.052,0,-.044),(-.134,.075,.079,0,-.029),
             (-.089,.101,.101,0,-.014),(-.035,.123,.121,0,-.004),(.021,.123,.13),
             (.094,.109,.121,0,.006),(.132,.075,.082,0,.008),(.154,.028,.033,0,.009)],
             skin,16,pi/16)
    for d in (-1,1):
        O((d*.119,.001,-.036),(.022,.031,.042),skin,n=9)
        O((d*.135,-.004,-.037),(.008,.017,.026),shadow,n=8)
        x=d*.052
        # Inset dark eyes under a slightly angled brow, with one reflected pixel.
        y=-.116
        O((x,y,-.026),(.022,.008,.0115),'hair',(0,-d*.095,d*.355),n=9,bands=4)
        O((x-.004,y-.007,-.024),(.003,.002,.003),'paper',n=6,bands=4)
        P([(d*.025,-.128,.001),(d*.056,-.12,.012),(d*.082,-.097,.006)],.0057,
          'plum' if hair=='copper' else hair,n=6)
        if style in ('server','music'):
            T((d*.067,-.116,-.023),(d*.083,-.105,-.017),.004,'hair',.001)
            O((d*.074,-.097,-.054),(.021,.005,.008),'blush',(0,0,d*.63),n=8,bands=4)
    # Short triangular bridge with a darker nose plane under it.
    s.mesh([(-.016,-.119,-.063),(.016,-.119,-.063),(0,-.128,-.008),
            (0,-.148,-.058),(0,-.127,-.069)],
           [(0,3,2),(3,1,2),(0,4,3),(3,4,1)],skin)
    if style=='reader':
        P([(-.031,-.107,-.086),(0,-.116,-.096),(.029,-.108,-.085)],.005,lip)
        P([(-.022,-.112,-.088),(0,-.118,-.091),(.023,-.112,-.087)],.0026,'linen')
    else:
        P([(-.025,-.11,-.092),(-.004,-.117,-.096),(.014,-.115,-.094),
           (.027,-.11,-.09)],.0035,lip,n=6)
    # Hair volume behind the ear plane and a fitted upper cap.
    O((0,.062,.018),(.133,.109,.151),hair,n=14,bands=7)
    s.rings([(.035,.131,.139,0,.005),(.075,.133,.144,0,.005),
             (.127,.113,.12,0,.009),(.166,.07,.076,0,.01),(.176,.028,.033,0,.011)],hair,14)
    if style=='server':
        O((-.017,.143,.147),(.086,.08,.08),'hair',(.23,.11,0))
        O((-.004,.14,.177),(.069,.075,.057),'plum',(.4,0,0))
        T((-.059,.101,.119),(.05,.14,.143),.042,'rust')
        T((-.102,.173,.16),(.113,.126,.21),.008,'gold',.004)
        for d in (-1,1):
            O((d*.111,-.054,.009),(.022,.035,.082),hair,(.12,.16*d,0))
            O((d*.134,-.008,-.064),(.011,.01,.012),'gold',n=8)
            s.halo((d*.139,-.008,-.085),.019,.004,'gold','Y',10)
        for i in range(6):
            x=-.087+i*.033
            O((x,-.105+.038*abs(x)/.091,.068),(.042,.036,.065),hair,(-.2,.426,.05))
        s.rings([(.046,.139,.149),(.081,.14,.151)],'teal',14,offset=(0,.007,0),caps=False)
        s.rings([(.052,.14,.15),(.059,.141,.152)],'gold',14,offset=(0,.007,0),caps=False)
        B((.052,-.136,.065),(.025,.009,.025),'milk',(0,.786,.32))
    elif style=='reader':
        # Sculpted curly crop, trimmed beard, round brass spectacles.
        for i in range(13):
            a=tau*i/13
            O((.101*cos(a),.122*sin(a),.105+.014*cos(i*2.34)),(.045,.041,.051),hair,n=8,bands=5)
        for i in range(7):
            a=tau*i/7
            O((.057*cos(a),.059*sin(a),.157),(.053,.052,.048),hair,n=8,bands=5)
        O((0,-.057,-.131),(.078,.058,.035),'hair',n=12)
        for d in (-1,1):
            P([(d*.119,-.04,.056),(d*.115,-.036,-.062),(d*.091,-.067,-.104),
               (d*.05,-.088,-.125)],.017,'hair')
            x=d*.056
            s.halo((x,-.138,-.023),.04,.0039,'brass','Y',16)
            T((d*.095,-.137,-.02),(d*.131,.007,-.007),.004,'brass')
        T((-.016,-.14,-.019),(.016,-.14,-.019),.0033,'gold')
    elif style=='music':
        s.rings([(-.181,.151,.095,0,.092),(-.11,.146,.122,0,.081),
                 (.044,.127,.112,0,.051),(.112,.095,.097,0,.035)],'copper',14)
        for j in range(-3,4):
            O((j*.037,-.108+.0063*j*j,.078),(.033,.039,.069-abs(j)*.005),
              'copper',(-.12,-.28,.065*j),n=9)
        for d in (-1,1):
            O((d*.113,-.033,-.041),(.03,.066,.133),'copper',(.085,-.117*d,0))
            T((d*.121,-.007,-.016),(d*.158,-.007,-.016),.071,'jet',n=14)
            T((d*.155,-.007,-.016),(d*.169,-.007,-.016),.061,'teal',n=14)
            T((d*.168,-.007,-.016),(d*.175,-.007,-.016),.047,'gold',n=14)
            T((d*.173,-.007,-.016),(d*.178,-.007,-.016),.038,'oxide',n=14)
            T((d*.178,-.007,-.016),(d*.18,-.007,-.016),.017,'mint',n=10)
        P([(.155*cos(pi*i/10),.006,.018+.171*sin(pi*i/10)) for i in range(11)],.014,'oxide')
    else:
        for j in range(8):
            a=tau*j/8
            O((.111*cos(a),.112*sin(a),.041),(.041,.043,.07),'hair',n=8,bands=5)
        s.rings([(.055,.151,.156),(.126,.143,.153),(.18,.103,.119),(.206,.056,.058)],'rust',12)
        s.cyl((0,0,.066),.158,.047,'saffron')
    s.matrix=old


def shoes(s, ankle, m='leather', floor=.19, yaw=0, stride=0):
    x,y,z=ankle
    old=s.matrix
    s.matrix=old @ Matrix.Translation((x,y,floor)) @ Matrix.Rotation(yaw,4,'Z')
    if stride:
        lift = (.18 if stride>0 else .094)*abs(sin(stride))
        s.matrix = s.matrix @ Matrix.Translation((0,0,lift)) @ Matrix.Rotation(stride,4,'X')
    s.rings([(0,.066,.136,0,-.043),(.03,.07,.139,0,-.043),(.045,.069,.136,0,-.043)],
            'jet',12)
    s.rings([(.038,.065,.131,0,-.043),(.071,.065,.124,0,-.04),
             (.102,.063,.091,0,-.012),(.132,.056,.066),(.167,.052,.059)],m,12)
    for i in range(3):
        s.tube((-.036,-.102+i*.014,.096+i*.012),(.036,-.102+i*.014,.096+i*.012),.005,'linen')
    s.matrix=old


def seated_legs(s, style):
    m = 'denim' if style=='reader' else 'indigo'
    for d in (-1,1):
        hip=(d*.092,-.015,.764)
        knee=(d*.123,-.391,.717)
        ankle=(d*.132,-.322+.081*d,.309)
        s.tube(hip,knee,.098,m,.081,10)
        s.oval(knee,(.082,.078,.078),m,n=10)
        s.tube(knee,ankle,.074,m,.05,10)
        s.cyl((ankle[0],ankle[1],.377),.059,.049,'marine' if style=='reader' else 'rust')
        shoes(s,ankle,'leather' if style=='reader' else 'teal',yaw=d*.126)


def arm(s, shoulder, elbow, wrist, coat, skin, short=False):
    T, O = s.tube, s.oval
    O(shoulder,(.079,.083,.087),coat,n=10,bands=5)
    T(shoulder,elbow,.083,coat,.065,10)
    O(elbow,(.066,.069,.067),coat,n=10,bands=5)
    e,w=Vector(elbow),Vector(wrist)
    t=.217 if short else .835
    a=e.lerp(w,t)
    T(e,a,.068,coat,.06 if short else .052,10)
    T(a,w,.046 if short else .038,skin,.032,10)
    T(e.lerp(w,t-.072),e.lerp(w,t+.086),.067 if short else .055,
      'linen' if short else ('marine' if coat=='turquoise' else 'rust'),.063 if short else .052,10)


def hand(s, wrist, knuckle, fingers, thumb, skin, spread=(.012,0,0)):
    """Tapered palm, folded fingers and thumb. Spread runs across the knuckles."""
    a,b,c=map(Vector,(wrist,knuckle,fingers))
    w=Vector(spread).normalized()*.015
    # Flatten the palm across the grip and leave space between distal joints.
    s.tube(a,a.lerp(b,.63),.028,skin,.025,n=10)
    for j in range(4):
        offset=w*(j-1.5)
        p=b+offset
        q=c+offset*1.04+(b-c)*(.083*abs(1.33-j))
        hinge=p.lerp(q,.51)+((b-a).normalized()-(c-b).normalized())*.008
        s.tube(a.lerp(b,.34)+offset*.63,p,.015,skin,.0104,n=8)
        s.oval(p,(.0105,)*3,skin,n=8,bands=5)
        s.tube(p,hinge,.0088,skin,.0073,n=7)
        s.tube(hinge,q,.0075,skin,.0058,n=7)
        s.oval(q,(.0059,)*3,skin,n=7,bands=4)
    mid=a.lerp(Vector(thumb),.68)+(a-b)*.05
    s.tube(a.lerp(b,.29),mid,.016,skin,.012)
    s.oval(mid,(.012,)*3,skin,n=8,bands=5)
    s.tube(mid,thumb,.012,skin,.0092)
    s.oval(thumb,(.0094,)*3,skin,n=7,bands=4)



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
    head(s,'server','peach',(0,-.158,1.817),.353,.194,-.077)
    # Left hand steadies a cup on the ribbed drip mat.
    wrist=(-.144,-.345,1.317)
    arm(s,(-.197,-.075,1.531),(-.273,-.135,1.301),wrist,'linen','peach',True)
    hand(s,wrist,(-.092,-.392,1.286),(-.065,-.422,1.269),(-.053,-.383,1.297),
         'peach',(0,-.006,.01))
    T((-.17,-.302,1.314),(-.154,-.331,1.316),.042,'teal')
    O((-.17,-.315,1.355),(.021,.028,.009),'gold',n=10)
    # Right hand tips a brushed pitcher towards the center of the cup.
    wrist=(.269,-.34,1.481)
    arm(s,(.191,-.075,1.537),(.303,-.135,1.284),wrist,'linen','peach',True)
    # The line of knuckles follows the sloping jug handle, just in front of it.
    hand(s,wrist,(.237,-.424,1.53),(.199,-.421,1.508),(.193,-.382,1.537),
         'peach',(-.009,0,.011))
    old=s.matrix
    s.matrix=old @ Matrix.Translation((.128,-.402,1.441)) @ Matrix.Rotation(-.614,4,'Y')
    s.rings([(-.083,.069,.069),(-.07,.075,.075),(.026,.069,.069),
             (.077,.063,.063),(.077,.057,.057),(-.062,.062,.062)],'steel',16)
    s.cyl((0,0,.057),.059,.007,'bone',16)
    s.mesh([(-.052,-.037,.076),(-.052,.037,.076),(-.066,0,.018),(-.101,0,.087)],
           [(0,2,3),(3,2,1),(3,1,0)],'silver')
    P([(.058,0,.061),(.113,0,.057),(.12,0,-.028),(.067,0,-.058)],.009,'silver')
    s.matrix=old
    T((-.004,-.402,1.455),(.003,-.402,1.296),.006,'bone',.004)


def patrons(s):
    s.group('Coffee • the corner conversation')
    for style, pos, rot, coat, skin in (
        ('reader',(-6.959,1.177,0),pi/2-.095,'saffron','umber'),
        ('music',(-5.534,1.218,0),-pi/2+.123,'turquoise','peach')):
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
            head(s,style,skin,(0,-.137,1.421),.108,.112,-.054)
            w=(-.157,-.307,1.063)
            arm(s,(-.214,-.054,1.16),(-.279,-.111,.941),w,coat,skin)
            hand(s,w,(-.111,-.352,1.038),(-.081,-.367,1.024),(-.085,-.332,1.062),skin,(0,0,.011))
            w=(.14,-.338,1.023)
            arm(s,(.213,-.064,1.161),(.278,-.126,.974),w,coat,skin)
            hand(s,w,(.107,-.394,1.027),(.087,-.444,1.003),(.074,-.38,1.025),skin)
        else:
            O((0,-.087,1.218),(.142,.134,.066),'rust',(.136,0,0))
            O((0,-.086,1.246),(.126,.119,.053),'saffron',(.121,0,0))
            P([(-.033,-.146,.807),(-.044,-.17,.973),(-.032,-.203,1.145),
               (-.063,-.191,1.201)],.009,'gold')
            T((.119,-.176,1.091),(.094,-.203,1.157),.012,'linen')
            head(s,style,skin,(0,-.152,1.411),.103,-.059,.118)
            # Far hand tucked under the jaw, near hand resting beside a phone.
            w=(-.132,-.305,1.273)
            arm(s,(-.194,-.062,1.153),(-.199,-.357,1.047),w,coat,skin)
            hand(s,w,(-.099,-.22,1.284),(-.104,-.209,1.338),(-.067,-.237,1.278),skin,(.012,0,0))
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
        knee=(d*.109,-.121+d*.166,.649)
        lift=.048 if d>0 else .006
        ankle=(d*.122,d*.317,.287+lift)
        T((d*.088,.014,1.021),knee,.101,'denim',.078)
        O(knee,(.078,.081,.078),'denim')
        T(knee,ankle,.074,'denim',.051)
        shoes(s,ankle,'jet',.15,d*.105,.268 if d>0 else -.064)
        T((d*.122,d*.317,.289+lift),(d*.121,d*.302-.009,.327+lift),.062,'rust')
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
    head(s,'walk','umber',(0,-.169,1.734),.188,.113,-.084)
    # Crossbody bag sits behind the swinging arm.
    P([(-.197,.101,1.023),(-.198,-.079,1.176),(.104,-.218,1.441),
       (.147,-.104,1.563),(.124,.164,1.513),(-.206,.207,1.101)],.023,'indigo')
    B((-.208,.181,1.044),(.166,.346,.31),'marine',(.124,.08,.115),.032)
    B((-.302,.171,1.086),(.05,.359,.191),'coat',(.124,.08,.115),.015)
    B((-.334,.171,1.028),(.017,.061,.08),'brass',(.124,.08,.115))
    B((-.335,.162,1.117),(.013,.216,.018),'dial',(.124,.08,.115))
    w=(-.341,.247,1.001)
    arm(s,(-.212,-.063,1.453),(-.311,.09,1.255),w,'wax','umber')
    hand(s,w,(-.35,.261,.935),(-.351,.236,.909),(-.342,.21,.936),'umber',(0,.011,0))
    w=(.199,-.289,1.364)
    arm(s,(.205,-.069,1.455),(.284,-.109,1.191),w,'wax','umber')
    hand(s,w,(.172,-.368,1.366),(.128,-.374,1.371),(.134,-.331,1.403),'umber',(0,0,.013))
    # The runner, stretchers, ferrule and a bound scalloped edge follow the same tilted shaft.
    old=s.matrix
    s.matrix=old @ Matrix.Translation((.143,-.361,1.367)) @ Matrix.Rotation(-.249,4,'X') @ Matrix.Rotation(-.105,4,'Y')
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
