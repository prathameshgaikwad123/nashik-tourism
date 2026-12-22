from PIL import Image
from concurrent.futures import ThreadPoolExecutor as X
m=Image.open('map.png');J=[]
J.append((m.resize((1000,633),3),'s',70));J.append((m.resize((3000,1900),3),'m',80))
for y in range(4):
    for x in range(4):J.append((m.crop((x*1500,y*950,x*1500+1500,y*950+950)),f'h{y}{x}',80))
T=dict(ramkund=(1795,775,520),kushavarta=(300,1140,430),trimbak=(478,840,480),kalaram=(2170,610,470),sita=(2365,600,260),naro=(2055,940,280),kapal=(1660,480,270),sadhu=(2570,850,480),brahma=(410,480,700),anjan=(890,1270,460),caves=(1370,1555,400),fall=(1330,590,230),dam=(1050,460,440),sula=(1130,850,470),station=(2190,1500,440),bus=(1430,1070,360),air=(2610,375,430),procession=(2280,905,330),road=(1330,1430,420))
for k,(x,y,w) in T.items():
    h=w*.62;J.append((m.crop([int(2*v) for v in(max(0,x-w/2),y-h/2,max(0,x-w/2)+w,y+h/2)]).resize((640,397),3),'t-'+k,80))
def sv(j):j[0].save(f'site/img/{j[1]}.webp',quality=j[2],method=5)
with X(4) as e:list(e.map(sv,J))
m.resize((1800,1140),3).save('s.png')
