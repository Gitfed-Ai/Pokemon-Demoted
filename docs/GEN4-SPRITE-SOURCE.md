# 🎨 Gen IV trainer sprite source (Git-FED, Dec 29, 2026 11:45 EST)

Source: https://archives.bulbagarden.net/wiki/Category:Generation_IV_Trainer_sprites
Checked Dec 29, 2026. Category holds **210 files** total, 200 listed on
the first page, nearly all **80x80** PNG.

## 📦 What is in there

- 🟦 DP fronts: Barry, Cynthia, Cyrus, Gardenia, Roark, Lucian, Flint,
  Bertha, Palmer, Dawn, Lucas, plus classes: Ace Trainer F/M, Aroma Lady,
  Artist, Battle Girl, Bird Keeper, Cameraman, Camper, Clown, Collector,
  Cowgirl, Cyclist F/M, Dragon Tamer, Fisherman, Guitarist, Hiker, Idol,
  Jogger, Lady, Ninja Boy, Officer, Parasol Lady, PI, Picnicker, Poke Kid,
  Pokefan F/M, Breeder F/M, Ranger F/M, Psychic F/M, Rancher, Reporter,
  Rich Boy, Roughneck, Ruin Maniac, Sailor, Scientist, Socialite, Tuber
  F/M, Veteran, Waiter, Waitress, Worker, Aaron, Byron, Candice, Crasher
  Wake, Fantina, Galactic Grunt F/M, Gentleman, Jupiter, Lass, Mars,
  Maylene, Saturn, School Kid F/M, Skier F/M, Swimmer F/M, Twins, Volkner,
  Youngster, Black Belt, Bug Catcher, Beauty.
- 🟪 Pt fronts: Argenta, Dahlia, Darach + Caitlin (duo), Palmer, Thorton,
  Aaron, Barry, Bertha, Buck, Byron, Candice, Charon (128x128), Cheryl,
  Crasher Wake, Cynthia, Cyrus, Dawn, Fantina, Flint, Gardenia, Looker
  (128x128), Lucas, Lucian, Maid, Marley, and more on page 2.
- 🟨 HGSS fronts: Ace Trainer F/M, Beauty, Biker, Bird Keeper, Black Belt,
  Blaine, Blue, Boarder, Brock, Bug Catcher, Bugsy, Burglar, Chuck, Clair,
  Erika, Ethan, Eusine, Falkner, Firebreather, Gentleman, Giovanni, Janine,
  Jasmine, Juggler, Kimono Girl, Koga, Lance, Lass, Li, Lt. Surge, Lyra,
  Medium, Misty, Morty, Oak (69x130), Petrel, Poke Maniac, Pryce, Red,
  Rocket Grunt F/M, Sabrina, Sage, School Kid, Scientist, Silver, Skier,
  Super Nerd, Swimmer F/M, Teacher, Twins, Whitney, Will, Youngster.
- 🔙 Back sprites: DP Barry/Dawn/Lucas/Buck/Cheryl/Marley/Mira/Riley,
  HGSS Ethan/Lance/Lyra/Silver, Pt Barry/Dawn/Lucas. Useful for player-side
  people backs, the scarcest slot.
- 🧪 Beta sprites: DP Camper/Picnicker/Poke Kid/Sis and Bro Beta, HGSS
  Silver Beta, Gold beta back. Usable as extra variety.
- 👥 Duo sprites to skip or split: Double Team, Twins, Young Couple,
  Belle and Pa, Interviewers, Darach + Caitlin, Sis and Bro.

## ✅ Usable rule for Demoted people

- Single-person front or back, 80x80 (or near): usable.
- Convert: trim transparent border, fit 62x62, bottom-center on 64x64,
  index 0 transparent, max 15 colors. Script ready:
  `gen4-sprites/convert_gen4.py raw/ gba64/`
- Class clothing recolor after conversion, same as sprite batches 1-2.
- Duo and oversized story sprites (Oak 69x130, Rowan 64x123) skip or
  hand-crop.

