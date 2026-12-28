"""Tides of Pohnpei, local build for Florin 1.21.2. Run only on this installation."""
from pathlib import Path
import pni_surround
from collections import defaultdict,Counter,deque
import re,sys,math,shutil,os,gc,hashlib
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
G=Path(sys.argv[1])/'game'
M=Path(sys.argv[2]).resolve()
assert M.name=='PohnpeiTides' and (M/'descriptor.mod').exists() and G not in M.parents
assert '1.21.2' in (G.parent/'launcher/launcher-settings.json').read_text(encoding='utf-8-sig')
def rd(p):return p.read_text(encoding='utf-8-sig')
def put(k,s):
 p=M/k;p.parent.mkdir(exist_ok=True,parents=True)
 assert s.count('{')==s.count('}'),k
 p.write_text(re.sub(r'(?m)[ \t]+$', '', s).rstrip()+'\n',encoding='utf-8-sig',newline='\n')
def md(k):return G/'map_data'/k
def save(k,a):
 p=M/'map_data'/k;p.parent.mkdir(exist_ok=True,parents=True)
 Image.fromarray(a).save(p,compress_level=2)
def key(s):return s.lower().replace(' ','_').replace('’','')
# Chiefdoms are placed in a compressed projection of the Philippine Sea.
# One tuple per barony, with x,y seed and horizontal/vertical radii.
groups=[
('Belau','palauan',[
 ('Babeldaob',[('Melekeok',8148,3234,19,31,'jungle'),('Ngarchelong',8153,3205,12,18,'hills')]),
 ('Koror',[('Oreor',8137,3268,15,11,'plains'),('Peleliu',8122,3305,10,17,'jungle')])]),
('Western Carolines','yapese',[
 ('Yap',[('Colonia',8239,3110,15,21,'hills'),('Gagil',8254,3094,13,13,'jungle')]),
 ('Ulithi',[('Mogmog',8332,3062,28,19,'plains')])]),
('Marianas','chamorro',[
 ('Guam',[('Hagåtña',8360,2898,15,20,'jungle'),('Yigo',8379,2875,12,21,'hills')]),
 ('Rota',[('Songsong',8396,2812,15,11,'hills')]),
 ('Saipan',[('Garapan',8424,2722,13,21,'hills'),('Tinian',8413,2762,11,14,'plains')])]),
('Chuuk','chuukese',[
 ('Chuuk',[('Weno',8533,3221,16,13,'jungle'),('Tonoas',8534,3256,12,13,'hills'),('Tol',8486,3240,18,16,'jungle')]),
 ('Mortlocks',[('Satawan',8585,3345,27,17,'plains')])]),
('Pohnpei','pohnpeian',[
 ('Madolenihmw',[('Nan Madol',8753,3268,14,14,'plains'),('Temwen',8735,3257,26,26,'jungle')]),
 ('Sokehs',[('Pohnpei',8700,3204,24,24,'hills'),('Nett',8730,3213,29,26,'jungle')]),
 ('Salapwuk',[('Salapwuk',8691,3240,24,28,'hills')]),
 ('Wene',[('Wene',8710,3266,22,21,'jungle')])]),
('Kosrae','kosraean',[
 ('Kosrae',[('Leluh',8861,3367,14,14,'plains'),('Utwe',8837,3374,25,23,'hills')])]),
('Marshall Islands','marshallese',[
 ('Ralik',[('Kwajalein',8971,3119,36,28,'plains'),('Jaluit',8981,3273,22,27,'plains')]),
 ('Ratak',[('Majuro',9084,3221,36,19,'plains'),('Arno',9135,3263,18,19,'plains')])])]
# Keep machine identifiers ASCII, preserve displayed spelling.
import unicodedata
def slug(s):return unicodedata.normalize('NFKD',key(s)).encode('ascii','ignore').decode()
defs=rd(md('definition.csv'))
rows={int(l.split(';')[0]):tuple(map(int,l.split(';')[1:4])) for l in defs.splitlines() if re.match(r'^\d+;',l)}
assert max(rows)==13474 and rows[12764]==(36,83,162)
used=set(rows.values());first=13475
L={};names={};land={};counties={};duchies={};loc={};zones={}
def alloc(name):
 n=first+len(names);names[n]=name
 rgb=tuple(int(c) for c in re.search(fr'(?m)^#{n};(\d+);(\d+);(\d+);',defs).groups())
 while rgb in used:rgb=((rgb[0]+1)%255,rgb[1],rgb[2])
 rows[n]=rgb;used.add(rgb)
 return n
