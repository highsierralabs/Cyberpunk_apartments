"""Joinery, pastry counter, grinders, two-group espresso machine and stock."""
from math import sin, cos, tau
from .props import plant, cup, pastry


def counter(s):
    B, T = s.box, s.tube
    s.group('Coffee • front of house')
    for a,b,h in ((-6.412,-2.767,1.21),(-2.765,-.496,1.058)):
        s.part('Slatted island', ((a+b)/2,3.66,0))
        w=b-a
        B((0,0,.257),(w-.204,.66,.133),'oxide')
        B((0,0,(h+.201)*.5),(w-.136,.745,h-.306),'walnut',bevel=.02)
        n=round((w-.11)/.095)
        for i in range(n):
            B(((i-(n-1)*.5)*(w-.14)/n,-.382,(h+.153)/2),(.068,.048,h-.438),
              ('cedar','cherry','cherry','oak','cedar')[i%5])
        for u in (w/2-.071,-w/2+.071):
            B((u,-.031,(h+.191)*.5),(.067,.772,h-.313),'brass')
        for z in (.326,h-.146):
            B((0,-.389,z),(w-.088,.076,.057),'brass')
        B((0,-.415,h-.108),(w-.136,.036,.019),'honey')
        B((0,0,h-.061),(w,.922,.078),'oak',bevel=.018)
        B((0,0,h-.018),(w-.012,.912,.032),'walnut',bevel=.009)
        for i in range(6):
            B((0,(i-2.5)*.149,h-.004),(w-.067,.146,.008),'cherry' if i%3 else 'cedar')
        for j in range(3):
            u=(j-1)*(w-.197)/3
            B((u,.377,(h+.166)*.5),((w-.237)/3,.029,h-.469),'teal')
            B((u,.402,h-.292),(.224,.038,.028),'brass')
    s.part('Counter details')
    for x in (-6.113,-4.646,-3.009):
        T((x,3.319,.408),(x,3.123,.408),.024,'brass')
    T((-6.23,3.123,.408),(-2.917,3.123,.408),.027,'brass')
    B((-3.403,3.98,1.217),(.827,.257,.014),'marine',bevel=.005)
    for i in range(33):
        B((-3.795+i*.024,3.98,1.228),(.011,.237,.009),'jet')
    # Cup below the working hand. Heights here and in people are measured from the same mat.
    cup(s,-3.437,3.997,1.233,'bone',-1,True,False)
    cup(s,-3.136,3.522,1.21,'viridian')
    B((-3.594,3.511,1.224),(.316,.196,.028),'linen',(0,0,.124))
    B((-3.581,3.508,1.246),(.296,.179,.021),'paper',(0,0,.123))
    B((-3.59,3.506,1.259),(.042,.178,.008),'jade',(0,0,.123))
    plant(s,-6.142,3.467,1.21,.374,'jade')
    s.part('Checkout',(-.944,3.667,1.058))
    B((.068,.046,.026),(.39,.351,.052),'oxide',bevel=.012)
    T((.068,.03,.047),(.068,.082,.244),.047,'jet')
    B((.068,.078,.25),(.44,.062,.305),'oxide',(.304,0,0),.018)
    B((.068,.114,.262),(.39,.012,.264),'marine',(.304,0,0))
    for j in range(4):
        for i in range(5):
            B((-.084+i*.075,.148-j*.018,.179+j*.055),(.062,.007,.042),
              ('teal','jade','rust','dial','teal')[(i+j)%5],(.304,0,0))
    s.text('KOI+PAY',(.068,.019,.284),.078,'mint')
    B((0,-.273,.025),(.173,.26,.05),'jet',bevel=.011)
    B((0,-.307,.056),(.151,.13,.016),'teal')
    for i in range(3):
        for j in range(3):
            B(((i-1)*.046,-.348+.04*j,.069),(.032,.026,.011),'linen')
    B((0,-.204,.057),(.138,.055,.019),'mint')
    s.part('Counter sign',(-2.137,3.203,.736))
    B((0,0,0),(1.194,.045,.363),'oxide',bevel=.015)
    s.text('O R D E R   H E R E',(0,-.033,.025),.112,'milk')
    B((0,-.029,-.091),(.83,.01,.012),'flame')


