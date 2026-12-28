# Scaled province survey from the generated map, without game textures.
import numpy as np
from PIL import Image
from pathlib import Path
import csv,sys
M=Path(sys.argv[1])
book=list(csv.DictReader((M/'map_integration/counties.csv').read_text(encoding='utf-8-sig').splitlines()))
colors=['#f9cb79','#78d8cb','#b4b3fa','#8bcafa','#f18f72','#aee2a0','#f1b5d3']
ds=list(dict.fromkeys(r['duchy'] for r in book))
svg=['''<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="980" viewBox="0 0 1400 980">
<rect width="1400" height="980" fill="#0d2536"/>
<g font-family="Segoe UI, sans-serif" fill="#eef6fc">
<text x="60" y="62" font-size="34" font-weight="600">Tides of Pohnpei</text>
<text x="60" y="94" font-size="18" fill="#b0cfd8">Micronesia   /   16 counties · 28 baronies · 20 navigable sea zones</text>
<text x="1340" y="65" font-size="15" letter-spacing="2" text-anchor="end" fill="#a4c3d3">PROVINCE SURVEY    /    1178</text>
<rect x="55" y="127" width="1290" height="762" fill="#12334a" rx="10"/>
<defs><clipPath id="bounds"><rect x="55" y="127" width="1290" height="762" rx="10"/></clipPath></defs>
<g clip-path="url(#bounds)"><g transform="translate(-7825 -2540)">''']
a=np.asarray(Image.open(M/'map_data/provinces.png').crop((7880,2597,9170,3359+85)))
def add(mask,fill,stroke='none'):
 d=[]
 for y,row in enumerate(mask):
  ends=np.flatnonzero(np.diff(np.r_[0,row,0]))
  for x,v in ends.reshape(-1,2):
   d.append(f'M{7880+x} {2597+y}h{v-x}v1H{7880+x}Z')
 svg.append(f'<path fill="{fill}" stroke="{stroke}" stroke-width="0.8" d="{"".join(d)}"/>')
cols={int(l.split(';')[0]):list(map(int,l.split(';')[1:4])) for l in (M/'map_data/definition.csv').read_text(encoding='utf-8-sig').splitlines() if l.split(';')[0].isdigit()}
def mask(k):return (a==cols[k]).all(2)
add(np.any(a!=[36,83,162],axis=2)&(a[:,:,1]!=35)&(a[:,:,1]!=34),'#193f55')
for k in range(13503,13523):
 mat=mask(k);border=mat&(~np.roll(mat,1,0)|~np.roll(mat,1,1))
 add(border,'#285169')
for j,r in enumerate(book):
 k=int(r['province']);mat=mask(k)
 add(mat,colors[ds.index(r['duchy'])])
 add(mat&(~np.roll(mat,1,0)|~np.roll(mat,1,1)),'#173349')
 if j==0 or book[j-1]['county']!=r['county']:
  svg.append('<circle r="4" stroke="#fff" stroke-width="1.7" fill="#18394b" cx="'+r['x_from_left']+'" cy="'+r['y_from_top']+'"/>')
for x,y,label,i in [(8449,2742,'Saipan',2),(8420,2818,'Rota',2),(8396,2912,'Guam',2),(8195,3070,'Yap',1),(8367,3069,'Ulithi',1),(8015,3235,'Babeldaob',0),(8055,3274,'Koror',0),(8480,3186,'Chuuk',3),(8533,3392,'Mortlocks',3),(8644,3152,'Pohnpei',4),(8801,3420,'Kosrae',5),(8946,3069,'Ralik',6),(9061,3181,'Ratak',6)]:
 svg.append(f'<text x="{x}" y="{y}" font-size="20" font-weight="600" fill="{colors[i]}">{label}</text>')
svg.append('''<path d="M8754 3268l22 28h74" fill="none" stroke="#f4ca9d"/>
<text x="8779" y="3289" font-size="15">Nan Madol</text>
<text x="8030" y="2930" font-size="16" letter-spacing="3" fill="#80adbf">PHILIPPINE SEA</text>
<text x="8855" y="2870" font-size="16" letter-spacing="3" fill="#80adbf">PACIFIC</text>
<text x="8682" y="3174" font-size="15" fill="#f7b69b">4 counties</text>
</g></g>''')
offset=65
for i,d in enumerate(ds):
 svg.append(f'<circle cx="{offset}" cy="933" r="6" fill="{colors[i]}"/><text x="{offset+15}" y="939" font-size="17">{d}</text>')
 offset+=85+len(d)*9
svg.append('</g></svg>')
(M/'map_integration/islands.svg').write_text(''.join(svg),encoding='utf8')