for d,c,cc in groups:
 duchies[d]=[]
 for county,bs in cc:
  duchies[d].append(county);counties[county]=[]
  for name,x,y,rx,ry,ter in bs:
   k='b_pni_'+slug(name);L[k]=name
   n=alloc(k);land[n]=(x,y,rx,ry,ter,d,county);counties[county].append(n)
# Warped sea grid clips to the one previously impassable ocean province.
x0,y0,x1,y1=7700,2200,9216,3660
a=np.array(Image.open(md('provinces.png')))
z=a[y0:y1,x0:x1]
ocean=np.all(z==rows[12764],axis=2)
yy,xx=np.mgrid[y0:y1,x0:x1].astype('float32')
ids=np.zeros(ocean.shape,np.int32)
gx=xx+12*np.sin(yy/87)+5*np.sin(yy/37)
gy=yy+12*np.cos(xx/62)+5*np.sin(xx/41)
sea_start=first+len(names)
for j,(top,bot,div,labels) in enumerate([
 (2320,2590,[8260,8570,8810],['Bonin Passage','Northern Marianas','Eastern Philippine Sea']),
 (2590,2970,[8130,8520,8780],['Western Philippine Sea','Mariana Passage','East Mariana Basin']),
 (2970,3180,[8150,8420,8630,8860,9175],['Palau Passage','Yap Passage','North Chuuk Passage','North Pohnpei Passage','Northern Marshalls']),
 (3180,3460,[8260,8420,8630,8800,8920,9175],['Belau Sea','Caroline Passage','Chuuk Lagoon','Pohnpei Waters','Kosrae Passage','Southern Marshalls']),
 (3460,3560,[8450,8690,8950],['North New Guinea Sea','Southern Carolines','Eastern Caroline Passage'])]):
 left=7600
 for right,label in zip(div,labels):
  mask=ocean&(gy>=top)&(gy<bot)&(gx>=left)&(gx<right)
  n=alloc('sea_pni_'+slug(label));zones[n]=label;L[names[n]]=label
  assert mask.sum()>3000,label
  ids[mask]=n;left=right
# Sculpt irregular volcanic ridges, coral atolls and reef islets. Work in raster space.
relief=np.zeros(ids.shape,np.float32)
rings={'Mogmog','Satawan','Kwajalein','Jaluit','Majuro','Arno'}
for n,(x,y,w,h,ter,d,county) in land.items():
 sl=np.s_[y-y0-60:y-y0+61,x-x0-60:x-x0+61]
 u=(xx[sl]-x)/w;v=(yy[sl]-y)/h
 if d in ('Marianas','Belau','Western Carolines'):u=u+0.38*v
 t=np.arctan2(v,u);r=np.hypot(u,v)
 edge=1+.095*np.sin(3*t+n)+.07*np.cos(5*t+n)+.04*np.sin(9*t+n)+.025*np.cos(17*t)
 if L[names[n]] in rings:
  f=np.maximum((.215-np.abs(r-.90*edge)-.24*(np.cos(3*t+n)>.78))*1.3,.35-np.hypot(u+.84,v))
 else:f=edge-r
 assert np.all(ids[sl][f>0]>0),names[n]
 take=(f>relief[sl])&(f>0)
 ids[sl][take]=n;relief[sl][take]=f[take]
# Repair tiny fragments and diagonal point contacts before locating armies.
def chunks(mask):
 left=set(zip(*np.nonzero(mask)))
 while left:
  p=left.pop();q=[p]
  for y,x in q:
   for nb in ((y-1,x),(y+1,x),(y,x-1),(y,x+1)):
    if nb in left:left.remove(nb);q.append(nb)
  yield q
for n in land:
 for part in chunks(ids==n):
  if len(part)<9:
   for p in part:
    y,x=p;ids[p]=Counter(v for v in ids[y-1:y+2,x-1:x+2].ravel() if v!=n).most_common()[0][0]
    relief[p]=0
for repeat in range(10):
 r,s,t,u=ids[:-1,:-1],ids[1:,:-1],ids[:-1,1:],ids[1:,1:]
 fix=(r!=s)&(t!=u)&(r!=t)&(s!=u)&(r!=0)&(s!=0)&(t!=0)&(u!=0)
 if not fix.any():break
 u[fix]=s[fix]
