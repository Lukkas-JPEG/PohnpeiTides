from pathlib import Path
import re,sys,csv
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
import numpy as np
from collections import defaultdict,Counter
G=Path(sys.argv[1])/'game'
M=Path(sys.argv[2])
def rd(p):return p.read_text(encoding='utf-8-sig')
def defs(d):
 lines=[l.split(';') for l in rd(d/'map_data/definition.csv').splitlines() if re.match(r'^\d+;',l)]
 assert len(lines)==len(set(l[0] for l in lines))
 return {int(l[0]):tuple(map(int,l[1:4])) for l in lines}
rows=defs(M);old=defs(G);assert all(rows[k]==v for k,v in old.items())
added=set(rows)-set(old)
assert added==set(range(13475,13523))
land=set(range(13475,13503));sea=added-land
assert all(list(rows.values()).count(rows[k])==1 for k in added)
def pm(d):
 im=Image.open(d/'map_data/provinces.png')
 assert im.size==(9216,4608)
 return im
def encode(a):return (a[:,:,0].astype('int32')<<16)+(a[:,:,1].astype('int32')<<8)+a[:,:,2]
def color(v):return (int(v[0])<<16)+(int(v[1])<<8)+int(v[2])
original=pm(G);mod=pm(M)
for y in range(0,4608,256):
 box=(0,y,9216,y+256)
 b=encode(np.asarray(original.crop(box)));a=encode(np.asarray(mod.crop(box)))
 assert np.all(b[a!=b]==color(rows[12764]))
 assert np.isin(a[a!=b],[color(rows[k]) for k in added]).all()
region=(7600,2200,9216,3660)
grid=encode(np.asarray(mod.crop(region)))
lookup={color(v):k for k,v in rows.items()}
unique,inverse=np.unique(grid,return_inverse=True)
ids=np.array([lookup.get(k,0) for k in unique])[inverse].reshape(grid.shape)
edges=defaultdict(set)
for a,b in [(ids[:-1],ids[1:]),(ids[:,:-1],ids[:,1:])]:
 cut=(a!=b)&((a>=13475)|(b>=13475))
 for x,y in set(zip(a[cut],b[cut])):edges[int(x)].add(int(y));edges[int(y)].add(int(x))
vanilla=set(range(12574,12763))|set(range(12827,12830))
seeds={k for k in sea if edges[k]&vanilla}
wet=set(seeds)
for _ in sea:wet.update(k for k in sea if wet&edges[k])
print('Sea links',len(seeds),'connected',len(wet),'coastal',len([k for k in land if wet&edges[k]]),'inland',sorted(k for k in land if not edges[k]&wet),flush=True)
assert wet==sea
books=list(csv.DictReader(rd(M/'map_integration/counties.csv').splitlines()))
assert {int(b['province']) for b in books}==land
for b in books:
 k=int(b['province'])
 assert ids[int(b['y_from_top'])-2200,int(b['x_from_left'])-7600]==k
 assert any(int(bb['province']) in edges[s] for bb in books if bb['county']==b['county'] for s in sea)
def img(d,p):return np.asarray(Image.open(d/'map_data'/p))
I=img(M,'indirection_heightmap.png');base=img(G,'indirection_heightmap.png')
P=img(M,'packed_heightmap.png');A=img(G,'packed_heightmap.png')
assert np.array_equal(P[:len(A)],A)
extra=(len(P)-len(A))//65
assert extra>0
tile=(I[:,:,3]==0)&(base[:,:,3]==4)
test=base.copy();test[:,:,1][test[:,:,3]==0]+=extra
assert np.array_equal(test[~tile],I[~tile])
assert all(('{ 0 '+str(i+extra*65)+' }') in rd(M/'map_data/heightmap.heightmap') for i in [1397,3129,3698,3869])
h=Image.open(M/'map_data/heightmap.png')
assert h.size==(18432,9216) and h.mode=='I;16'
rh=np.asarray(h.crop(tuple(2*x for x in region)))
assert np.array_equal(rh>3932,np.repeat(np.repeat(np.isin(ids,list(land)),2,0),2,1)) or np.array_equal((rh>3932)[np.repeat(np.repeat(ids>=13475,2,0),2,1)],np.repeat(np.repeat(np.isin(ids,list(land)),2,0),2,1)[np.repeat(np.repeat(ids>=13475,2,0),2,1)])
for y,x in zip(*np.where(tile)):
 u,v,z,w=map(int,I[y,x])
 assert z==1
 sy=len(P)-(v+1)*65
 assert np.array_equal(P[sy:sy+65,u*65:u*65+65],np.asarray(h.crop((x*64,y*64-1,x*64+65,y*64+64))))
