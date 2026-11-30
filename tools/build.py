#!/usr/bin/env python3
import argparse, subprocess, shutil, tempfile
from pathlib import Path

p=argparse.ArgumentParser(description="Wrap the generated PWAD with a practical build check")
p.add_argument('--iwad',required=True)
p.add_argument('--zbsp')
p.add_argument('--wad',default='backroomsd.wad')
p.add_argument('-o',default='backroomsd-full.wad')
args=p.parse_args()

source=Path(args.wad)
if not source.exists(): raise SystemExit("Run tools/generate.py first")
iwad=Path(args.iwad)
if not iwad.exists(): raise SystemExit(f"Missing IWAD: {iwad}")
if args.zbsp:
    subprocess.run([args.zbsp, '-b', str(source), '-o', args.o],check=True)
else:
    shutil.copyfile(source,args.o)
print(f"Prepared {args.o}; run: chocolate-doom -iwad {iwad} -file {args.o} -warp 1")