for n in names:
 mask=ids==n
 assert mask.sum()>=155,(names[n],mask.sum())
 z[mask]=rows[n]
 y,x=np.nonzero(mask)
 if n in land:
  pt=max(chunks(mask),key=len)
  py,px=max(pt,key=lambda p:relief[p])
 else:
  j=np.argmin((y-y.mean())**2+(x-x.mean())**2);py,px=y[j],x[j]
 loc[n]=(int(px+x0),int(py+y0))
save('provinces.png',a)
pni_surround.write(G,M)
del a,z
for n in names:
 defs=re.sub(fr'(?m)^#{n};.*$',str(n)+';'+';'.join(map(str,rows[n]))+';'+names[n]+';x;',defs)
put('map_data/definition.csv',defs)
put('map_data/default.map',rd(md('default.map'))+f'\nsea_zones = RANGE {{ {sea_start} {max(zones)} }}\n')
# Use the actual reserved ocean tiles, preserving every existing atlas sample.
coast=(ids>=first)&(ids<sea_start)
hi=np.zeros_like(relief)
for n,(_,_,_,_,ter,d,c) in land.items():
 mask=ids==n
 hi[mask]=dict(plains=1300,hills=4700,jungle=3100)[ter]
ridge=0.83+0.09*np.sin(xx*.49+yy*.23)+.08*np.cos(yy*.35-xx*.21)
bed=np.where(coast,4650+np.maximum(relief,0)*hi*ridge,0)
def expand(v):return v.repeat(2,0).repeat(2,1)
v=expand(bed)
for axis in [0,1]:
 v=(np.roll(v,1,axis)+np.roll(v,-1,axis)+4*v)/6