for y,x in zip(*np.where(np.isin(ids,list(land)))):
 assert tile[(y+2200)//32,(x+7600)//32]
print('Height tiles',int(tile.sum()),'source and packed agree. Base atlas intact.',flush=True)
for typ in ['index','intensity']:
 f=M/f'gfx/map/terrain/detail_{typ}.tga'
 mm=np.memmap(f,mode='r',dtype=np.uint8,offset=18,shape=(4608,9216,4))[::-1][2200:3660,7600:9216]
 v=mm[np.isin(ids,list(land))]
 if typ=='index':assert np.all(v==[59,55,24,6])
 else:assert (v.sum(axis=1)==255).all()
for f in (M/'gfx/map/map_object_data').glob('*locators.txt'):
 hits=set()
 for k,x,y in re.findall(r'id=(\d+)\s+position=\{\s+([\d.]+)\s+[\d.]+\s+([\d.]+)',rd(f)):
  k=int(k)
  if k in added:
   assert k not in hits and ids[int(4608-float(y))-2200,int(float(x))-7600]==k,(f,k)
   hits.add(k)
 assert hits==(added if f.stem in ('combat_locators','player_stack_locators') else land)
lt=rd(M/'common/landed_titles/pni_islands.txt')
ph=rd(M/'history/provinces/pni_islands.txt')
ch=rd(M/'history/characters/pni_islands.txt')
th=rd(M/'history/titles/pni_islands.txt')
assert set(map(int,re.findall(r'province = (\d+)',lt)))==set(map(int,re.findall(r'(?m)^(\d+) =',ph)))==land
assert ph.count('tribal_holding')==16
people=re.findall(r'(?ms)^(pni_\w+) = \{(.*?)^\}',ch)
assert len(people)==len(dict(people))==96
for person,info in people:
 yr=int(person.removesuffix('_son').split('_')[-1])
 assert 16<=yr-int(re.search(r'(\d+)\.4\.5 = \{ birth',info)[1])-1<65
for name,history in re.findall(r'(?ms)^(c_pni_\w+) = \{(.*?)^\}',th):
 assert name in lt and len(re.findall('holder = ',history))==3
assert len(re.findall(r'(?m)^c_pni_',th))==16
for holder in re.findall('holder = (\\w+)',th):assert holder in dict(people) and holder+'_son' in dict(people)
for c in re.findall(r'county = (\w+)',rd(M/'common/religion/holy_site_types/pni.txt')): assert c+' = {' in lt
for year in (1066,1178):
 ruler=f'pni_madolenihmw_{year}'
 for who in (ruler,ruler+'_son'):
  assert 'dynasty = pni_saudeleur' in dict(people)[who]
 assert 'father = '+ruler in dict(people)[ruler+'_son']
 assert f'holder = {ruler} liege = 0' in th.split('d_pni_pohnpei = {')[-1]
 for county in ('sokehs','salapwuk','wene'):
  assert f'holder = pni_{county}_{year} government = tribal_government liege = d_pni_pohnpei' in th
assert 'dynasty = pni_line_madolenihmw' in dict(people)['pni_madolenihmw_867']
print('PASS Saudeleur in 1066 and 1178, original 867 line intact')
print('PASS 16 counties, 28 holdings/slots, 3 starts, 96 people, 5 site links, 8 locator layers')

import pni_surround
pni_surround.verify(G,M)
assert ph.count('faith = pni_sapw rite = pni_sapw')==16
assert ch.count('rite = pni_sapw')==96
assert all(b['rite']=='pni_sapw' for b in books)
assert 'pagan' not in ph+ch
cult=rd(M/'common/culture/cultures/pni.txt')+rd(M/'common/culture/cultures/pni_islands.txt')
assert cult.count('trait = tradition_pni_maritime')==cult.count('fallback = tradition_seafaring')==7
assert cult.count('tradition_fishermen')==6
print('PASS island faith in all 16 capitals and 96 character records, seven maritime cultures')

assert cult.count('tradition_pni_sails')==7 and 'trait = tradition_maritime_way_of_life' not in cult
assert 'unlock_maa_pni_saudeleur = yes' in rd(M/'common/culture/traditions/pni.txt')
assert 'PARAMETER = unlock_maa_pni_saudeleur' in rd(M/'common/men_at_arms_types/pni_warriors.txt')
for f in (M/'common/culture/traditions').glob('*.txt'):assert 'unlock_maa_pesilat' not in rd(f)
for folder,size in [('illustrations/men_at_arms_big',(680,400)),('illustrations/men_at_arms_small',(160,160)),('icons/regimenttypes',(120,120))]:
 with Image.open(M/'gfx/interface'/folder/'pni_saudeleur_warriors.dds') as icon:
  assert icon.size==size and icon.convert('RGB').getextrema()[0][1]>80
print('PASS warrior recruitment, 7 cultures and 3 unit textures')

# The decision uses fixed borders rather than drifting de jure borders.
decision=rd(M/'common/decisions/pni_tangata_moana.txt')
trigger=rd(M/'common/scripted_triggers/pni_islands.txt')
united=rd(M/'common/culture/cultures/pni_tangata_moana.txt')
counties=sorted(re.findall(r'(?m)^\s*(c_pni_\w+) = \{',lt))
assert len(counties)==16
assert sorted(re.findall(r'completely_controls = title:(c_\w+)',decision))==counties
assert sorted(re.findall(r'this = title:(c_\w+)',trigger))==counties
assert 'every_sub_realm_county = {\n    limit = { pni_is_island_county = yes }' in decision
assert 'capital_county ?= { pni_is_island_county = yes }' in decision.split('every_vassal_or_below = {')[1]
for scope in ('county','character'):
 for key in ('faith','rite'):
  assert f'set_{scope}_{key} = root.{key}' in decision
assert 'set_county_culture = culture:pni_tangata_moana' in decision
assert decision.count('set_culture = culture:pni_tangata_moana')==2
assert 'NOT = { has_global_variable = pni_tangata_moana_founded }' in decision
assert 'set_global_variable = { name = pni_tangata_moana_founded value = yes }' in decision
for law in ('tribal','crown'):
 assert f'add_realm_law = {law}_authority_3' in decision
for trait in ('pni_sails','pni_maritime','seafaring','fishermen','pni_groves','pni_stone'):
 assert 'tradition_'+trait in united
assert 'pni_tangata_moana' not in ph+ch
loc='\n'.join(rd(file) for file in (M/'localization/english').glob('pni*.yml'))
for key in re.findall(r'\bpni_\w+(?:_decision|_tt)\b',decision)+['pni_unite_tangata_moana_decision_confirm','pni_tangata_moana','k_pni_tangata_moana']:
 assert f' {key}: "' in loc,key
print('PASS Tangata Moana borders, authority, faith, culture, warrior access and localization')

# Toa, holy sites and Nan Madol. Check the regeneration inputs as well.
for folder in ('faith_types','holy_site_types'):
 path='common/religion/'+folder+'/pni.txt'
 assert rd(M/path)==rd(M/'map_integration'/(path+'.in'))
sites=rd(M/'common/religion/holy_site_types/pni.txt')
faith=rd(M/'common/religion/faith_types/pni.txt')
assert set(re.findall(r'county = c_pni_(\w+)',sites))=={'madolenihmw','kosrae','ratak','chuuk','yap'}
for site in re.findall(r'(?m)^(pni_\w+) =',sites):
 assert site in faith and 'holy_site_'+site+'_name:' in rd(M/'localization/english/pni_l_english.yml')
assert (cult+united).count('tradition_pni_toa')==8
toa=rd(M/'common/culture/traditions/pni_toa.txt')
units=rd(M/'common/men_at_arms_types/pni_toa.txt')
loc=rd(M/'localization/english/pni_toa_l_english.yml')
for unit in ('koa_warriors','outrigger_raiders'):
 key='unlock_maa_pni_'+unit.split('_')[0]
 assert key+' = yes' in toa and 'PARAMETER = '+key in units
 assert 'culture_parameter_'+key+':' in loc and 'pni_'+unit+'_flavor:' in loc
for icon in re.findall(r'icon = (\w+)',units):
 for folder in ('illustrations/men_at_arms_big','illustrations/men_at_arms_small','icons/regimenttypes'):
  assert (G/'gfx/interface'/folder/(icon+'.dds')).is_file()
assert set(re.findall(r'\d+ = (\w+)',rd(M/'common/province_terrain/pni_islands.txt'))) <= set(re.findall(r'(\w+) = \{ damage',units.split('pni_outrigger_raiders')[0]))
landing=rd(M/'common/on_action/pni_reef_landings.txt')
assert 'on_army_enter_province' in landing and landing.count('is_maa_type = pni_outrigger_raiders')==2
assert 'modifier = pni_reef_assault days = 30' in landing
assert 'skirmishers_damage_mult = 0.30' in rd(M/'common/modifiers/pni_reef_assault.txt')
monument=rd(M/'common/scripted_effects/pni_nan_madol.txt')
assert 'pni_complete_nan_madol_effect = yes' in decision
assert 'b_pni_nan_madol = { province = 13491' in lt and 'title:b_pni_nan_madol.title_province' in monument
assert 'set_great_district = pni_nan_madol_01_district' in monument and 'add_building = pni_nan_madol_01' in monument
assert 'primary_building = pni_nan_madol_01' in rd(M/'common/districts/pni_nan_madol.txt')
assert 'pni_nan_madol_01 = {' in rd(M/'common/buildings/pni_nan_madol.txt') and 'pni_nan_madol_01' not in ph
for path in (M/'common').rglob('pni*.txt'):
 script=re.sub(r'#[^\n]*','',rd(path))
 assert script.count('{')==script.count('}'),path
print('PASS five island sites, Toa regiments and artwork references, landing script and Nan Madol district links')

debug=rd(M/'common/decisions/pni_debug.txt')
group=rd(M/'common/decision_group_types/pni_debug.txt')
orders=lambda s:[int(n) for n in re.findall(r'sort_order\s*=\s*(-?\d+)',s)]
assert orders(group)[0]<min(n for f in (G/'common/decision_group_types').glob('*.txt') for n in orders(rd(f)))
labels=rd(M/'localization/english/pni_debug_l_english.yml')
assert 'decision_group_type_pni_debug: "DEBUG"' in labels
entries=re.findall(r'(?ms)^(pni_debug_\w+_decision) = \{(.*?)^\}',debug)
assert len(entries)==9
for key,body in entries:
 for text in ('decision_group_type = pni_debug','is_ai = no','is_landed = yes','ai_check_interval = 0','should_create_alert = { always = no }','has_character_flag = pni_debug_open'):
  assert text in body,key
 assert ('NOT = { has_character_flag = pni_debug_open }' in body)==(key=='pni_debug_open_decision')
 for label in [key,key+'_desc',key+'_tooltip',key+'_confirm']+re.findall(r'custom_tooltip = (\w+)',body):
  assert ' '+label+': "' in labels,label
assert 'add_character_flag = pni_debug_open' in debug and 'remove_character_flag = pni_debug_open' in debug
assert 'pni_complete_nan_madol_effect = yes' in debug
assert 'set_global_variable' not in debug
assert set(re.findall(r'title:(c_pni_\w+) =',debug))==set(re.findall(r'county = (c_pni_\w+)',sites))
assert set(re.findall(r'type = (pni_\w+) stacks',debug))==set(re.findall(r'(?m)^(pni_\w+) =',units+rd(M/'common/men_at_arms_types/pni_warriors.txt')))
assert 'modifier = pni_reef_assault days = 30' in debug
print('PASS DEBUG group order, player gates, 9 decisions, localization and gameplay links')