def espresso(s):
    s.group('Coffee • espresso works')
    s.part('Twin boiler',(-4.714,3.665,1.21))
    B,T=s.box,s.tube
    for x in (-.479,.479):
        for y in (-.24,.245):
            s.cyl((x,y,.048),.053,.096,'jet')
            s.cyl((x,y,.033),.052,.025,'brass')
    B((0,0,.125),(1.17,.639,.092),'steel',bevel=.027)
    B((0,-.165,.352),(1.178,.322,.439),'lacquer',bevel=.054)
    B((0,.038,.316),(1.007,.088,.341),'steel',bevel=.026)
    B((0,.048,.513),(1.19,.522,.17),'persimmon',bevel=.046)
    B((0,.007,.604),(1.207,.576,.035),'steel',bevel=.011)
    for x in (-.55,.55):
        B((x,.005,.335),(.101,.559,.479),'lacquer',bevel=.038)
        B((x,.276,.325),(.078,.046,.282),'brass',bevel=.016)
        for j in range(8):
            B((x*1.094,-.129+j*.045,.326),(.015,.021,.177),'jet')
        T((x,-.237,.62),(x,-.237,.681),.012,'steel')
        T((x,.221,.62),(x,.221,.681),.012,'steel')
        T((x,-.239,.681),(x,.224,.681),.011,'steel')
    for y in (-.238,.224):
        T((-.55,y,.681),(.55,y,.681),.011,'steel')
    B((0,-.328,.345),(1.083,.042,.302),'persimmon',bevel=.016)
    B((0,-.354,.352),(.997,.019,.225),'lacquer',bevel=.007)
    for j in (-1,1):
        T((-.535,-.348,.344+j*.128),(.535,-.348,.344+j*.128),.013,'steel')
        for i in range(4):
            B((j*(.329+.034*i),-.367,.348),(.015,.011,.133),'brass',(0,.131,0))
    s.text('S U R G E',(0,-.373,.365),.118,'paper',depth=.003)
    s.text('T W I N    /    0 2',(0,-.374,.284),.039,'gold')
    B((0,.197,.181),(.992,.243,.022),'jet')
    for i in range(35):
        B((-.465+i*.0275,.195,.195),(.014,.234,.009),'steel')
    B((0,.307,.519),(.997,.035,.12),'jet',bevel=.013)
    for x in (-.224,.224):
        # Dials, lamps, buttons, brass groups and portafilters point towards staff.
        T((x,.329,.519),(x,.356,.519),.051,'gold',n=16)
        T((x,.355,.519),(x,.36,.519),.042,'bone',n=16)
        T((x,.361,.519),(x+.023,.362,.542),.003,'lacquer')
        for j in (-1,1):
            for k in (1,2):
                u=x+j*(.038+k*.05)
                T((u,.324,.534),(u,.341,.534),.017,'mint' if k==1 else 'coral')
                B((u,.335,.488),(.032,.017,.012),'silver')
        s.cyl((x,.203,.414),.099,.055,'brass',16)
        s.cyl((x,.203,.377),.085,.035,'steel',16)
        s.cyl((x,.203,.354),.066,.021,'jet',16)
        T((x,.216,.373),(x+.04,.348,.386),.021,'steel')
        T((x+.04,.348,.386),(x+.072,.477,.393),.023,'jet',.032)
        T((x,.204,.353),(x,.204,.317),.018,'silver')
        cup(s,x,.203,.2,'bone',1,False,False)
    for j in (-1,1):
        x=j*.447
        s.path([(x,.204,.435),(x,.243,.376),(x+j*.032,.34,.323),(x+j*.037,.364,.217)],.014,'steel')
        T((x,.214,.405),(x,.263,.364),.02,'jet')
        T((j*.558,.302,.523),(j*.558,.371,.523),.051,'jet',.06,n=12)
        T((j*.558,.368,.523),(j*.558,.379,.523),.04,'gold')
    for i in range(6):
        for j in range(2):
            x,y=-.419+i*.164,-.092+j*.199
            for layer in range(1+(i%3!=1)):
                cup(s,x,y,.623+layer*.058,'bone' if i%2 else 'viridian',1,False,False)
    s.part('Burr grinder',(-5.716,3.758,1.21))
    B((0,0,.026),(.312,.438,.052),'oxide',bevel=.019)
    B((0,-.086,.247),(.26,.22,.41),'teal',bevel=.055)
    s.cyl((0,.006,.434),.157,.185,'jet',16)
    s.cyl((0,.006,.528),.164,.032,'brass',16)
    s.cyl((0,.006,.72),.081,.36,'fine glass',14,.189)
    s.cyl((0,.006,.655),.075,.21,'coffee',14,.136)
    for i in range(80):
        a=s.rng.uniform(0,tau)
        r=s.rng.uniform(.019,.128)
        s.oval((r*cos(a),r*sin(a)+.006,.759+s.rng.uniform(-.006,.019)),(.012,.018,.009),
               'leather' if i%3 else 'coffee',(0,.12,a),n=7,bands=4)
    s.cyl((0,.006,.902),.199,.026,'oxide',16)
    s.cyl((0,.006,.92),.109,.021,'brass',16)
    s.cyl((0,.131,.319),.066,.095,'silver',12,.076)
    s.cyl((0,.127,.215),.044,.111,'jet',12,.061)
    for i in range(3):
        T((-.059+i*.059,.142,.462),(-.059+i*.059,.168,.462),.018,'mint' if i==1 else 'gold')
    for i in (-1,1):
        T((i*.054,.036,.131),(i*.054,.193,.131),.012,'steel')