v=np.where(expand(coast),np.maximum(v,4350),v).astype(np.uint16)
v[v<300]=0
H=np.array(Image.open(md('heightmap.png')))
dest=H[2*y0:2*y1,2*x0:2*x1]
assert not np.any(dest[v>0])
dest[v>0]=v[v>0]
save('heightmap.png',H)
I=np.array(Image.open(md('indirection_heightmap.png')))
A=np.asarray(Image.open(md('packed_heightmap.png')))
blocks=set()
for y,x in zip(*np.nonzero(v)):
 y=int(y)+y0*2;x=int(x)+x0*2
 for j in {(y+1)//64,y//64}:
  for k in {x//64,(x-1)//64}:blocks.add((j,k))
assert all((I[j,k]==[221,39,16,4]).all() for j,k in blocks),[(j,k,I[j,k]) for j,k in blocks if I[j,k,3]!=4]
width=A.shape[1]//65
lines=math.ceil(len(blocks)/width)
atlas=np.zeros((lines*65,A.shape[1]),dtype=np.uint16)
I[:,:,1][I[:,:,3]==0]+=lines
for l,(j,k) in enumerate(sorted(blocks)):
 r,u=divmod(l,width);off=(lines-1-r)*65
 atlas[off:off+65,u*65:u*65+65]=H[64*j-1:64*j+64,64*k:64*k+65]
 I[j,k]=[u,r,1,0]
save('packed_heightmap.png',np.vstack((A,atlas)))
save('indirection_heightmap.png',I)
txt=rd(md('heightmap.heightmap'))
for old in [3869,3698,3129,1397]:txt=txt.replace('{ 0 '+str(old)+' }','{ 0 '+str(old+lines*65)+' }')
put('map_data/heightmap.heightmap',txt)
print('Height tiles',len(blocks),'extra rows',lines,flush=True)
del H,dest,A,I,v,bed,hi,ridge
gc.collect()
# Paint procedural jungle, shore and mountain blends into CK3's BGRA layers.
for typ in ['index','intensity']:
 k='gfx/map/terrain/detail_'+typ+'.tga'
 (M/k).parent.mkdir(parents=True,exist_ok=True)
 shutil.copyfile(G/k,M/k)
 mm=np.memmap(M/k,dtype='uint8',mode='r+',offset=18,shape=(4608,9216,4))
 patch=mm[::-1][y0:y1,x0:x1]
 if typ=='index':patch[coast]=[59,55,24,6]
 else:
  f=np.clip(relief[coast],0,1)
  beach=np.clip(125-700*f,0,125).astype(int)
  hills=(85*f).astype(int)
  grass=(63+24*np.sin(xx[coast]*.46)).astype(int)
  patch[coast]=np.stack([hills,grass,255-hills-grass-beach,beach],axis=1)
 mm.flush();del patch,mm

# Add locator entries to each named vanilla set. Never place a unit off its own province.
for src in (G/'gfx/map/map_object_data').glob('*locators.txt'):
 a=rd(src);pos=a.rfind('}',0,a.rfind('}'))
 assert a.count('instances=')==1 and pos>0
 offsets={'combat':(3,2),'other_stack':(-3,3),'player_stack':(-3,0),'siege':(0,-3),'stack':(0,3),'special_building':(3,-2),'entrepot':(-3,-2)}
 dx,dy=offsets.get(src.stem.split('_locators')[0],(0,0))
 parts=[]
 for n,(x,y) in loc.items():
  if n in zones and src.stem not in ('combat_locators','player_stack_locators'):continue
  if ids[y+dy-y0,x+dx-x0]==n:x+=dx;y+=dy
  parts.append(f'''  {{
   id={n}
   position={{ {x+.5} 0.000000 {4607.5-y} }}
   rotation={{ 0.0 0.0 0.0 1.0 }}
   scale={{ 1.0 1.0 1.0 }}
  }}''')
 put(src.relative_to(G),a[:pos]+'\n'+'\n'.join(parts)+'\n'+a[pos:])
# Each detached landmass gets a pathfinding group. Only province crossings over dry land count.
def adj(arr):
 edges=defaultdict(set)
 for a,b in [(arr[1:],arr[:-1]),(arr[:,1:],arr[:,:-1])]:
  diff=(a!=b)
  for u,v in set(zip(a[diff].tolist(),b[diff].tolist())):
   edges[u].add(v);edges[v].add(u)
 return edges
edges=adj(ids)
def reach(seeds,allowed):
 todo=list(seeds);got=set(seeds)
 for k in todo:
  for v in edges[k]&allowed-got:got.add(v);todo.append(v)
 return got
parts=[];done=set()
for n in land:
 if n in done:continue
 island=reach([n],set(land));done|=island
 parts.append('island_region_pni_'+str(n)+' = { provinces = { '+' '.join(map(str,sorted(island)))+' } }')
put('map_data/island_region.txt',rd(md('island_region.txt'))+'\n'+'\n'.join(parts))
put('map_data/geographical_regions/pni.txt','world_pni_micronesia = { kingdoms = { k_pni_micronesia } }')
put('common/province_terrain/pni_islands.txt','\n'.join(f'{n} = {l[4]}' for n,l in land.items()))
put('common/province_terrain/pni_climate.txt','\n'.join(f'{n} = {{ winter_severity_bias = 0.0 }}' for n in names))
def ck(c):return 'c_pni_'+slug(c)
def dk(d):return 'd_pni_'+slug(d)
def col(ix,step=0):
 import colorsys
 return '{ '+' '.join(str(round(v*255)) for v in colorsys.hsv_to_rgb((.44+ix*.204+step*.017)%1,.65,.79+step*.018))+' }'
L.update(k_pni_micronesia='Micronesia',k_pni_micronesia_adj='Micronesian')
lt=['k_pni_micronesia = {',' color = { 21 142 168 }',' capital = c_pni_madolenihmw']
ph=[];th=[];characters=[];dynasties=[];cultures=[]
def title(k,label):
 L[k]=label;L[k+'_adj']=label
# Non-Pohnpeian islanders use interim local culture tags, shared island rites and vanilla maritime traditions.
base=rd(M/'common/culture/cultures/pni.txt')
dates=['867.1.1','1066.9.15','1178.10.1']
def ruler(c,year):return 'pni_'+slug(c)+'_'+str(year)
register=['county,duchy,barony,province,x_from_left,y_from_top,terrain,culture,rite,867,1066,1178']
for i,(d,cult,cc) in enumerate(groups):
 culture='pni_'+cult;faith='pni_sapw'
 if d!='Pohnpei':
  label={'chamorro':'Chamorro','palauan':'Palauan','kosraean':'Kosraean','marshallese':'Marshallese','yapese':'Yapese','chuukese':'Chuukese'}[cult]
  L[culture]=L[culture+'_prefix']=L[culture+'_collective_noun']=label
  cultures.append(base.replace('pni_pohnpeian = {',culture+' = {',1).replace('language_pni_pohnpeian','language_austronesian').replace('tradition_pni_sails tradition_pni_groves tradition_pni_stone','tradition_fishermen tradition_pni_sails').replace('{ 0.07 0.64 0.62 }',col(i)))
 title(dk(d),d)
 lt.extend([f' {dk(d)} = {{',f'  color = {col(i)}',f'  capital = {ck(cc[0][0])}'])
 for j,(c,bs) in enumerate(cc):
  title(ck(c),c)
  lt.extend([f'  {ck(c)} = {{',f'   color = {col(i,j+1)}'])
  for r,n in enumerate(counties[c]):
   lt.append(f'   {names[n]} = {{ province = {n} color = {col(i,j+r+1)} }}')
   data=f'culture = {culture} faith = {faith} rite = {faith} holding = tribal_holding' if r==0 else 'holding = none'
   ph.append(f'{n} = {{ {data} }}')
   register.append(','.join(map(str,[c,d,L[names[n]],n,*loc[n],land[n][4],culture,faith,*[ruler(c,dt.split('.')[0]) for dt in dates]])))
  lt.append('  }')
  family='pni_line_'+slug(c)
  dynasties.append(f'{family} = {{ name = dynn_{family} culture = {culture} }}')
  L['dynn_'+family]=c
  th.append(ck(c)+' = {')
  for period,dt in enumerate(dates):
   yr=int(dt.split('.')[0]);tag=ruler(c,yr);birth=yr-38-((i*3+j*5+period)%9)
   dynasty='pni_saudeleur' if c=='Madolenihmw' and yr>=1066 else family
   liege=dk(d) if d=='Pohnpei' and j and yr>=1066 else '0'
   th.append(f' {dt} = {{ holder = {tag} government = tribal_government liege = {liege} }}')
   for kid in [False,True]:
    ci=tag+('_son' if kid else '')
    nk='Pni_map_'+ci
    # Invented placeholder names, no claims to an attested succession.
    L[nk]=['Re','Ma','Ta','Ke','Lo','Na','Sa','Me','Wa','Ko','Pa','Le','Te','Ra','Mo','Ki'][(i*5+j*2+period+int(kid)*7)%16]+['nel','war','len','ko','rik','man','sil','won','rai','wen','lik','tar','sam','ren','nor','lap','wel'][(i+j*4+period*5+int(kid)*9)%17]
    if dynasty=='pni_saudeleur' and yr==1178:L[nk]='Mwehi' if kid else 'Olosohpa'
    by=birth+20 if kid else birth
    parent='father = '+tag if kid else ''
    job=f'{dt} = {{ employer = {tag} }}' if kid else f'{dt} = {{ capital = {ck(c)} }}'
    edu=['martial','stewardship','diplomacy'][(i+j+period+kid)%3]
    characters.append(f'''{ci} = {{
 name = "{nk}"
 dynasty = {dynasty}
 culture = {culture}
 rite = {faith}
 {parent}
 trait = education_{edu}_2
 {by}.4.5 = {{ birth = yes }}
 {job}
 {by+69}.8.12 = {{ death = yes }}
}}''')
  th.append('}')
 lt.append(' }')
lt.append('}')
th.append('d_pni_pohnpei = { 1066.9.15 = { holder = pni_madolenihmw_1066 liege = 0 government = tribal_government } 1178.10.1 = { holder = pni_madolenihmw_1178 liege = 0 government = tribal_government } }')
for folder,records in [('common/landed_titles',lt),('history/titles',th),('history/provinces',ph),('history/characters',characters),('common/dynasties',dynasties),('common/culture/cultures',cultures)]:
 put(folder+'/pni_islands.txt','\n'.join(records))
put('localization/english/pni_map_l_english.yml','l_english:\n'+'\n'.join(f' {k}: "{v}"' for k,v in L.items()))
(M/'map_integration/counties.csv').write_text('\n'.join(register)+'\n',encoding='utf-8-sig')
for f in (M/'map_integration/common/religion').glob('*/pni.txt.in'):
 put(f.relative_to(M/'map_integration').with_suffix(''),rd(f))
print(len(land),'baronies',len(counties),'counties',len(duchies),'duchies',len(zones),'seas',len(characters),'characters')
