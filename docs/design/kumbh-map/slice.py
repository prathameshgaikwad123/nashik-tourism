from PIL import Image
from concurrent.futures import ThreadPoolExecutor as X
import json,sys
if sys.argv[1:]==['pan']: # Panchavati: screen tiles and small pictures, day only (slice-night.py cuts the night)
    m=Image.open('pan.png');J=[(m.resize((2400,1933),3),'pm',76)]
    J+=[(m.crop((x*1800,y*1450,x*1800+1800,y*1450+1450)).resize((900,725),3),f'p{y}{x}',78) for y in range(4) for x in range(4)]
    for k,(x,y,w) in dict(ram=(1268,1000,330),gan=(1270,762,200),dut=(1089,830,96),gnd=(1322,872,130),chk=(1162,868,110),ghat=(1400,1330,420),kap=(1466,745,220),pat=(1481,665,180),bal=(1235,648,190),gor=(1516,862,200),kar=(1843,980,200),kal=(1983,1085,330),sit=(2224,900,230),san=(1506,1368,180),nar=(1494,1455,230),sun=(663,775,260),bha=(1095,2432,240),tal=(2706,2584,260)).items():
        h=w*.62;J.append((m.crop([int(2*v) for v in(x-w/2,y-h/2,x+w/2,y+h/2)]).resize((640,397),3),'t-p-'+k,80))
    with X(4) as e:list(e.map(lambda j:j[0].save(f'site/img/{j[1]}.webp',quality=j[2],method=5),J))
    sys.exit()
D=sys.argv[1:]==['district'];m=Image.open('district.png' if D else 'map.png');J=[]
if D:
    J+=[(m.resize((1200,967),3),'ds',70),(m.resize((3200,2578),3),'dm',78)]
    for y in range(4):
        for x in range(4):q=m.crop((x*1800,y*1450,x*1800+1800,y*1450+1450));J+=[(q.resize((900,725),3),f'd{y}{x}',78),(q,f'../../print/d{y}{x}',90)]
    T=dict(sapta=(1532,1148,220),dhodap=(1721,1145,200),chandwad=(2148,1323,200),salher=(1558,460,230),mangi=(1842,300,230),gondesh=(1666,2196,200),yeola=(2530,1895,180),onion=(2118,1680,190),birds=(1905,1930,190),blackbuck=(2900,1695,190),igat=(850,2540,230),tringal=(790,2445,190),ramshej=(1258,1688,170),manmad=(2470,1430,240),anj=(874,2110,160),sinnar=(1650,2300,200),hatgad=(1249,850,190),galna=(2669,390,190),malegaon=(2672,800,190),bhivtas=(905,1085,190),pillar=(635,1378,170),nastan=(3160,1296,180),kanchana=(1868,1180,200),dugar=(655,2056,180),coin=(939,2062,150))
    for k,(x,y,w) in T.items():
        h=w*.62;J.append((m.crop([int(2*v) for v in(x-w/2,y-h/2,x+w/2,y+h/2)]).resize((640,397),3),'t-'+k,80))
else:
    J.append((m.resize((1367,760),3),'s',70));J.append((m.resize((3300,1835),3),'m',80))
    for y in range(4):
        for x in range(4):q=m.crop((x*2050,y*1140,x*2050+2050,y*1140+1140));J+=[(q.resize((1025,570),3),f'h{y}{x}',80),(q,f'../../print/h{y}{x}',90)]
    T=dict(ramkund=(2205,905,500),kushavarta=(280,1278,330),trimbak=(530,1265,380),kalaram=(2580,810,430),sita=(2760,757,250),naro=(2475,1060,260),kapal=(2442,695,250),sadhu=(2675,1135,330),brahma=(270,1555,440),anjan=(705,1430,300),caves=(1830,1855,400),fall=(1500,880,230),dam=(940,740,440),sula=(950,1070,400),station=(2660,1640,400),bus=(1920,1215,360),air=(2990,190,430),procession=(2540,1000,300),road=(1590,1880,420),phalke=(1925,1690,300),artillery=(2296,1862,260),sarva=(2742,1245,240))
    for k,(x,y,w) in T.items():
        x+=800
        h=w*.62;J.append((m.crop([int(2*v) for v in(max(0,x-w/2),y-h/2,max(0,x-w/2)+w,y+h/2)]).resize((640,397),3),'t-'+k,80))
    for k,x,y in json.load(open('finds.json')):
        x+=800;J.append((m.crop([int(2*v) for v in(x-78,y-66,x+78,y+38)]).resize((468,312),3),'f-'+k,80))
# print/ holds the full-quality art that is sold. It is ignored by git and belongs only in the private bucket.
import os;os.makedirs('print',exist_ok=True)
def sv(j):j[0].save(f'site/img/{j[1]}.webp',quality=j[2],method=5)
with X(4) as e:list(e.map(sv,J))
m.resize((1800,1450) if D else (1815,1009),3).save('ds.png' if D else 's.png')
