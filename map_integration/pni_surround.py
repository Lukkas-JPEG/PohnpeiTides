"""Tides of Pohnpei: local Florin map surround override. No shader or global fog changes."""
from pathlib import Path
import struct

MASK = Path('gfx/map/surround_map/surround_mask.dds')

def ramp(x,lo,hi):
    t=max(0,min(1,(x-lo)/(hi-lo)))
    return t*t*(3-2*t)

def surround(game):
    # CK3 surroundmap.shader uses R for ground shadow, G for clouds and B
    # for flat map clipping (also read by pdxterrain and pdxborder).
    data=bytearray((game/MASK).read_bytes())
    assert data[:4]==b'DDS ' and data[84:88]==b'DXT1'
    h,w=struct.unpack_from('<II',data,12)
    levels=struct.unpack_from('<I',data,28)[0]
    assert (w,h,levels)==(4096,2048,13)
    off=128
    for level in range(levels):
        nx,ny=(w+3)//4,(h+3)//4
        # Preserve BC1 indices and all data outside the Pacific. Fade the
        # two RGB565 endpoints in each affected block, keeping BC1 mode.
        if level<=5:
            for j in range(ny):
                y=(j*4+2)*4608/h
                lat=ramp(y,2190,2470)*ramp(y,3830,3520)
                if not lat:continue
                for i in range(int(nx*0.83),nx):
                    x=(i*4+2)*9216/w
                    gain=1-lat*ramp(x,7700,7980)*ramp(x,9216,9190)
                    if gain==1:continue
                    pos=off+8*(j*nx+i)
                    if gain==0:
                        struct.pack_into('<Q',data,pos,0)
                        continue
                    a,b,bits=struct.unpack_from('<HHI',data,pos)
                    def scale(v):
                        return (round((v>>11)*gain)<<11)|(round(((v>>5)&63)*gain)<<5)|round((v&31)*gain)
                    l,r=scale(a),scale(b)
                    if a>b and l==r:
                        bits=0
                    elif (a>b)!=(l>r):
                        l,r=r,l
                        bits^=0x55555555 if a>b else (~(bits>>1)&0x55555555)
                    struct.pack_into('<HHI',data,pos,l,r,bits)
        off+=8*nx*ny
        w,h=max(1,w//2),max(1,h//2)
    assert off==len(data)
    return data

def write(game,mod):
    out=mod/MASK
    assert game.resolve()!=mod.resolve() and mod.name=='PohnpeiTides'
    out.parent.mkdir(exist_ok=True,parents=True)
    out.write_bytes(surround(game))

def verify(game,mod):
    from PIL import Image
    import numpy as np
    import csv
    assert (mod/MASK).read_bytes()==surround(game)
    # Evaluate every added land pixel in the original and installed maps.
    provinces=np.asarray(Image.open(mod/'map_data/provinces.png').crop((7950,2500,9216,3500)))
    palette={int(p[0]):tuple(map(int,p[1:4])) for line in (mod/'map_data/definition.csv').read_text(encoding='utf-8-sig').splitlines() if (p:=line.split(';'))[0].isdigit()}
    before,after=[np.asarray(Image.open(dir/MASK))[:,:,:3] for dir in (game,mod)]
    assert np.array_equal(before[:960],after[:960])
    assert np.array_equal(before[:,:3410],after[:,:3410])
    records=list(csv.DictReader((mod/'map_integration/counties.csv').read_text(encoding='utf-8-sig').splitlines()))
    covered=set()
    for barony in records:
        y,x=np.nonzero((provinces==palette[int(barony['province'])]).all(axis=2))
        assert len(x),barony
        u=((x+7950.5)*4096/9216).astype(int)
        v=((y+2500.5)*2048/4608).astype(int)
        if before[v,u].max():covered.add(barony['county'])
        for dy,dx in [(0,0),(1,1),(-1,1),(1,-1),(-1,-1)]:
            assert not after[v+dy,u+dx].any(),barony
    print('PASS mask: previously affected counties',len(covered),'now zero across',len(records),'baronies')
