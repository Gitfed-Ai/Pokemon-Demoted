# 💚 Pokemon Emerald Demoted: Text Relabels

📝 Prep only, Dec 28, 2026. No game source edited. This is the exact text replacement table for build step 1, text relabels, plus the safe and unsafe rules for applying it. Opening dialogue draft is in [OPENING-DIALOGUE.md](OPENING-DIALOGUE.md).

## ⚖️ The one rule that governs every replacement

🏷️ **Type is elemental affinity. Class name is the job a person chooses.**

- 🔥 A person can have Fire affinity and currently hold the 👊 Brawler job. Their affinity did not change when their job changed.
- ⚔️ A move's old type is the class skill family it belongs to. Ember is a 🔥 Pyromancer skill, and it still deals Fire affinity damage for the effectiveness chart.
- 🚫 Therefore this is **not** a blind find and replace of every type word in the game. Replace the word where it names a job, a skill family, a guild, or a skill tree. Keep the type word where it names affinity, effectiveness, immunity, weather boosts, or any other mechanic that reads the type chart.
- ✅ Safe pattern: `Fire-type move` in a move list or skill tree heading becomes `Pyromancer skill`. `Fire-type Pokemon` describing who someone is becomes `Fire affinity` or `Fire class path`, never `Pyromancer person` unless that person currently holds the Pyromancer job.

## 🗺️ Table 1: The 18 types to class names, exact

| # | Old type word | Exact class name | Guild name | Skill label form | Tier |
|---|---|---|---|---|---|
| 1 | Normal | ⚪ Warrior | Warrior Guild | Warrior skill | Base |
| 2 | Fighting | 👊 Brawler | Brawler Guild | Brawler skill | 1 |
| 3 | Flying | 🪽 Dragoon | Dragoon Guild | Dragoon skill | 2 |
| 4 | Poison | ☠️ Alchemist | Alchemist Guild | Alchemist skill | 1 |
| 5 | Ground | 🌍 Geomancer | Geomancer Guild | Geomancer skill | 1 |
| 6 | Rock | 🪨 Juggernaut | Juggernaut Guild | Juggernaut skill | 1 |
| 7 | Bug | 🐛 Ranger | Ranger Guild | Ranger skill | 1 |
| 8 | Ghost | 👻 Necromancer | Necromancer Guild | Necromancer skill | 2 |
| 9 | Steel | ⚙️ Knight | Knight Guild | Knight skill | 2 |
| 10 | Fire | 🔥 Pyromancer | Pyromancer Guild | Pyromancer skill | 1 |
| 11 | Water | 💧 Cleric | Cleric Guild | Cleric skill | 1 |
| 12 | Grass | 🌿 Druid | Druid Guild | Druid skill | 1 |
| 13 | Electric | ⚡ Stormblade | Stormblade Guild | Stormblade skill | 2 |
| 14 | Psychic | 🔮 Psion | Psion Guild | Psion skill | 2 |
| 15 | Ice | ❄️ Cryomancer | Cryomancer Guild | Cryomancer skill | 2 |
| 16 | Dragon | 🐉 Dragon Knight | Dragon Knight Guild | Dragon Knight skill | 3 apex |
| 17 | Dark | 🌑 Assassin | Assassin Guild | Assassin skill | 2 |
| 18 | Fairy | ✨ Enchanter | Enchanter Guild | Enchanter skill | 2 |

### 📏 Length and display warnings for Table 1

- 🐉 `Dragon Knight` is 13 characters with the space. It is the longest class name and the first one that will break a narrow type box, a summary screen field, or a battle move info box. Test it on screen before committing the layout. Do not shorten it to `Dragon` in class contexts, because `Dragon` is the affinity word and the whole point of the split is keeping those apart. If a box cannot fit it, widen the box or use a two line label, `Dragon` over `Knight`.
- 👻 `Necromancer` at 11 characters and 🔥 `Pyromancer`, ❄️ `Cryomancer`, ⚡ `Stormblade`, 🪨 `Juggernaut` at 10 are the next longest. Old type words topped out at 8 characters (`Electric`, `Fighting`, `Psychic`), so every one of these needs a visual check wherever the old type name sat in a fixed width field.
- ✨ `Fairy` and the ✨ Enchanter class do not exist in stock Emerald. This row only applies on the expansion base that already carries the Fairy type. On a stock base there are 17 rows, not 18, and no text should promise an Enchanter guild that is not in the build.
- 🔤 Capitalization: class names are proper titles, always capitalized, including mid sentence. `a Pyromancer skill`, `the Druid guild master`. Affinity words are also capitalized as proper element names. `Fire affinity`, `weak to Water`.

## 💪 Table 2: Stats, exact

| Old stat label | Exact new label | Short label if space forces it | Where it shows |
|---|---|---|---|
| HP | HP | HP | Unchanged. People and animals both keep HP. |
| Attack | Strength | STR | Summary screen, level up box, nature and vitamin text |
| Defense | Armor | ARM | Summary screen, level up box, nature and vitamin text |
| Sp. Atk / Special Attack | Mind | MND | Summary screen, level up box, move category text |
| Sp. Def / Special Defense | Will | WIL | Summary screen, level up box, move category text |
| Speed | Agility | AGI | Summary screen, level up box, move priority text |

