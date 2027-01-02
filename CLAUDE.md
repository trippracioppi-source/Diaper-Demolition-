# DIAPER DEMOLITION
Original brick-toy 3D action game, one self-contained offline HTML file. Babies, Bucketeers and bosses are our own designs.
- Edit `src/`, never `Diaper Demolition.html`. The game files are joined in order and share one scope.
- `1_core.js` renderer, materials, collision, pools, sound. `2_world.js` themes, levels, props, sky, enemy paths. `3_enemies.js` troopers, hazards, bosses (generators, one yield = one frame). `4_weapons.js` weapons and specials. `5_touch.js` phone controls (`TOUCH`, stick `ST`, buttons `TB`, `tt()` swaps key words for button words, `aimHelp`). `5_main.js` player, camera, waves, shop, menus, saving.
- `make_models.py` builds `assets/models.glb` in Blender. Objects are `kind_part`; material `trim` turns gold at level 5; materials named like `gRed` glow.
- Rebuild: `/Applications/Blender.app/Contents/Resources/5.3/python/bin/python3.13 -I src/build.py`
- Test: `tests/run.sh NAME` (at most 3 at once), results in `tests/out/`. `bot.js` is a player bot, prepended to the play tests.
- Everything solid is an axis-aligned box in `boxes`. Breakable things are `prop()`, permanent ones `block()`.
- 7 worlds (`THEMES`) x 3 levels (`LEVELS`, index world*3+level). `LAYS` picks area layouts; an area is `ZL` 84 long, `HW` 40 half wide. `lvl` = world + level/3 sets difficulty.
- Enemies: `KINDS` = job (grunt, rusher, shield...), `SETS[world]` = which model does it, `SK` = that model's colours, stats and attack. Mini bosses are rows of `MINI` built from `MOVE`; mega bosses are `BOSS` + `SCRIPT`.
- Baby powers: `home(world)` is true when the baby is in their own world. Rising lava in the last arena: `lavaUp`, `lavaStep`, `LAVAPADS`.
- Shop extras: `ABS` abilities (`AV(k)` = strength while worn, 0 if not; max `ABMAX` 3) and `PACKS` backpacks (`wears(k)`, one at a time, `packStep`). The weapon key `missiles` is the Diaper Launcher.
- Close-up weapons: `MEL` (F key, `bonk`, `swing()` = progress, `parry` = saber bouncing shots), saved as `save.ml` levels and `save.mq` equipped. Power-ups: `PUPS`, `PU(k)` = running now, dropped by `puDrop` from `killE`. Tests `melee`, `pups`, `shopm`, `arms`, `hudpu`, `f1`..`f4`.
- Tests: `shopa`, `shopp`, `perks`, `packs`, `look`, `solidj`(1-3, with jetpack); `w1`..`w7` bots play each world, `minis`(1-3), `megas`, `powers`, `solid`(1-3), `swim`, `worlds` and `zoo` (pictures), `firstrun`, `map`, `migrate`.
- John = baby 5, locked until `save.won` (`isLocked`). Time Out (`timeOut`, `P.to`): enemies, shots, hazards and timers made by enemies (`ENT`) run at `TOK` speed; hazards with `mine` do not.
- Tests for these: `john`, `john2` (pictures), `touch`, `phone1`..`phone7` with `SIZE=844,477`, `phone8` `SIZE=667,462`, `phone9` `SIZE=1024,855`, `phone10` `SIZE=500,900`, `phone11` desktop, `phone12` last boss (`SIZE=844,477`).
- `index.html` only forwards to the game, for a web address.
- Sound: `snd()` runs on every press and rebuilds a stalled audio context. Tests `sound` and `soundfix`, both with `REAL=1`.
- `icon.png` (drawn by test `icon`) and `manifest.json` are for adding the game to a phone's Home Screen from its web address.
- Save key `diaper-demolition-1`.
