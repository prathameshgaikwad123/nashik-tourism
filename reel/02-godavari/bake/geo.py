import json,math,shapefile,warnings
warnings.filterwarnings('ignore')
from shapely.geometry import shape,Polygon,MultiPolygon,LineString
from shapely.ops import unary_union,transform
R=6378137
def m(x,y,z=None): 
    import numpy as np
    return np.radians(x)*R,np.arcsinh(np.tan(np.radians(y)))*R
def polys(g): return list(g.geoms) if hasattr(g,'geoms') else [g]
def rings(g,tol,amin): return [[[round(a),round(b)] for a,b in p.simplify(tol).exterior.coords] for p in polys(g) if p.area>amin]
ind=json.load(open('dm/Country/india-composite.geojson'));fs=ind.get('features',[ind])
I=unary_union([transform(m,shape(f.get('geometry',f)).buffer(0)) for f in fs])
print('india',len(polys(I)),I.bounds)
mh=transform(m,shape(json.load(open('mh.json'))[0]['geojson']).buffer(0))
nk=transform(m,shape(json.load(open('nashik.json'))[0]['geojson']).buffer(0))
P=json.load(open('river_path.json'));rv=transform(m,LineString(P))
from shapely.geometry import Point
end=rv.project(Point(*m(74.93,19.70)))
sr=shapefile.Reader('dm/States/Admin2.shp',encoding='utf-8');names=[r[0] for r in sr.records()];print(len(names),names[:40])
st=[]
for s in sr.shapes():
    g=transform(m,shape(s.__geo_interface__).buffer(0));st+=rings(g,2500,4e9)
wat=json.load(open('ov_water.json'))['elements']
def rel(i):
    for e in json.load(open('gang.json'))['elements']:
        if e['type']=='relation' and e['id']==i:
            segs=[[(q['lon'],q['lat']) for q in w['geometry']] for w in e['members'] if w.get('role')=='outer' and 'geometry' in w]
            from shapely.ops import polygonize,linemerge
            return transform(m,max(polygonize(linemerge(segs) if len(segs)>1 else LineString(segs[0])),key=lambda p:p.area))
gang=rel(1924386);print('gangapur km2',gang.area/1e6/1.13)
big=sorted(((transform(m,Polygon([(q['lon'],q['lat']) for q in e['geometry']])).area/1e6,e['id'],e.get('tags',{}).get('name'),e['geometry'][0]) for e in wat if e['type']=='way' and len(e.get('geometry',[]))>3 and e['geometry'][0]['lon']>74),key=lambda a:-a[0])[:4];print(big)
for e in wat:
    if e['type']=='relation': print(e['id'],e.get('tags'),e.get('bounds'))
stops={}
for k,(lo,la) in dict(brahma=(73.5231592,19.9227441),kusha=(73.5276142,19.9327411),gang=(73.6802997,20.0355393),ram=(73.7924901,20.0072639),nandur=(74.1326891,20.0096727)).items():
    x,y=m(lo,la);p=Point(x,y);stops[k]=dict(x=round(float(x)),y=round(float(y)),s=round(rv.project(p)),off=round(rv.distance(p)))
print(stops,rv.length,end)
json.dump(dict(india=rings(I,2500,4e8),states=st,mh=rings(mh,700,2e8),nashik=rings(nk,120,1e8),river=[[round(a,1),round(b,1)] for a,b in rv.simplify(6).coords],gang=[[round(a),round(b)] for a,b in gang.simplify(12).exterior.coords],stops=stops),open('out/geo.json','w'),separators=(',',':'))
import os;print(os.path.getsize('out/geo.json'))
