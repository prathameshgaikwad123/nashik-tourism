from PIL import Image
from concurrent.futures import ThreadPoolExecutor as X
import sys
D=sys.argv[1:]==['district'];m=Image.open('district.png' if D else 'map.png');J=[]
if D:
    J+=[(m.resize((1200,967),3),'ds',70),(m.resize((3200,2578),3),'dm',78)]
    for y in range(4):
        for x in range(4):q=m.crop((x*1800,y*1450,x*1800+1800,y*1450+1450));J+=[(q.resize((900,725),3),f'd{y}{x}',78),(q,f'../../print/d{y}{x}',90)]
    T=dict(sapta=(1490,1135,230),dhodap=(1721,1145,200),chandwad=(2119,1305,200),salher=(1558,460,230),mangi=(1842,300,230),gondesh=(1690,2215,230),yeola=(2590,1900,200),onion=(2118,1680,190),birds=(1905,1930,190),blackbuck=(2900,1695,190),igat=(880,2560,230),tringal=(790,2445,190),ramshej=(1222,1705,190),manmad=(2470,1430,240),anj=(905,2105,190),sinnar=(1650,2300,200),hatgad=(1215,850,190),galna=(2669,390,190),malegaon=(2580,880,210),bhivtas=(905,1085,190),pillar=(635,1378,170),nastan=(3110,1240,180),kanchana=(1868,1180,200))
    for k,(x,y,w) in T.items():
        h=w*.62;J.append((m.crop([int(2*v) for v in(x-w/2,y-h/2,x+w/2,y+h/2)]).resize((640,397),3),'t-'+k,80))
else:
    J.append((m.resize((1367,760),3),'s',70));J.append((m.resize((3300,1835),3),'m',80))
    for y in range(4):
        for x in range(4):q=m.crop((x*2050,y*1140,x*2050+2050,y*1140+1140));J+=[(q.resize((1025,570),3),f'h{y}{x}',80),(q,f'../../print/h{y}{x}',90)]
    T=dict(ramkund=(2205,905,500),kushavarta=(505,1555,330),trimbak=(530,1265,380),kalaram=(2580,810,430),sita=(2788,835,250),naro=(2475,1060,260),kapal=(1985,750,250),sadhu=(2675,1135,330),brahma=(280,1365,470),anjan=(705,1430,300),caves=(1830,1855,400),fall=(1500,880,230),dam=(940,740,440),sula=(950,1070,400),station=(2745,1670,420),bus=(1920,1215,360),air=(2990,190,430),procession=(2540,1000,300),road=(1590,1880,420))
    for k,(x,y,w) in T.items():
        x+=800
        h=w*.62;J.append((m.crop([int(2*v) for v in(max(0,x-w/2),y-h/2,max(0,x-w/2)+w,y+h/2)]).resize((640,397),3),'t-'+k,80))
# print/ holds the full-quality art that is sold. It is ignored by git and belongs only in the private bucket.
import os;os.makedirs('print',exist_ok=True)
def sv(j):j[0].save(f'site/img/{j[1]}.webp',quality=j[2],method=5)
with X(4) as e:list(e.map(sv,J))
m.resize((1800,1450) if D else (1815,1009),3).save('ds.png' if D else 's.png')
