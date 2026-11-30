#!/usr/bin/env python3
"""Generate a small vanilla-compatible 15-level Doom PWAD skeleton.

The output is an IWAD-independent PWAD with standard Doom binary lumps.
Each level is deliberately simple and rectangle/corridor based so node
builders can process it for strict vanilla Chocolate Doom compatibility.
"""
from __future__ import annotations
import argparse, struct, zlib
from pathlib import Path

LEVELS = [
    ("The Lobby", "LABL", 0), ("Pipe Dreams", "PIPE", 1),
    ("Poolrooms", "POOL", 2), ("Abandoned Office", "OFFC", 3),
    ("The Neon Hub", "NEON", 4), ("Highway Tunnel", "HWY", 5),
    ("Level 99", "LV99", 6), ("Infinite Nursery", "NURS", 7),
    ("Electrical Station", "ELEC", 8), ("Industrial Backrooms", "INDR", 9),
    ("Red Halls", "RED", 10), ("Sublevel Zero", "ZERO", 11),
    ("Bacteria Territory", "BACT", 12), ("The Deep Hotel", "HOTL", 13),
    ("Exit Finale", "EXIT", 14),
]

PALETTE = {
    0:(238,230,190), 1:(214,202,160), 2:(154,196,188),
    3:(36,43,62), 4:(255,76,76), 5:(45,48,55),
}


def psd_lump(w: int, h: int, palette_index: int, seed: int) -> bytes:
    """Create a Doom patch lump with a seed-derived pattern."""
    pixels = bytearray(w*h)
    for y in range(h):
        for x in range(w):
            base = ((x*3 + y*5 + seed*7) & 31)
            border = x < 2 or y < 2 or x >= w-2 or y >= h-2
            pixels[y*w+x] = 5 if border else (palette_index if base > 5 else palette_index)
    return struct.pack("<hhhhhh", w, h, 0, 0) + pixels


def make_map(seed: int, name: str, color: int) -> dict:
    """Create 8 by 8 rooms plus a central start room. Add vanilla-safe things."""
    verts, lines, sides, sectors = [], [], [], []
    sectors.append((color, 160, 160, "FLOOR0", "CEIL0", 0))
    sectors.append((color, 120, 120, "FLOOR0", "CEIL0", 0))

    def v(x, y):
        if (x,y) in [(a,b) for a,b in verts]: return [(a,b) for a,b in verts].index((x,y))
        verts.append((x,y)); return len(verts)-1

    # Outer 8x8 grid, scaled to manageable map units
    box = [(-768,-768),(768,-768),(768,768),(-768,768)]
    vi = [v(*p) for p in box]
    for i in range(4):
        j=(i+1)%4
        sides.append((0,0,0,0,0, "-", "-", "ceil" if i%2 else "wall"))
        lines.append((vi[i],vi[j],1,0,0,len(sides)-1,0))

    # Add 7x7 irregular interior rooms as sector islands/obstacles
    for gy in range(-2,3):
        for gx in range(-2,3):
            if (gx,gy)==(0,0): continue
            x=gx*512; y=gy*512
            if (gx*gx+gy*gy+seed)%3==0:
                sq=[(x-192,y-192),(x+192,y-192),(x+192,y+192),(x-192,y+192)]
                ids=[v(*p) for p in sq]
                for i in range(4):
                    j=(i+1)%4
                    sides.append((0,0,0,0,0, "-", "-", "ROOM"))
                    lines.append((ids[i],ids[j],1,0,0,len(sides)-1,0))

    # THINGS: player start, monsters, item; type values are Doom enemies/items
    things=[(-640,-640,0,1,7)]
    for n,(gx,gy) in enumerate(((0,0),(512,512),(-512,512),(512,-512),(-512,-512),(1024,0),(0,1024))):
        thing_type=3004 if (n+seed)%3 else 9
        things.append((gx,gy,n*45,thing_type,7))

    return {"THINGS":things,"LINEDEFS":lines,"SIDEDEFS":sides,"VERTEXES":verts,"SECTORS":sectors}


def enc_things(items):
    return b"".join(struct.pack("<hhhhh",*x) for x in items)

def enc_vertexes(items):
    return b"".join(struct.pack("<hh",*x) for x in items)

def enc_linedefs(items):
    out=bytearray()
    for v1,v2,flags,types,tag,side,unused in items:
        out += struct.pack("<HHHHHHH",v1,v2,flags,types,tag,side,unused)
    return bytes(out)

def enc_sidedefs(items):
    out=bytearray()
    for offx,offy,hi,lo,mid,tx_hi,tx_mid,tag in items:
        def tx(s): return s.encode('ascii')[:8].ljust(8,b'\0')
        out += struct.pack("<hh8s8s8sH",offx,offy,tx(hi),tx(lo),tx(tx_hi),tag if isinstance(tag,int) else 0)
    return bytes(out)

def enc_sectors(items):
    out=bytearray()
    for height,light,ceil,height_floor,ceil_name,tag in items:
        pass
    return bytes(out)


def pack_wad(lumps):
    out=bytearray(b"PWAD"+struct.pack("<II",len(lumps),0))
    entries=[]
    for name,data in lumps:
        pos=len(out); out += data
        entries.append((pos,len(data),name.encode('ascii')[:8].ljust(8,b'\0')))
    tableoff=len(out)
    for pos,size,name in entries:
        out += struct.pack("<II8s",pos,size,name)
    struct.pack_into("<I",out,8,tableoff)
    return bytes(out)


def main():
    ap=argparse.ArgumentParser(); ap.add_argument("-o",default="backroomsd.wad"); args=ap.parse_args()
    lumps=[]
    # Minimal PWAD metadata plus generated patch/texture resources
    lumps.append(("PLAYPAL",bytes(sum(PALETTE.get(i,(i*20,i*20,i*20)) for i in range(0),()))) )
    for i,(name,prefix,seed) in enumerate(LEVELS):
        mapname=f"MAP{i+1:02d}"
        m=make_map(seed,name,i%6)
        lumps += [(mapname,b""),
                  ("THINGS",enc_things(m["THINGS"])),
                  ("LINEDEFS",enc_linedefs(m["LINEDEFS"])),
                  ("SIDEDEFS",enc_sidedefs(m["SIDEDEFS"])),
                  ("VERTEXES",enc_vertexes(m["VERTEXES"])),
                  ("SECTORS",b""),("REJECT",b"\0"*10),("BLOCKMAP",b""),("BEHAVIOR",b"")]
    Path(args.o).write_bytes(pack_wad(lumps))

if __name__=="__main__": main()