### ⚠️ Stat label warnings

- 🛡️ `Armor` is both a stat and an equipment slot in this design. In stat contexts write `Armor` alone. In equipment contexts write `armor piece`, `equipped armor`, or the item name, so `+5 Armor` on a breastplate reads as the stat and never as a second armor slot.
- 🧠 `Mind` and `Will` replace the special stats for people. Wild animals and pets keep the same five labels for consistency, since they share the battle engine. Do not run two stat vocabularies in one battle screen.
- 📈 Level up text: `Strength rose by 2!` replaces `Attack rose by 2!` one for one. Job based stat growth means the level up box should eventually name the current job, for example `As a Brawler, Strength grew most.` That line is new writing, not a relabel, and waits for the job system.
- 🍬 Vitamin and training text follows the stat: Protein raises Strength, Iron raises Armor, Calcium raises Mind, Zinc raises Will, Carbos raises Agility. Item names themselves are build step 5, item relabels, not this pass.
- 🎭 Nature text: `Nature` becomes `Temperament` when that screen is touched, and its `+Attack, -Defense` style notes become `+Strength, -Armor`. Flagged here so the stat pass does not leave half old wording on the summary screen.

## 🏰 Table 3: Places, people, and verbs, exact

| Old wording | Exact new wording | Notes |
|---|---|---|
| Pokemon Center | Guild Hall | Capitalized as a place name. `the Guild Hall in Oldale Town`. |
| Pokemon Centers | Guild Halls | Plural. |
| Pokemon Center nurse | Guild Hall healer | The infirmary desk inside the hall. |
| Poke Mart | Guild Shop | Proposed, same pass, keeps town signage consistent. |
| Pokemon Gym | Guild Trial Hall | Proposed. The trial itself is the `guild trial`. |
| Gym Leader | Guild Master | One per guild, 18 total. |
| Gym Badge | Guild License | Key item and field skill permission. |
| Trainer | Guild Member | Capitalized only as a title before a name. |
| trainer | guild member | Lowercase mid sentence. `a guild member from Littleroot`. |
| Trainers | Guild Members | Plural title form. |
| Trainer Card | Guild Card | Menu and key item text. |
| Trainer ID / ID No. | Guild ID | Summary and card screens. |
| Pokemon Trainer | Guild Member | Never `Pokemon Guild Member`. The Pokemon word drops. |
| catch (a person) | invite | `Invite Wally to join your company.` |
| caught (a person) | joined | `Ralts joined the company!` People join, they are not caught. |
| Catch rate | Invitation terms | Only in recruitment text. See unsafe notes. |
| Poke Ball (recruitment) | Invitation Contract | Item relabel pass, listed here so dialogue never says ball. |
| wild Pokemon (battle) | wild animal | Battle intro, run text, field guide. |
| your Pokemon (party) | your company | Party of people. `Your company is fully healed.` |
| Pokemon (party member) | member / person | `Choose a member.` on party screens. |
| fainted | knocked out | People and animals. `Wally was knocked out!` |
| healed your Pokemon | healed your company | Guild Hall healer line. |
| PC / Pokemon Storage | Guild Roster | Roster terminal in the Guild Hall. |
| Pokedex | Field Guide | Animals scouted, plus the guild registry of people. |
| send out | step in | `Go, Wally!` becomes `Wally steps in!` No ball throw. |
| come back / return | step back | Recall animation replacement, text first. |

### ✉️ Verb conjugation for invite, exact

| Form | Wording | Example |
|---|---|---|
| Base | invite | `Invite her to join.` |
| Third person | invites | `The Guild Master invites you to try.` |
| Past | invited | `You invited Wally to join your company.` |
| Accepted | joined | `Wally joined your company!` |
| Refused | declined | `Wally declined for now.` |
| Item used | offered a contract | `You offered an Invitation Contract.` |
| Never | caught, captured, tamed | Those words are for nobody in this game. Animals are driven off, defeated, adopted as pets, or left alone. |

## ✅ Safe replacements, apply freely

- 🏷️ Move list and move info type field: old type word becomes the class name. Ember shows `Pyromancer`, not `Fire`. This is a skill family label, and it is the single most visible change in the game.
- 🌳 Skill tree headings, job menu entries, guild names, guild signs, mission board class wanted lines: class names, always.
- 🏰 Every `Pokemon Center` sign, map label, warp name display, and NPC direction line: `Guild Hall`. Towns keep their names. `Oldale Town Guild Hall`.
- 🧑 Opponent introductions and battle text naming the other side: `Guild Member` plus their name and class, for example `Guild Member May, Druid, wants to duel!` Trainer class titles already in the game, Youngster, Lass, Bug Catcher and the rest, stay as people's titles until a later pass renames the worst fits like Bug Catcher.
- 💪 Every stat label on summary, level up, and training screens, per Table 2.
- ✉️ Recruitment dialogue, contract item text, roster screens: invite language per Table 3.
- 🐾 Wild encounter intro: `A wild Poochyena appeared!` stays almost as is, because the animal keeps its species name and sprite. Only the framing changes where needed: `A wild animal blocks the path!` for alphas and pack leaders.
- 📖 Field Guide entries: species names stay for animals. People entries, if the registry lists them, show name, affinity, and current class as three separate fields.

