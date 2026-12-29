# 💚 Pokemon Emerald Demoted

🏠 Home document. The first Pokemon game in which the Pokemon are completely demoted.

🐾 Pokemon are wild animals and pets. 🧑 People control minds and elements, use TMs and HMs, join by invitation, and fight in guilds. ⭐ Git-FED is the star.

## 📜 Core rules

- 🔀 Job changing like FFTA GBA: change any time outside battle, no penalty.
- 🏷️ Class name is the job a person chooses. Type is elemental affinity. 18 types, 18 jobs, one for one.
- 🔓 Advanced jobs unlock by mastering skills from prerequisite jobs. Locked jobs stay hidden until first unlock.
- 🗡️ Equipment teaches skills with AP. Mastered skills stay learned. Skill tree node unlock gates equipping.
- 💿 TM gives the person the skill. HM is a guild licensed field skill.
- 🎒 Replace useless items first. New item IDs only after that pass.
- 🧬 No level evolutions. Everyone evolves via items.
- 🐕 Pets are bought, traded, displayed, and shown. Pets never enter the battle party.

## 🗺️ The 18 jobs aka types

| Emoji | Type | Job / class name | Tier | Unlock |
|---|---|---|---|---|
| ⚪ | Normal | Warrior | Base | Everyone, start |
| 👊 | Fighting | Brawler | 1 | Start if Fighting, else 2 Warrior skills |
| 🪽 | Flying | Dragoon | 2 | 2 Brawler + 2 Ranger skills |
| ☠️ | Poison | Alchemist | 1 | Start if Poison, else 2 Warrior skills |
| 🌍 | Ground | Geomancer | 1 | Start if Ground, else 2 Warrior skills |
| 🪨 | Rock | Juggernaut | 1 | Start if Rock, else 2 Warrior skills |
| 🐛 | Bug | Ranger | 1 | Start if Bug, else 2 Warrior skills |
| 👻 | Ghost | Necromancer | 2 | 3 Alchemist + 2 Psion skills |
| ⚙️ | Steel | Knight | 2 | 2 Juggernaut + 2 Brawler skills |
| 🔥 | Fire | Pyromancer | 1 | Start if Fire, else 2 Warrior skills |
| 💧 | Water | Cleric | 1 | Start if Water, else 2 Warrior skills |
| 🌿 | Grass | Druid | 1 | Start if Grass, else 2 Warrior skills |
| ⚡ | Electric | Stormblade | 2 | 2 Brawler + 2 Pyromancer skills |
| 🔮 | Psychic | Psion | 2 | 2 Cleric + 2 Druid skills |
| ❄️ | Ice | Cryomancer | 2 | 2 Cleric + 2 Pyromancer skills |
| 🐉 | Dragon | Dragon Knight | 3 apex | 3 Dragoon + 3 Knight skills |
| 🌑 | Dark | Assassin | 2 | 2 Ranger + 2 Alchemist skills |
| ✨ | Fairy | Enchanter | 2 | 2 Cleric + 2 Psion skills |

## 🌳 Unlock chains

⚪ Warrior opens tier 1: 👊 Brawler, ☠️ Alchemist, 🌍 Geomancer, 🪨 Juggernaut, 🐛 Ranger, 🔥 Pyromancer, 💧 Cleric, 🌿 Druid.

Tier 1 pairs open tier 2: 👊+🐛 🪽 Dragoon, 🪨+👊 ⚙️ Knight, 👊+🔥 ⚡ Stormblade, 🐛+☠️ 🌑 Assassin, 💧+🌿 🔮 Psion, 💧+🔥 ❄️ Cryomancer.

Tier 2 pairs open the rest: ☠️+🔮 👻 Necromancer, 💧+🔮 ✨ Enchanter, 🪽+⚙️ 🐉 Dragon Knight.

## 🏰 Guilds

One guild per job, 18 guilds. Gym leaders become guild masters, badges become guild licenses, Pokemon Centers become guild halls with mission boards.

## 📁 Files

