# BackroomsDoomdini

A vanilla/Chocolate Doom-compatible, 15-level Backrooms-inspired mapset source project.

**Status:** source generator; run locally to produce `backroomsd.ini` and `backroomsd.wad`.

## Included levels

| Map | Name |
|---|---|
| MAP01 | The Lobby |
| MAP02 | Pipe Dreams |
| MAP03 | Poolrooms |
| MAP04 | Abandoned Office |
| MAP05 | The Neon Hub |
| MAP06 | Highway Tunnel |
| MAP07 | Level 99 |
| MAP08 | Infinite Nursery |
| MAP09 | Electrical Station |
| MAP10 | Industrial Backrooms |
| MAP11 | Red Halls |
| MAP12 | Sublevel Zero |
| MAP13 | Bacteria Territory |
| MAP14 | The Deep Hotel |
| MAP15 | Exit Finale |

## Requirements

- Python 3.10+
- A Doom IWAD (`DOOM.WAD`, `DOOM2.WAD`, or `FREEDOOM.WAD`)
- `zbsp` or another vanilla-compatible node builder

Optional: Ultimate Doom Builder or SLADE for editing generated maps.

## Build

```bash
python3 tools/generate.py
python3 tools/build.py --iwad /path/to/DOOM.WAD --zbsp /path/to/zbsp
```

The builder writes `backroomsd.wad`. Play with:

```bash
chocolate-doom -iwad /path/to/DOOM.WAD -file backroomsd.wad -warp 1
```

## Compatibility

- No UDMF, ACS, DECORATE, script-only features, or Boom sectors.
- Doom map lumps use the binary format (`THINGS`, `LINEDEFS`, `SIDEDEFS`, `VERTEXES`, `SEGS`, `SSECTORS`, `NODES`, `SECTORS`, `REJECT`, `BLOCKMAP`).
- Generator stays well below vanilla map limits.
- Original textures are generated procedurally and stored as 64x64 Doom patch lumps.
