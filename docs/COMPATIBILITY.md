# Backrooms Doom compatibility notes

## Scope

This project targets binary Doom format maps for Chocolate Doom. It does not use UDMF, ZDoom scripts, 3D floors, or Boom sectors.

## Vanilla limits

Keep per-map counts below the original Doom engine limits. The generator is designed to stay below:

- 1024 sectors
- 2048 vertices
- 8192 linedefs/sidedefs
- 900 things

## Naming

Levels are named MAP01 through MAP15 to support both Doom and Doom II-compatible WAD loading.

## Monsters

The generated THING type 3004 is the vanilla shotgun guy and type 9 is the shotgun guy replacement spot. Doom deathmatch multiplayer flags are set to 7. Replace or remove monster entries in a visual editor if desired.

## Node building

Use `zbsp` or a vanilla-compatible node builder after editing. Avoid GL-only node features.