def vitrine(s):
    s.group('Coffee • pastry case')
    s.part('Warm cabinet',(-2.062,3.652,1.058))
    B,T=s.box,s.tube
    B((0,0,.061),(1.291,.726,.122),'oxide',bevel=.024)
    B((0,-.369,.061),(1.216,.018,.067),'brass')
    B((0,0,.719),(1.292,.732,.046),'teal',bevel=.015)
    for d in (-1,1):
        B((d*.62,0,.402),(.018,.698,.584),'fine glass')
        B((0,d*.345,.402),(1.246,.014,.584),'fine glass')
        for j in (-1,1):
            B((d*.623,j*.348,.406),(.035,.039,.607),'brass')
        B((0,d*.298,.685),(1.211,.035,.017),'milk')
    for level in range(3):
        z=.129+level*.188
        B((0,0,z),(1.233,.653,.023),'brass')
        for col in range(3):
            x=(col-1)*.395
            B((x,0,z+.018),(.361,.538,.021),'walnut')
            B((x,0,z+.032),(.345,.52,.008),'linen')
            for j in range(3):
                for i in (-1,1):
                    pastry(s,x+i*.085,(j-1)*.162,z+.038,(col+level)%3)
            B((x,-.281,z+.069),(.237,.021,.073),'oxide',(-.21,0,0))
            s.text(('BUTTER   4','BERRY   6','COCOA   5')[(col+level)%3],(x,-.305,z+.071),.0315,'paper')
    s.lamp('Pastry warmer',(0,-.103,.651),'ffbc70',6,.75,(0,-.05,.16))
    for i in range(3):
        for j in range(5-i):
            s.cyl((-.438+i*.184,-.014,.753+j*.017),.074,.02,'bone',18,.085)
    plant(s,.395,-.006,.741,.317,'clay')



