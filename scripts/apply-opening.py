#!/usr/bin/env python3
"""Pokemon Emerald Demoted: opening dialogue apply script (Worker 4/5 prep).

Source draft: OPENING-DIALOGUE.md (Dec 28, 2026). Research: BUILD-RESEARCH.md.
Tree validated Dec 28, 2026 at pokeemerald-expansion commit e123b160
("Fixes Rattled activating on Supersweet Syrup after Intimidate activation").

WHAT THIS DOES (30 exact-anchor edits, 6 files, all-or-nothing):
  1. Birch guild registrar speech
       data/text/birch_speech.inc  (8 label blocks; BoyOrGirl validated, unchanged)
       src/strings.c               (gText_ThisIsAPokemon, the Lotad pet moment)
  2. Starter choice as class choice: DRUID / PYROMANCER / CLERIC
       src/starter_choose.c        (4 edits: class/affinity/confirm arrays,
                                    per-class confirm text, label shows class
                                    name + affinity instead of species/category)
       src/strings.c               (gText_BirchInTrouble, gText_ConfirmStarterChoice)
       data/maps/Route101/scripts.inc (4 text blocks: seals in the bag, rescue
                                    aftermath, guild hall + no-catching NPCs)
  3. Wally invitation tutorial, TEXT ONLY (skip with --no-wally)
       data/maps/PetalburgCity_Gym/scripts.inc (8 text blocks)
       data/maps/Route102/scripts.inc          (3 text blocks)

USAGE:
  python3 apply-opening.py            # check only (default), writes nothing
  python3 apply-opening.py --check    # same
  python3 apply-opening.py --apply    # write, after full preflight passes
  python3 apply-opening.py --apply --no-wally
  python3 apply-opening.py --tree /path/to/pokeemerald-expansion

SAFETY PROPERTIES:
  - Every edit is an exact string anchor that must occur exactly once, or be
    already applied (new text present, old absent). Anything else aborts
    BEFORE any file is written. No partial application, ever.
  - Idempotent: re-running --apply on an applied tree is a no-op report.
  - New dialogue lines are audited: visible length must be <= 38 chars
    ({PLAYER}/{RIVAL} counted as 7, {KUN}/{PAUSE n} as 0). Draft target ~34.
  - No species, flags, vars, items, party, or battle code is touched.
    sStarterMon still maps GRASS/FIRE/WATER to Treecko/Torchic/Mudkip
    templates (Bulbasaur/Charmander/Squirtle under IS_FRLG, same affinities).

KNOWN MISMATCHES / DEFERRED (text-first phase, by design):
  - Route 101 animal is ZIGZAGOON in Emerald, not the draft's Poochyena.
    Text says ZIGZAGOON; no species swap in this script.
  - Starter screen still shows animal front sprites, ball graphics, and
    plays the template cry on confirm (PlayCry_Normal in
    Task_AskConfirmStarter). People sprites/cries are the sprite batch.
  - First battle still sends out the template and uses stock battle text.
    Battle intro/tutorial/win text from the draft is NOT in this script.
  - Lab registration scene, Mom, rival house, Route 103 duel: not in this
    script (draft scenes 2, 4, 5). Route 101 aftermath says "guild hall"
    while the warp still lands in the lab map until that relabel lands.
  - Wally: dialogue now teaches invitation, but mechanics are untouched.
    PetalburgCity script still swaps in LoadWallyZigzagoon and runs
    StartWallyTutorialBattle (BATTLE_TYPE_CATCH_TUTORIAL, Ralts lv5), so
    the ball-throw/catch animation will contradict the new text until the
    tutorial battle is replaced. Ralts has no overworld person or lines;
    the draft's Ralts dialogue and player choice are deferred with it.
  - gText_Birch_Pokemon in birch_speech.inc is dead text (no extern, no
    caller; the shown line is gText_ThisIsAPokemon in src/strings.c).
    Updated anyway so no stale professor-era line survives a grep.
  - Speaker tags: Norman keeps the stock "DAD:" tag, Birch drops "PROF."
    for plain "BIRCH:". Draft open call (Professor as old-habit joke)
    still open; Mom/rival lines that carry that joke are out of scope here.
  - After --apply: build, then screenshot proof per BUILD-RESEARCH.md
    (title, Birch boxes, starter label x3, confirm x3, Route 101, Wally).
    PYROMANCER (10 caps) in the 13-tile label window and the 2-line
    confirm text in the 24x4 window are the two layout risks to eyeball.
"""