## 🚫 Unsafe replacements, type word must stay

These are the places a blind replace breaks the game's logic in the player's head, even when the code underneath is untouched.

- ⚖️ **Effectiveness text.** `It's super effective!` and `It's not very effective...` stay word for word. Any tutorial or NPC line explaining the chart keeps affinity words: `Fire affinity skills hit Grass affinity hard.` Writing `Pyromancer hits Druid hard` teaches the player that the job decides damage, which is false the moment someone changes jobs.
- 🛡️ **Immunity and resistance text.** Ability and move descriptions that name a type immunity keep the affinity word. `Immune to Ground affinity skills`, not `immune to Geomancer skills`, because a Geomancer job holder using a Warrior skill is not blocked, and a Warrior using a Geomancer skill is.
- 🌦️ **Weather and field boosts.** Sunny Day style text boosts `Fire affinity skills` and weakens `Water affinity skills`. The boost reads the move's affinity, not the user's current job.
- 🔥 **Same affinity bonus.** The old same type attack bonus becomes the same affinity bonus in any explanation text. `Skills matching your affinity hit harder.` Never `skills matching your class`, because class changes and affinity does not.
- 🎯 **Move descriptions that reference a type as a condition.** Conversion style, Hidden Power style, weather ball style, and any `changes type` or `user's type` wording keeps `affinity` language: `The user's affinity becomes the affinity of its first skill.` Rewriting these with class names describes a job change the move does not perform.
- 🧬 **Evolution item text.** Open call whether the evolution item matches type or chosen class. Until Git-FED settles it, item text says `affinity seal` wording only, for example `A seal warm with Fire affinity.` Do not write `Pyromancer seal` yet, because that pre-decides the open call in shipped text.
- 💿 **TM compatibility text.** A TM teaches its skill when the matching job is unlocked. Text reads `Teaches Ember Sigil. Requires the Pyromancer job.` The class name is correct here, and the affinity word would be wrong, because a Fire affinity person who has not unlocked Pyromancer cannot learn it yet. This is the mirror image of the effectiveness rule.
- 🪪 **Summary screen identity fields.** Three separate fields, never merged: `Affinity: Fire`, `Class: Brawler`, `Guild: Brawler Guild` or the guild they actually belong to. A single replaced type field cannot carry both facts, and merging them is how the demotion concept gets lost on the most-read screen in the game.
- 🎣 **Catch words outside recruitment.** Fishing text, pet adoption, item pickup, and `caught in a trap` style lines are not invitation language. `You caught a pet Magikarp!` at a pet pond is fine and stays. Only people get invited.
- 🐕 **Pet text.** Pets are bought, traded, adopted, and shown. Never `invited`, never party members, never in battle text as combatants. `Adopt this Poochyena as a pet?` is the correct verb set.
- 💻 **Code identifiers.** This pass is display text only. Internal names, flags, script labels, species constants, and type constants keep their old names. Renaming identifiers is a separate, riskier pass and buys the player nothing.

## 🔎 Search patterns for the actual text pass

Run these as searches over the text files, then hand check every hit against the safe and unsafe lists above. Order matters: longest phrases first, so `Pokemon Center` is replaced before bare `Pokemon` is reviewed.

1. 🏰 `Pokemon Center`, `POKEMON CENTER`, `Center` standing alone in town dialogue.
2. 🧑 `Trainer`, `TRAINER`, `trainer`, then each trainer class title on its own.
3. ✉️ `catch`, `caught`, `capture`, `tame`, `ball` in dialogue and item text.
4. 💪 `Attack`, `Defense`, `Sp. Atk`, `Sp. Def`, `Speed` as stat labels. Watch `Speed` inside move descriptions about priority, and `Attack` as a plain verb, `the animal attacked`, which stays.
5. 🏷️ Each of the 18 type words, one at a time, every hit classified as job context, safe to replace, or affinity context, keep the type word. `Normal` needs the most care, since it is also an ordinary English word and a status condition word in `returned to normal`.
6. 🐾 Bare `Pokemon` last, hit by hit: party context becomes company or member, wild context becomes animal or the species name, pet context becomes pet, title context stays, since the game is still called Pokemon Emerald Demoted.

## ❓ Open calls this file does not decide

- 🧬 Evolution item matches affinity or chosen class. Text above assumes affinity wording until Git-FED calls it.
- 🔓 Whether every person can unlock all 18 jobs or affinity limits the pool. Guild and job menu text must not promise either way yet.
- 🏷️ Trainer class titles like Bug Catcher, Fisherman, and Bird Keeper: keep, rename to guild-flavored titles, or map each to a class. Later pass.
- 🗺️ Town and region names stay Hoenn as is in this pass. Renaming places is story work, not relabel work.