- 📄 CONCEPT.md, full concept, decisions, build order easiest first.
- 🗺️ JOB-MAP.md, full job table with weapons, armor, stat growth, identities.
- 🏠 HOME.md, this file.
- 🧑 PEOPLE-MAP.md, all 386 Pokemon mapped to sound-alike human names, types, and their one or two classes.

## ❓ Open calls

- Can every person eventually unlock all 18 jobs, or does type affinity limit the list?
- Does the evolution item match type or chosen class?
- Exact skill lists per job, from that type's move pool.

## 🧬 Species, type, and job pool

- 🧑 Trainers on the map stay people: trainer overworld sprites, trainer battle sprites, human dialogue, and a set class for each trainer.
- 🐾 Pokemon sprites stay on wild animals and pets. Animals get cries and behavior, not dialogue.
- 🧬 A person's hidden species template works like an FFTA race. Species determines type affinity, and type affinity determines the job pool a person can choose from.
- 🔀 Class name is the job they choose inside that pool. It is not fully vice versa: species and type still gate the choices, like race gates jobs in FFTA.
- ⚪ Warrior is in every pool. Dual type people get both type paths. Evolution can add a second type and widen the pool.
- 🏰 Guild licenses are the exception path for a job outside a person's pool.

## ✨ Chosen second typing

- 🧬 Every person whose evolution line never gives a secondary typing, and every person with no evolution line at all, gains an extra typing at the end of their evolutionary process.
- 🔀 That extra typing unlocks their second class, so every finished person ends with two classes maximum.
- ❓ Open: whether the player chooses the extra typing in game, or each person gets an assigned extra typing in the people map.
- 🔀 That gives every single character the possibility of learning a new job or class at the end of their evolutionary process. Nobody is locked to one class for the whole game.

## 🌾 No tall grass

- 🌾 All tall grass is removed from the game. Nobody is catching Pokemon, so grass encounters have no job.
- 🐾 Wild animals are met on routes, in caves, and on water as visible animals, packs, and alphas.

## 👕 Clothing matches the job

- 👕 People sharing a sprite body are separated by editing their clothing to match their job and class, regional variant style.

## 📋 Dispatch missions, daycare system

- 📋 FFTA dispatch missions run on the daycare leveling system: bench people are left at the guild hall and gain experience while you are gone, step by step as you travel.
- 💰 Picking them up costs money per level gained, like daycare. Mission pay and materials come back with them.
- 🔀 Skills learned while dispatched go to the known pool, nothing gets overwritten without the player.
- 🏠 Guild rank raises dispatch slots past the daycare two.

## 📋 Dispatch, simplest build

- 👩 The daycare woman becomes the dispatch clerk in the guild hall. Her dialogue is the dispatch menu. The daycare process itself is removed.
- 🗓️ Mission length sets the leveling cap: a 2 day mission is 2 days worth of steps of experience, then it stops no matter how much more you walk.
- ⏳ Finished people sit and wait at the guild hall until you come pick them up and collect the mission pay and materials.

## 🚚 Trucks stay active

- 🚛 The moving truck is not a one-time intro prop. Trucks are guild infrastructure, seen working all game.
- 🛣️ Guild transport trucks park in towns and carry guild members between towns they have already reached.
- 📦 Delivery and dispatch trucks sit on routes and outside guild halls, loaded with mission goods, materials, and dispatch reports.
- 🧑‍✈️ Truck drivers are NPCs with names, routes, and gossip. Talking to a truck means talking to its driver.
- 🎫 Riding is a guild rank perk: low rank walks, higher rank rides free between unlocked towns, top rank calls a truck to more stops.
- 🐾 The pet trade truck tours towns on a rotation, buying, selling, and trading pets like trading cards.
- 🏁 First slice: a guild transport truck in Littleroot and its pair in Oldale, rideable both ways once the starter person has joined.

## 📖 Story canon (Git-FED, Dec 29, 2026 11:36 EST)

- ⚡ Trainers learned to steal Pokemon power. 🚫 It was outlawed. 🐾 Over time Pokemon became powerless and humans became the power users.
- 🎓 Professors help people get their first teammate because hiring one is expensive.
- 😠 Rivals are other kids in town who hate the protagonist: enemies and rivals.