## ⛔ Download status Dec 29, 2026

- Category page read fine. Direct file download from this VM is blocked
  by the site's bot check (Cloudflare "Just a moment" page, curl exit 18),
  so no Gen IV files were downloaded or converted this run. Do not bypass.
- Next step when Git-FED can supply the files or a working download route
  exists: drop PNGs in `gen4-sprites/raw/`, run the converter, contact
  sheet, then assign bodies to people for variety.
- Current pool already in the build tree: 180 trainer front pics
  (Emerald + FRLG), contact sheet
  `gen4-sprites/current-trainer-pool-contact.png`. Gen IV would add
  roughly 150 new single-person fronts plus 16 backs on top of that.

## 🎨 Gen V trainer/NPC sprites (Git-FED, Dec 29, 2026 11:48 EST)

Source: https://archives.bulbagarden.net/wiki/Category:Generation_V_Trainer_sprites
Checked Dec 29, 2026. Category holds **258 files**, 200 on first page,
mostly **80x80**, some taller/wider (up to about 97x101).

- 🟦 B2W2 fronts (147 on page 1): Ace Trainer F/M, Alder, Artist,
  Backpacker F/M, Baker, Battle Girl, Beauty, Benga, Bianca, Biker,
  Black Belt, Blaine, Blue, Brawly, Brock, Brycen, Bugsy, Burgh, Byron,
  Caitlin, Candice, Cheren, Chili, Chuck, Cilan, Clair, Clay, Clerk F/M,
  Colress, Crasher Wake, Cress, Cyclist F/M, Cynthia, Dancer, Depot Agent,
  Doctor, Drayden, Elesa, Emmet, Erika, Falkner, Fantina, Fisherman,
  Flannery, Gardenia, Gentleman, Ghetsis, Giovanni, Grimsley, Guitarist,
  Harlequin, Hiker, Hilbert, Hilda, Hoopster, Hugh, Infielder, Ingo, Iris,
  Janine, Janitor, Jasmine, Juan, Lady, Lance, Lass, Lenora, Linebacker,
  Liza, Lt. Surge, Maid, Marlon, Marshal, Maylene, Misty, Morty, Musician,
  N, Nate, Norman, Nurse, Nursery Aide, Parasol Lady, Pilot, Plasma Grunt
  F/M, Pokefan F/M, Breeder F/M, Ranger F/M, Policeman, Preschooler F/M,
  Pryce, Psychic F/M, Red, Rich Boy, Roark, Rood, Rosa, Roughneck,
  Roxanne, Roxie, Sabrina, School Kid F/M, Scientist F/M, Shadow Triad,
  Shauntal, Skyla, Smasher, Socialite, Steven, Striker, Swimmer F/M, Tate,
  Veteran F/M, Volkner, Waiter, Waitress, Wallace, Wattson, Whitney,
  Winona, Worker, Youngster, Zinzolin.
- 🟪 BW fronts: same class set in BW style (Ace Trainer, Alder, Artist,
  Backpacker, Baker, Battle Girl, Biker, Black Belt, Brycen, Chili, Cilan,
  Clay, Clerk, Cress, Cyclist, Dancer, Doctor, Drayden, Emmet, Fisherman,
  Gentleman, Harlequin, and more on page 2). BW and B2W2 versions of the
  same class are two different bodies, good for regional-variant reuse.
- 👥 Duo/group to skip or split: Backers F/M, Hooligans, Twins.
- ✅ Same usable rule and converter as Gen IV: single person, trim, fit
  62x62, bottom-center 64x64, index 0 transparent, max 15 colors,
  `convert_gen4.py` works for Gen V files too.
- ⛔ Same download block as Gen IV from this VM (bot check). No Gen V
  files downloaded or converted this run. Pool inventory only until files
  are supplied or a working route exists. Gen IV + Gen V together would
  add roughly 350 new single-person bodies over the current 180.