import argparse
import re
import sys
from pathlib import Path

DEFAULT_TREE = Path(__file__).resolve().parent / "build" / "pokeemerald-expansion"
MAX_VISIBLE = 38


def inc(label, *lines):
    """Build an exact .inc text block: label line + tab-indented .string lines."""
    body = "\n".join(f'\t.string "{line}"' for line in lines)
    return f"{label}\n{body}\n"  # label passed with its trailing : or ::


# Each edit: (relative path, short name, old exact text, new exact text, group)
# group "wally" is skipped under --no-wally; everything else always applies.
EDITS = [
    # ---------------------------------------------------------------- Birch
    ("data/text/birch_speech.inc", "Birch_Welcome registrar intro",
     inc("gText_Birch_Welcome::",
         r"Hi! Sorry to keep you waiting!\p",
         r"Welcome to the world of POKéMON!\p",
         r"My name is BIRCH.\p",
         r"But everyone calls me the POKéMON\n",
         r"PROFESSOR.\p",
         r"$"),
     inc("gText_Birch_Welcome::",
         r"Hi! Sorry to keep you waiting!\p",
         r"Welcome to the world of guilds!\p",
         r"My name is BIRCH.\p",
         r"I keep the guild rolls of HOENN.\p",
         r"Everyone calls me the guild\n",
         r"registrar. Paperwork, mostly.\p",
         r"$"),
     "birch"),
    ("data/text/birch_speech.inc", "Birch_Pokemon dead label, kept consistent",
     inc("gText_Birch_Pokemon::",
         r"This is what we call a “POKéMON.”\p",
         r"\n",
         r"$"),
     inc("gText_Birch_Pokemon::",
         r"This is a POKéMON, a wild animal.\p",
         r"Nobody catches them anymore.\p",
         r"$"),
     "birch"),
    ("data/text/birch_speech.inc", "Birch_MainSpeech demotion history",
     inc("gText_Birch_MainSpeech::",
         r"This world is widely inhabited by\n",
         r"creatures known as POKéMON.\p",
         r"We humans live alongside POKéMON,\n",
         r"at times as friendly playmates, and\l",
         r"at times as cooperative workmates.\p",
         r"And sometimes, we band together\n",
         r"and battle others like us.\p",
         r"But despite our closeness, we don't\n",
         r"know everything about POKéMON.\p",
         r"In fact, there are many, many\n",
         r"secrets surrounding POKéMON.\p",
         r"To unravel POKéMON mysteries,\n",
         r"I've been undertaking research.\l",
         r"That's what I do.\p",
         r"$"),
     inc("gText_Birch_MainSpeech::",
         r"This world used to belong to\n",
         r"POKéMON. Trainers caught them,\l",
         r"raised them, fought with them.\p",
         r"Those days are over.\p",
         r"POKéMON are wild animals now,\n",
         r"and pets for those who love them.\l",
         r"Nobody catches them anymore.\p",
         r"People learned to control their\n",
         r"own minds and the elements.\l",
         r"Now people do the fighting.\p",
         r"We join guilds. We learn skills.\n",
         r"We invite others to stand\l",
         r"with us. That is HOENN now.\p",
         r"$"),
     "birch"),
    ("data/text/birch_speech.inc", "Birch_AndYouAre guild roll",
     inc("gText_Birch_AndYouAre::",
         r"And you are?$"),
     inc("gText_Birch_AndYouAre::",
         r"And you? You are about to write\n",
         r"your name in my roll for the\l",
         r"first time.\p",
         r"But first, tell me a little\n",
         r"about yourself.$"),
     "birch"),
    ("data/text/birch_speech.inc", "Birch_WhatsYourName guild hopeful",
     inc("gText_Birch_WhatsYourName::",
         r"All right.\n",
         r"What's your name?$"),
     inc("gText_Birch_WhatsYourName::",
         r"And your name,\n",
         r"guild hopeful?$"),
     "birch"),
    ("data/text/birch_speech.inc", "Birch_SoItsPlayer fine name for the roll",
     inc("gText_Birch_SoItsPlayer::",
         r"So it's {PLAYER}{KUN}?$"),
     inc("gText_Birch_SoItsPlayer::",
         r"So your name is {PLAYER}{KUN}?\n",
         r"A fine name for the roll.$"),
     "birch"),
    ("data/text/birch_speech.inc", "Birch_YourePlayer moving to Littleroot",
     inc("gText_Birch_YourePlayer::",
         r"Ah, okay!\p",
         r"You're {PLAYER}{KUN} who's moving to my\n",
         r"hometown of LITTLEROOT.\l",
         r"I get it now!\p",
         r"$"),
     inc("gText_Birch_YourePlayer::",
         r"{PLAYER}{KUN}!\p",
         r"Your family is moving to\n",
         r"LITTLEROOT TOWN, a quiet place\l",
         r"at the edge of the wilds.\p",
         r"$"),
     "birch"),
    ("data/text/birch_speech.inc", "Birch_AreYouReady register, mind the animals",
     inc("gText_Birch_AreYouReady::",
         r"All right, are you ready?\p",
         r"Your very own adventure is about\n",
         r"to unfold.\p",
         r"Take courage, and leap into the\n",
         r"world of POKéMON where dreams,\l",
         r"adventure, and friendships await!\p",
         r"Well, I'll be expecting you later.\n",
         r"Come see me in my POKéMON LAB.\p",
         r"$"),
     inc("gText_Birch_AreYouReady::",
         r"Register at the guild hall,\n",
         r"choose your class, and make\l",
         r"your name known, {PLAYER}{KUN}!\p",
         r"I will see you in LITTLEROOT.\n",
         r"Mind the tall... no. Mind the\l",
         r"animals on the road!\p",
         r"$"),
     "birch"),
    ("src/strings.c", "gText_ThisIsAPokemon wild animal (Lotad moment)",
     r'const u8 gText_ThisIsAPokemon[] = _("This is what we call a “POKéMON.”{PAUSE 96}\p");',
     r'const u8 gText_ThisIsAPokemon[] = _("This is a POKéMON, a wild animal.{PAUSE 96}\p");',
     "birch"),

    # ------------------------------------------------------- Starter = class
    ("src/strings.c", "gText_BirchInTrouble guild seal",
     r'const u8 gText_BirchInTrouble[] = _("PROF. BIRCH is in trouble!\nRelease a POKéMON and rescue him!");',
     r'const u8 gText_BirchInTrouble[] = _("BIRCH is in trouble!\nTake a guild seal and rescue him!");',
     "starter"),
    ("src/strings.c", "gText_ConfirmStarterChoice generic fallback",
     r'const u8 gText_ConfirmStarterChoice[] = _("Do you choose this POKéMON?");',
     r'const u8 gText_ConfirmStarterChoice[] = _("Take this guild seal?\nThis registers your class.");',
     "starter"),
    ("src/starter_choose.c", "class/affinity/confirm arrays after sStarterMon",
     """static const u16 sStarterMon[STARTER_MON_COUNT] =
{
    GRASS_STARTER,
    FIRE_STARTER,
    WATER_STARTER,
};
""",
     """static const u16 sStarterMon[STARTER_MON_COUNT] =
{
    GRASS_STARTER,
    FIRE_STARTER,
    WATER_STARTER,
};

// Demoted: starter choice is class choice. The three template slots stay
// (Grass/Fire/Water); the seal the player takes registers their class.
static const u8 *const sStarterClassNames[STARTER_MON_COUNT] =
{
    _("DRUID"),
    _("PYROMANCER"),
    _("CLERIC"),
};

static const u8 *const sStarterAffinityNames[STARTER_MON_COUNT] =
{
    _("GRASS AFFINITY"),
    _("FIRE AFFINITY"),
    _("WATER AFFINITY"),
};

static const u8 *const sStarterConfirmTexts[STARTER_MON_COUNT] =
{
    _("The DRUID seal?\\nRoots, spores, and patience."),
    _("The PYROMANCER seal?\\nFire first, questions later."),
    _("The CLERIC seal?\\nHealing tides, a steady hand."),
};
""",
     "starter"),
    ("src/starter_choose.c", "per-class confirm text in Task_AskConfirmStarter",
     "    AddTextPrinterParameterized(0, FONT_NORMAL, gText_ConfirmStarterChoice, 0, 1, 0, NULL);",
     "    AddTextPrinterParameterized(0, FONT_NORMAL, sStarterConfirmTexts[gTasks[taskId].tStarterSelection], 0, 1, 0, NULL);",
     "starter"),
    ("src/starter_choose.c", "label category buffer becomes const pointer",
     "    u8 categoryText[32];",
     "    const u8 *categoryText;",
     "starter"),
    ("src/starter_choose.c", "label shows affinity + class, not species",
     """    enum Species species = GetStarterPokemon(selection);
    CopyMonCategoryText(species, categoryText);
    speciesName = GetSpeciesName(species);
""",
     """    categoryText = sStarterAffinityNames[selection];
    speciesName = sStarterClassNames[selection];
""",
     "starter"),
    ("data/maps/Route101/scripts.inc", "Route101 PleaseHelp three guild seals",
     inc("Route101_Text_PleaseHelp:",
         r"Hello! You over there!\n",
         r"Please! Help!\p",
         r"In my BAG!\n",
         r"There's a POKé BALL!$"),
     inc("Route101_Text_PleaseHelp:",
         r"Hello! You over there!\n",
         r"Please! Help!\p",
         r"In my BAG! There are three\n",
         r"guild seals! Take one!\p",
         r"The seal registers your class!\n",
         r"Then drive this animal off!$"),
     "starter"),
    ("data/maps/Route101/scripts.inc", "Route101 YouSavedMe brand new class",
     inc("Route101_Text_YouSavedMe:",
         r"PROF. BIRCH: Whew…\p",
         r"I was in the tall grass studying wild\n",
         r"POKéMON when I was jumped.\p",
         r"You saved me.\n",
         r"Thanks a lot!\p",
         r"Oh?\p",
         r"Hi, you're {PLAYER}{KUN}!\p",
         r"This is not the place to chat, so come\n",
         r"by my POKéMON LAB later, okay?$"),
     inc("Route101_Text_YouSavedMe:",
         r"BIRCH: Whew…\p",
         r"That wild ZIGZAGOON had me\n",
         r"treed. Animals don't listen\l",
         r"to registrars, apparently!\p",
         r"You saved me, {PLAYER}{KUN}.\n",
         r"And with a brand new class!\p",
         r"Come back to the guild hall.\n",
         r"I will write you into the\l",
         r"roll properly.$"),
     "starter"),
    ("data/maps/Route101/scripts.inc", "Route101 NPC guild hall in Oldale",
     inc("Route101_Text_TakeTiredPokemonToPokeCenter:",
         r"If POKéMON get tired, take them to\n",
         r"a POKéMON CENTER.\p",
         r"There's a POKéMON CENTER in OLDALE\n",
         r"TOWN right close by.$"),
     inc("Route101_Text_TakeTiredPokemonToPokeCenter:",
         r"If your company gets tired,\n",
         r"rest at a guild hall.\p",
         r"There's a guild hall in OLDALE\n",
         r"TOWN right close by.$"),
     "starter"),
    ("data/maps/Route101/scripts.inc", "Route101 NPC wild animals, invite people",
     inc("Route101_Text_WildPokemonInTallGrass:",
         r"Wild POKéMON will jump out at you in\n",
         r"tall grass.\p",
         r"If you want to catch POKéMON, you have\n",
         r"to go into the tall grass and search.$"),
     inc("Route101_Text_WildPokemonInTallGrass:",
         r"Wild animals roam the roads.\n",
         r"Mind them, respect them.\p",
         r"People are not caught, either.\n",
         r"You invite them to join you.$"),
     "starter"),

    # ------------------------------------------------- Wally invitation text
    ("data/maps/PetalburgCity_Gym/scripts.inc", "Norman guild master intro",
     inc("PetalburgCity_Gym_Text_DadYoureHereWithYourPokemon:",
         r"DAD: Hm?\p",
         r"Well, if it isn't {PLAYER}!\n",
         r"So you're all finished moving in?\p",
         r"I'm surprised that you managed to\n",
         r"get here by yourself.\p",
         r"Oh, I see.\n",
         r"You're with your POKéMON.\p",
         r"Hm… Then I guess you're going to\n",
         r"become a TRAINER like me, {PLAYER}.\p",
         r"That's great news!\n",
         r"I'll be looking forward to it!$"),
     inc("PetalburgCity_Gym_Text_DadYoureHereWithYourPokemon:",
         r"DAD: Hm?\p",
         r"Well, if it isn't {PLAYER}!\n",
         r"So you're all finished moving in?\p",
         r"Birch wrote ahead about you.\n",
         r"A new guild member already.\p",
         r"I am NORMAN, guild master of\n",
         r"PETALBURG. Licenses are\l",
         r"earned here, not given.\p",
         r"I'll be looking forward to\n",
         r"seeing you grow, {PLAYER}.$"),
     "wally"),
    ("data/maps/PetalburgCity_Gym/scripts.inc", "Wally wants to register",
     inc("PetalburgCity_Gym_Text_WallyIdLikeAPokemon:",
         r"Um… I…\n",
         r"I'd like to get a POKéMON, please…$"),
     inc("PetalburgCity_Gym_Text_WallyIdLikeAPokemon:",
         r"Um… I…\n",
         r"I'd like to register, please…$"),
     "wally"),
    ("data/maps/PetalburgCity_Gym/scripts.inc", "Wally cannot invite anyone",
     inc("PetalburgCity_Gym_Text_WallyIveNeverCaughtAPokemon:",
         r"WALLY: I'm going to go stay with my\n",
         r"relatives in VERDANTURF TOWN.\p",
         r"I thought I would be lonely by myself,\n",
         r"so I wanted to take a POKéMON along.\p",
         r"But I've never caught a POKéMON before.\n",
         r"I don't know how…$"),
     inc("PetalburgCity_Gym_Text_WallyIveNeverCaughtAPokemon:",
         r"WALLY: I'm going to go stay with my\n",
         r"relatives in VERDANTURF TOWN.\p",
         r"I want to register first and\n",
         r"build a company of my own.\p",
         r"But I cannot bring myself to\n",
         r"invite anyone. I don't know how…$"),
     "wally"),
    ("data/maps/PetalburgCity_Gym/scripts.inc", "Norman sends player with Wally",
     inc("PetalburgCity_Gym_Text_DadPlayerGoWithWally:",
         r"DAD: {PLAYER}, you heard that,\n",
         r"right?\p",
         r"Go with WALLY and make sure that he\n",
         r"safely catches a POKéMON.$"),
     inc("PetalburgCity_Gym_Text_DadPlayerGoWithWally:",
         r"DAD: {PLAYER}, you heard that,\n",
         r"right?\p",
         r"Go with WALLY. Walk him through\n",
         r"his first invitation.$"),
     "wally"),
    ("data/maps/PetalburgCity_Gym/scripts.inc", "Norman lends his seal (text only)",
     inc("PetalburgCity_Gym_Text_IllLoanYouMyZigzagoon:",
         r"WALLY, here, I'll loan you my POKéMON.\p",
         r"WALLY received a ZIGZAGOON!$"),
     inc("PetalburgCity_Gym_Text_IllLoanYouMyZigzagoon:",
         r"WALLY, here. Take my seal of\n",
         r"introduction. It says you\l",
         r"travel under my name.\p",
         r"WALLY received NORMAN's SEAL!$"),
     "wally"),
    ("data/maps/PetalburgCity_Gym/scripts.inc", "Invitation contract, talk/terms/contract",
     inc("PetalburgCity_Gym_Text_WallyThankYouAndDadGivesPokeBall:",
         r"WALLY: Oh, wow!\n",
         r"A POKéMON!\p",
         r"DAD: Hm. I'll give you a POKé BALL, too.\n",
         r"Go for it!\p",
         r"WALLY received a POKé BALL!$"),
     inc("PetalburgCity_Gym_Text_WallyThankYouAndDadGivesPokeBall:",
         r"WALLY: Oh, wow!\n",
         r"Your seal, Guild Master!\p",
         r"DAD: Hm. And an INVITATION\n",
         r"CONTRACT, too. Talk first.\l",
         r"Terms second. Contract last.\p",
         r"WALLY received an INVITATION\n",
         r"CONTRACT!$"),
     "wally"),
    ("data/maps/PetalburgCity_Gym/scripts.inc", "Wally thanks, Ralts signed",
     inc("PetalburgCity_Gym_Text_WallyThankYouBye:",
         r"WALLY: Thank you, yes, it did.\n",
         r"Here's your POKéMON back.\p",
         r"{PLAYER}, thank you for coming along\n",
         r"with me.\p",
         r"You two are why I was able to catch\n",
         r"my POKéMON.\p",
         r"I promise I'll take really good\n",
         r"care of it.\p",
         r"Oh! My mom's waiting for me,\n",
         r"so I have to go!\p",
         r"Bye, {PLAYER}!$"),
     inc("PetalburgCity_Gym_Text_WallyThankYouBye:",
         r"WALLY: Thank you, yes, it did.\p",
         r"Here's your seal back.\p",
         r"{PLAYER}, thank you for coming\n",
         r"along with me.\p",
         r"You two are why RALTS signed\n",
         r"beside my name.\p",
         r"I promise I'll be a real guild\n",
         r"member when we meet again.\p",
         r"Oh! My mom's waiting for me,\n",
         r"so I have to go!\p",
         r"Bye, {PLAYER}!$"),
     "wally"),
    ("data/maps/PetalburgCity_Gym/scripts.inc", "Norman license road advice",
     inc("PetalburgCity_Gym_Text_DadGoCollectBadges:",
         r"DAD: Now…\p",
         r"{PLAYER}, if you want to become a\n",
         r"strong TRAINER, here's my advice.\p",
         r"Head for RUSTBORO CITY beyond this\n",
         r"town.\p",
         r"There, you should challenge\n",
         r"the GYM LEADER, ROXANNE.\p",
         r"After her, go on to other POKéMON\n",
         r"GYMS and defeat their LEADERS.\p",
         r"Collect BADGES from them,\n",
         r"understood?\p",
         r"Of course, I'm a GYM LEADER, too.\n",
         r"We'll battle one day, {PLAYER}.\p",
         r"But that's only after you become\n",
         r"stronger.$"),
     inc("PetalburgCity_Gym_Text_DadGoCollectBadges:",
         r"DAD: Now…\p",
         r"{PLAYER}, if you want to make\n",
         r"your name, here's my advice.\p",
         r"Head for RUSTBORO CITY beyond\n",
         r"this town.\p",
         r"There, face the guild master,\n",
         r"ROXANNE, in her license trial.\p",
         r"Earn licenses from the guild\n",
         r"masters. That is the road.\p",
         r"Of course, I'm a guild master,\n",
         r"too. We'll duel one day,\l",
         r"{PLAYER}.\p",
         r"But that's only after you\n",
         r"become stronger.$"),
     "wally"),
    ("data/maps/Route102/scripts.inc", "Wally rehearses the invitation",
     inc("Route102_Text_WatchMeCatchPokemon:",
         r"WALLY: {PLAYER}…\n",
         r"POKéMON hide in tall grass like this,\l",
         r"don't they?\p",
         r"Please watch me and see if I can\n",
         r"catch one properly.\p",
         r"…Whoa!$"),
     inc("Route102_Text_WatchMeCatchPokemon:",
         r"WALLY: {PLAYER}…\n",
         r"There she is. RALTS, the PSION\l",
         r"hopeful by the pond.\p",
         r"I... I can't. My voice won't...\p",
         r"No. It's my invitation.\n",
         r"Watch me say it plainly.\p",
         r"…Whoa!$"),
     "wally"),
    ("data/maps/Route102/scripts.inc", "Wally she said yes",
     inc("Route102_Text_WallyIDidIt:",
         r"WALLY: I did it… It's my…\n",
         r"My POKéMON!$"),
     inc("Route102_Text_WallyIDidIt:",
         r"WALLY: She said yes…\n",
         r"RALTS signed beside my name!$"),
     "wally"),
    ("data/maps/Route102/scripts.inc", "Back to the hall",
     inc("Route102_Text_LetsGoBack:",
         r"{PLAYER}, thank you!\n",
         r"Let's go back to the GYM!$"),
     inc("Route102_Text_LetsGoBack:",
         r"{PLAYER}, thank you!\n",
         r"Let's go back to the hall!$"),
     "wally"),
]