def back_bar(s):
    s.group('Coffee • roastery wall')
    B, T = s.box, s.tube
    s.part('Cold storage')
    B((-3.328,7.376,.612),(8.023,.766,.843),'oxide',bevel=.041)
    B((-3.328,7.321,1.062),(8.108,.873,.09),'oak',bevel=.026)
    B((-3.328,6.891,1.01),(8.088,.03,.027),'brass')
    for j in range(12):
        x=-6.961+j*.661
        B((x,6.985,.631),(.63,.049,.637),'teal',bevel=.016)
        B((x,6.949,.854),(.295,.037,.028),'brass')
        if j in (1,2,7):
            for i in range(6):
                B((x,6.954,.437+i*.038),(.507,.02,.015),'oxide')
    s.part('Blackboard')
    for x, heading, rows in (
        (-4.226,'C O F F E E',[('Espresso','04'),('Long black','05'),('Flat white','06'),('Cloud latte','07')]),
        (-2.135,'N I G H T   B A R',[('Yuzu tonic','07'),('Plum soda','05'),('Cold brew','06'),('Black sesame','08')])):
        B((x,7.635,2.611),(2.039,.182,1.475),'walnut',bevel=.036)
        B((x,7.532,2.611),(1.968,.043,1.406),'gold')
        B((x,7.495,2.611),(1.919,.032,1.356),'oxide')
        s.text(heading,(x,7.471,3.045),.184,'silk')
        for z in (2.901,2.041):
            B((x,7.471,z),(1.701,.012,.009),'gold')
        for i,(item,price) in enumerate(rows):
            z=2.758-i*.199
            s.text(item,(x-.824,7.467,z),.145,'paper',align='LEFT')
            s.text(price,(x+.824,7.467,z),.144,'honey',align='RIGHT')
            for j in range(5):
                B((x+.238+j*.072,7.467,z-.025),(.013,.006,.013),'gold')
        for sign in (-1,1):
            T((x+sign*.626,7.651,3.323),(x+sign*.626,7.185,3.43),.023,'brass')
        B((x,7.184,3.443),(1.618,.117,.113),'teal')
        B((x,7.183,3.384),(1.572,.084,.026),'milk')
        s.lamp('Menu wash',(x,7.18,3.334),'ffce91',18,1.313,(x,7.55,2.36))
    s.part('Filter station')
    for j in range(3):
        x=-4.609+j*.467
        s.cyl((x,7.184,1.127),.167,.04,'jet')
        s.cyl((x,7.184,1.248),.126,.21,'fine glass',12,.082)
        s.cyl((x,7.184,1.207),.122,.112,'coffee',12,.095)
        s.cyl((x,7.184,1.359),.086,.023,'brass')
        s.cyl((x,7.184,1.477),.044,.187,'bone',12,.128)
        s.path([(x+.093,7.181,1.327),(x+.174,7.181,1.342),(x+.182,7.181,1.231),
                (x+.129,7.181,1.213)],.014,'jet')
    B((-2.638,7.199,1.106),(1.05,.414,.025),'steel')
    B((-2.638,7.199,1.121),(.961,.358,.009),'jet')
    s.path([(-2.624,7.466,1.11),(-2.624,7.466,1.478),(-2.624,7.348,1.544),
            (-2.624,7.216,1.501),(-2.624,7.216,1.404)],.022,'steel')
    for col,(x,w) in enumerate(((-6.378,1.891),(.047,1.758))):
        s.part('Syrups and single origins')
        for level in range(4):
            z=1.11+level*.549
            if level:
                B((x,7.522,z-.045),(w,.425,.082),'oak',bevel=.013)
                B((x,7.315,z-.042),(w,.024,.045),'brass')
                B((x,7.366,z-.097),(w-.087,.039,.018),'silk')
            if level==3:
                plant(s,x-.517,7.497,z,.526,'clay')
                plant(s,x+.459,7.502,z,.65,'oxide')
            for i in range(7):
                if level==3 and i not in (2,3,4):
                    continue
                u=x+(i-3)*.229
                v=7.419 if level else 7.242
                h=s.rng.uniform(.222,.339)
                if level==1 or (level==3 and col):
                    m=('clay','teal','linen','rust','oxide','marine','cherry')[i]
                    B((u,v,z+h*.5),(.176,.181,h),m,bevel=.018)
                    B((u,v,z+h),(.18,.061,.055),m)
                    B((u,v-.094,z+h*.52),(.116,.009,.11),'paper')
                    T((u,v-.104,z+h*.573),(u,v-.106,z+h*.573),.023,'persimmon',n=8)
                    s.text(('DUSK','KITE','MIST','JADE','HILL','NOON','TIDE')[i],
                           (u,v-.104,z+h*.432),.023,'jet',depth=.0008)
                else:
                    m=('viridian','leather','lacquer','clay','teal','viridian','leather')[i]
                    s.rings([(0,.069,.069),(.023,.076,.076),(h*.74,.076,.076),
                             (h*.82,.033,.033),(h,.031,.031)],m,12,offset=(u,v,z))
                    s.cyl((u,v,z+h),.035,.052,'brass')
                    s.cyl((u,v,z+h*.445),.077,.104,'linen')
                    s.cyl((u,v,z+h*.489),.078,.016,'teal' if i%2 else 'rust')
                    s.oval((u,v-.077,z+h*.409),(.008,.003,.013),'leather',(0,.57,0),n=8,bands=4)
    s.part('Dessert boxes')
    for j in range(4):
        for i in range(3-j%3):
            B((-1.868+j*.24,7.32,1.158+i*.101),(.228,.334,.094),'linen',bevel=.01)
            B((-1.868+j*.24,7.321,1.162+i*.101),(.043,.339,.103),'lacquer')
    plant(s,-5.14,7.301,1.107,.577,'teal')
