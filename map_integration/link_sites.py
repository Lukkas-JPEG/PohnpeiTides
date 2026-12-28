from pathlib import Path
import re,sys
base=Path(__file__).resolve().parent
root=base.parent
maps=[root]+[Path(x) for x in sys.argv[1:] if x!='--apply']
land='\n'.join(p.read_text(encoding='utf-8-sig') for folder in maps for p in (folder/'common/landed_titles').rglob('*.txt'))
land=re.sub(r'#[^\n]*','',land)
site=(base/'common/religion/holy_site_types/pni.txt.in').read_text(encoding='utf-8-sig')
missing=[k for k in re.findall(r'county\s*=\s*(\w+)',site) if not re.search(r'\b'+k+r'\s*=\s*\{',land)]
if missing:sys.exit('Sites remain staged. Missing counties: '+', '.join(missing))
if '--apply' in sys.argv:
 for p in (base/'common').rglob('*.txt.in'):
  dest=root/p.relative_to(base).with_suffix('')
  dest.parent.mkdir(parents=True,exist_ok=True)
  dest.write_bytes(p.read_bytes())
 print('Linked Pohnpeian holy sites.')
else: print('County keys present. Use --apply after confirming locations.')
