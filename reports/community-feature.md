# Pokemon Emerald Demoted featured in Community worker

Date: 2026-12-29 EST. Order: Git-FED feature this in the pokemon community worker.

## Done
- Edited only existing permanent worker source: ~/workspace/pokemon-museai-worker/page.html and build_worker.py.
- Worker: pokeai-community. Private By URL route: [private worker URL removed] (private worker, Google Sites By URL only, never public posts).
- Featured prominently: title view gold feature card above Press Start, Town top feature card, dedicated Demoted view via See the Demotion.
- Copy: first Pokemon game Pokemon completely demoted, people/guilds/18 classes/recruitment/equipment/skill trees/visible animals/pets/trucks.
- Proof images embedded: Bea Utifly battle hero, Seeda Dott invitation, Char Manners CLASS Pyromancer. Avoided clipped skill-tree and red-box title images.
- Patch-only wording: bring own clean Emerald copy, no ROM hosted/included, active development not public release download. No Demoted download, no ROM.
- Login/signup preserved #1: header Log In/Sign Up/Super Muse, auth box, Demoted view buttons, footer. Rendered counts Log In 11, Sign Up 10 in screenshot script.
- Existing patch intact: /patch/pokemon-muse.ips HTTP 200, pokemon-muse-v0.5.3.9.ips.
- 31 games count kept, no route renumber.

## Deploy/verify
- build_worker.py worker bytes 4998231 games 31.
- deploy.py upload 200 success True, subdomain enable 200.
- Live /health: ok true, games 31, featured Pokemon Emerald Demoted, login true, signup true, super_muse true, patch v0.5.3.9.
- Live /embed fetched 991110 bytes, Emerald Demoted x7, Log In x13, Sign Up x11. Only .gba hit is CSS class .gba, no ROM file/link.
- Screenshots rendered from live-fetched embed HTML (direct browser proxy failed): live-title.png, live-demoted.png in this folder, visually read, feature/login/signup/proof visible, Demoted view opens.
- Google Sites By URL inside-editor proof not rechecked this pass; prior records conflict, do not claim embed proof from curl.

## Workers
5 workers: source/deploy, design/assets, login/patch, deploy lessons, QA checklist.