# Anchors that must exist exactly once but are intentionally NOT edited.
VALIDATE_ONLY = [
    ("data/text/birch_speech.inc", "BoyOrGirl stays stock",
     inc("gText_Birch_BoyOrGirl::",
         r"Are you a boy?\n",
         r"Or are you a girl?$")),
    ("data/maps/PetalburgCity_Gym/scripts.inc", "DadOhYoureWallyRight stays",
     inc("PetalburgCity_Gym_Text_DadOhYoureWallyRight:",
         r"DAD: Hm? You're… Uh… Oh, right.\n",
         r"You're WALLY, right?$")),
    ("data/maps/PetalburgCity_Gym/scripts.inc", "DadHmISee stays",
     inc("PetalburgCity_Gym_Text_DadHmISee:",
         r"DAD: Hm. I see.$")),
    ("data/maps/PetalburgCity_Gym/scripts.inc", "WallyOhWowThankYou stays",
     inc("PetalburgCity_Gym_Text_WallyOhWowThankYou:",
         r"WALLY: Oh, wow!\n",
         r"Thank you!$")),
    ("data/maps/PetalburgCity_Gym/scripts.inc", "WouldYouReallyComeWithMe stays",
     inc("PetalburgCity_Gym_Text_WouldYouReallyComeWithMe:",
         r"{PLAYER}… Would you really come\n",
         r"with me?$")),
    ("data/maps/PetalburgCity_Gym/scripts.inc", "DadSoDidItWorkOut stays",
     inc("PetalburgCity_Gym_Text_DadSoDidItWorkOut:",
         r"DAD: So, did it work out?$")),
    ("src/starter_choose.c", "sStarterMon species slots untouched",
     "    GRASS_STARTER,\n    FIRE_STARTER,\n    WATER_STARTER,"),
    ("src/starter_choose.c", "cry on confirm still present (deferred)",
     "    PlayCry_Normal(GetStarterPokemon(gTasks[taskId].tStarterSelection), 0);"),
]


def visible_len(line):
    s = line
    s = s.replace("{PLAYER}", "1234567").replace("{RIVAL}", "1234567")
    s = re.sub(r"\{PAUSE \d+\}", "", s)
    s = s.replace("{KUN}", "")
    s = re.sub(r"\\[npl]$", "", s)
    s = s.rstrip("$")
    return len(s)


def audit_new_text(edits):
    problems = []
    for _path, name, _old, new, _group in edits:
        for m in re.finditer(r'\.string "([^"]*)"', new):
            n = visible_len(m.group(1))
            if n > MAX_VISIBLE:
                problems.append(f"{name}: line {n} chars > {MAX_VISIBLE}: {m.group(1)!r}")
        for m in re.finditer(r'_\("([^"]*)"\)', new):
            for part in m.group(1).split(r"\n"):
                n = visible_len(part)
                if n > MAX_VISIBLE:
                    problems.append(f"{name}: C line {n} chars > {MAX_VISIBLE}: {part!r}")
    return problems


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--apply", action="store_true", help="write changes (default: check only)")
    ap.add_argument("--check", action="store_true", help="validate anchors, write nothing (default)")
    ap.add_argument("--no-wally", action="store_true", help="skip the 11 Wally text edits")
    ap.add_argument("--tree", type=Path, default=DEFAULT_TREE)
    args = ap.parse_args()

    tree = args.tree
    if not (tree / "data/text/birch_speech.inc").is_file():
        print(f"FAIL: tree not found or incomplete: {tree}")
        return 2

    edits = [e for e in EDITS if not (args.no_wally and e[4] == "wally")]
    problems = audit_new_text(edits)
    if problems:
        print("FAIL: line-length audit")
        for p in problems:
            print(" ", p)
        return 1

    # Preflight everything in memory. Nothing is written unless all pass.
    contents = {}
    pending = already = 0
    per_file = {}
    for path, name, old, new, _group in edits:
        if path not in contents:
            contents[path] = (tree / path).read_text(encoding="utf-8")
        text = contents[path]
        n_old, n_new = text.count(old), text.count(new)
        if n_new == 1 and (n_old == 0 or old in new):
            # Already applied. The old-in-new case is the arrays insertion,
            # whose new text contains the sStarterMon anchor it follows.
            already += 1
            print(f"  DONE   {path} :: {name} (already applied)")
        elif n_old == 1 and n_new == 0:
            contents[path] = text.replace(old, new, 1)
            pending += 1
            per_file[path] = per_file.get(path, 0) + 1
            print(f"  EDIT   {path} :: {name}")
        else:
            problems.append(f"{path} :: {name}: old x{n_old}, new x{n_new} (want old x1/new x0 or old x0/new x1)")

    for path, name, anchor in VALIDATE_ONLY:
        if args.no_wally and "Petalburg" in path:
            continue
        text = contents.get(path) or (tree / path).read_text(encoding="utf-8")
        n = text.count(anchor)
        if n == 1:
            print(f"  KEEP   {path} :: {name}")
        else:
            problems.append(f"{path} :: {name}: validate-only anchor x{n} (want x1)")

    if problems:
        print(f"\nFAIL: {len(problems)} problem(s), nothing written:")
        for p in problems:
            print(" ", p)
        return 1

    print(f"\n{len(edits)} edits across {len(set(e[0] for e in edits))} files: "
          f"{pending} pending, {already} already applied, "
          f"{len(VALIDATE_ONLY)} validate-only anchors OK.")
    for path in sorted(per_file):
        print(f"  {path}: {per_file[path]} edit(s)")

    if not args.apply:
        print("CHECK ONLY: no files written. Re-run with --apply to write.")
        return 0
    if pending == 0:
        print("APPLY: nothing to do, tree already has the opening dialogue.")
        return 0
    for path in per_file:
        (tree / path).write_text(contents[path], encoding="utf-8")
    print(f"APPLIED: wrote {len(per_file)} file(s), {pending} edit(s). "
          "Build + screenshot proof still owed (see header).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
