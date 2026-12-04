# Sands of Faith V2 & *Outremer Legacy* DLC

> Historical, tactical, and systemic overhaul for **Mount & Blade: Warband (1.174)** set in the **12th-century Levant** (*Outremer*, Military Orders, and Zengid/Ayyubid/Seljuk realms), built upon *Sands of Faith v2.3*.

---

## Official Download (Full Mod & DLC)

Binary game assets (`Textures/`, `Resource/`, `SceneObj/`, `Sounds/`, `Music/` — ~3.2 GB) are excluded from Git and distributed exclusively as a standalone playable package:

- **[Download Sands of Faith V2 + Outremer Legacy DLC (Google Drive)](https://drive.google.com/file/d/1MdUGGgeACtERzMVX9ZP04UpRKpU_1Xj_/view)**
  *(Status: **In Active Development** — this permanent official link will host playable builds as milestones are released).*

---

## Overview

**Sands of Faith V2** transforms the classic 12th-century Crusades sandbox into a deep historical simulation where wars are won through formation discipline, desert logistics, siegecraft, and diplomacy—and fortunes can be built without ever looting a peasant village.

### Historical Setting & Factions
- **Playable Realms & Orders:** Kingdom of Jerusalem, Principality of Antioch, Sultanate of Rum, Knights Templar, Knights Hospitaller, and the Ayyubid Sultanate (plus custom player kingdoms and chapters).
- **Institutional Asymmetry:** Secular realms operate through noble houses, royal courts (*Haute Cour* / *Diwan*), and dynastic succession, whereas Monastic Military Orders govern through **Chapter Elections** and **Commanderies**.
- **Cumulative Social Ascent (*Homines Novi*):** Rise organically through 6 cumulative ranks—preserving every hard-earned capability along the way:
  1. **Commoner / Enlisted Soldier** (*Freelancer* & camp management)
  2. **Sergeant / Tournament Champion** (minor titles, noble patronage, small recruiters)
  3. ***Fief de Bourse* / *Iqta* Holder** (customs/market stipends, outposts, road patrols)
  4. **Baron / Castle or Village Lord** (profitable villages, garrisons, plebeian captains, local courts)
  5. **Great Officer of the Realm** (*Seneschal/Wazir*, *Constable/Atabeg*, *Chancellor/Qadi*)
  6. **King, Sultan, or Grand Master** (full diplomacy, dynastic marriages, Order chapters, high intrigue)

---

## Planned Features & Overhaul Scope (234 Additions)

The project spans **13 OpenSpec modules across 5 playable phases**, delivering **159 gameplay mechanics** and **75 modern UI upgrades**:

### 1. Toolchain & Baseline v2.3 Stability Fixes
- **Cross-Platform Source Recovery:** `.NET 10` Warband Decompiler CLI + `Python 3` Module System compiler verified with **100% token-for-token round-trip parity** against baseline `.txt` data.
- **Critical Bug & Exploit Fixes:** Fixes outpost demolition crashes (`p_main_party` guard) and zero-wage garrison exploits; repairs fort scene inspection crashes; restores *Freelancer* post-captivity return dialogues; resolves *Auxiliary Player* vs. *Change Commander* conflicts; fixes *Diplomacy* policy slot bugs and tournament noble reaction slots.

### 2. Tactical Battles, Levantine Climate & Epic Warfare
- **Core Combat Repairs:** Restores functional spear bracing (with animations and damage credit), shield bash keybindings, balanced 6-wave attacker/defender reinforcements, and historical faction AI doctrines.
- **12th-Century Formations (`0–8` Divisions):** *La Boîte* hollow fighting march (Arsuf 1191), planted anti-cavalry spear walls, discipline-preserving slow advance/retreat, and 1-click division presets.
- **Smart Tactical Orders:** Dynamic mount whistle (`M`), morale-boosting warcries (`N`), **Karr wa-Farr** feigned-retreat horse archery state machine, and synchronized ranged fire (*Massive Volley* shock vs. *Jaffa Alternating Crossbow Ranks*).
- **Retreat & Live Reinforcements:** Fighting rear-guard evacuation at map borders, baggage-drop decoys, fortress refuge, fast couriers summoning **live battlefield relief columns** at the sound of warhorns, pre-battle parleys, champion duels, war councils, and desert water/forage attrition.
- **Climate, Terrain & Legacy:** *Khamsin* sandstorms, midday heavy-armor heatstroke, torchlit night battles, *wadi* and palm-grove ambushes, strategic river/ford battles (Jordan, Orontes, Nile), camp training doctrines, physical *Gonfalon*/*Sanjak* banners, combat fatigue & line rotation, **Emergent Nemesis System**, named scarred squad veterans, Bedouin/Turcopole scouts, pilgrim/*ghazi* fervor, pre-battle scouting, and campaign war chronicles.

### 3. Multi-Path Sieges, Naval Combat & Living Camp
- **Advanced Siegecraft:** Sapping tunnels & defensive counter-mines, night commando gate infiltration, counter-battery trebuchets/mangonels, Greek fire & *naffatun* naphtha grenadiers, total starvation blockades vs. night smugglers, honorable white-flag capitulations, bribed postern gates, garrison sorties, and two-stage **concentric citadels** (Jerusalem, Krak des Chevaliers, Kerak).
- **Mediterranean Naval Warfare:** Port-to-port sea travel (Acre, Tyre, Jaffa, Tripoli, St. Simeon, Alexandria), galley & dromon boarding combat, corsair letters of marque, contested amphibious beach landings, military port blockades, Genoese/Venetian/Pisan/Egyptian auxiliary fleet contracts, and post-storm shipwreck rescues.
- **Living Camp:** Modular fortified camps (palisades, ditches, stakes), mobile field smithy/fletcher, clean big-game hunting & foraging, and frontier watchtowers.

### 4. Honorable Levantine Economy (Wealth Without Raiding Villages)
- **Mediterranean Banking & Trade:** **Templar Banking** & bills of exchange, Islamic **Hawala** transfer network, Italian maritime **Fondaco** concessions, seasonal spice/silk/Tyrian glass cycles, passive **Commenda** caravan investments, noble auctions for Arabian horses/Damascus steel/relics, strategic resource monopolies (Dead Sea salt, Tyre sugar, Jericho balsam, Rum alum), multi-tier guild workshops, smart tariffs, regional *khans*/cisterns/roads, civic reconstruction tenders, collateralized loans to indebted lords, *Asil* & destrier horse breeding, engineering public works, merchant credit ratings, currency inflation crises, and regional trade security memory.
- **Economic Quality of Life:** Automated factor/caravan trade rules, city price correspondents, weekly deficit & liquidity alerts, paid caravan fast-travel/escort, rentable city warehouses, and an integrated financial/diplomatic deadline calendar.

### 5. Commoner Progression, Profitable Villages, Tournaments & Contracts
- **Meaningful Tournaments & Honor:** Cooldown-balanced high-stakes tournaments granting minor court titles and *fief de bourse* patronage; **Commander Trust** rewarding low-casualty victories while punishing senseless slaughters or unjust raids.
- **Realistic Medieval Villages:** Replaces ahistorical gold mines with irrigation, mills, local markets, smithies, granaries, defensive village militias, and castle food/recruit supply lines yielding sustainable net income (`500–1,300` denars/week).
- **Guilds, Scholarship & Non-Raid Combat:** 4-tier guild contract boards, tangible campaign milestones, reactive epithets, non-combat career legacies, *Scriptorium* / *Bayt al-Hikma* scholar translations, practical guild apprenticeships, branching regional crisis arcs, countable NPC favors, named outlaw bounties, seasonal *Easter* & *Hajj* pilgrim escorts, spice caravan escorts, objective-based mercenary contracts, prisoner convoy rescues, ruin/oasis/relic expeditions, border patrols, Military Order & *Futuwwa*/*Ghazi* contracts, honorable garrison prisoner turn-ins, and military supply interdiction.

### 6. Household, Cultural Court, Companions & Living Diplomacy
- **Evolving Court & Governance:** Camp Quartermaster from day one; historical Crusader vs. Islamic court titles with unique powers per office; proactive internal vs. war council reports; map recruiters; capped garrisons/patrols; periodic court audiences; cross-cultural minority cohesion; and peaceful refugee settlement.
- **Companions & Plebeian Captains:** Gradual companion trust/respect earned through deeds and favors, unlocking independent commoner captains and royal elevation to Baron/Commander.
- **High Intrigue, Dynasty & Geopolitics:** Covert lord/princess kidnappings, supply sabotage, courier interception, aging dynastic heirs with tutoring & diplomatic marriages, personality-driven alliances & betrayals, *Waqf* foundations, *Sulh* arbitration, franchise charters, cultural gifts, **Hashashin** (Masyaf) intelligence & warning daggers, Patriarchate/*Ulama* diplomacy, war embargoes & smuggling, political exiles, economic espionage, *Aman* noble hostages, Byzantine/Papal/Abbasid embassies, Order vs. Commune port rivalries, spring Crusader fleets, Syrian earthquakes, locust plagues, and *Hajj* waves.

### 7. Modern Graphical UI Overhaul (`55` Base UI Upgrades) & 4-Act Campaign
- **Unified `1000x750` Panels & Portolan HUD:** Unified House/Host, Villages/Supply, Diplomacy/Dynasty/Intrigue, and Battle Tactical panels; portolan radial order wheel with native tactical pause; parchment minimap; compact division cards; radial shield/ammo HUD; dual ratio/morale wave bar; filtered kill feed; directional hit/block indicators; projected horizon seals; volley/*Karr wa-Farr* readiness meter; and tactical terrain overlays.
- **Campaign, Trade, Troop & Accessibility UI:** Unified campaign top bar; astrolabe time/weather medallion; strategic map layer filters; hierarchical tooltips; wax-seal toast notifications; collapsible quest tracker; patrol/siege/refuge range rings; quick settlement/oasis search; settlement status micro-emblems; custom map pins; side-by-side gear comparison; loot category filters; relative price badges (`Bargain/Fair/High`); visual budget breakdown; encumbrance speed meter; ration autonomy bar; item locks & bulk-sell preview; unmet requirement highlights; rumor age tracking; workshop/bank ROI cards; interactive faction troop trees; companion gear matrix; companion affinity web; batch garrison transfers (`+1/+5/+10/All`); lord dossiers; grouped troop upgrades; division composition charts; court org chart; health/desertion indicator; active detachment panel; dynamic Crusader/Islamic visual themes; dual tabular typography; illuminated manuscript loading screens; visual post-battle report; in-game **Codex of the Levant**; contextual hotkey bar; 1080p/1440p layout presets; colorblind/high-contrast mode; interactive map character creation; and HUD opacity/photo mode.
- **4-Act Campaign, Cinematics & Audio:** Optional 4-Act progression vs. pure Sandbox; **4 Victory Conditions** (*Military Hegemony*, *Peace of the Levant*, *Merchant Prince*, *Grand Master*) culminating in a Great Crusade or Unified Jihad Endgame Crisis; **3D In-Engine + Illuminated Manuscript Cinematics**; live tavern/market rumors; culturally distinct dynamic music; and planned **ElevenLabs** voice acting & positional 3D battle cries.

---

## Expansion DLC: *Blood, Honor & Legacy of Outremer* (`+40` Additions)

Built seamlessly atop V2's pre-allocated savegame-compatible architecture:

### 20 Extra High-Impact Gameplay Features
1. **Personal Sworn Bodyguard (*Mesnie* / *Khassakiyya*):** Recruit, name, and equip 4–12 elite retainers with custom heraldry and battlefield vows (*Protect my life* / *Avenge me if I fall*).
2. **Live Heroic Battlefield Events (*"The King Has Fallen!"*):** Hold a 45-second defensive ring around an unhorsed allied monarch or close friend to prevent capture, earn a life debt, and surge army morale.
3. **Mid-Battle Horn Defections:** Secretly bribed or blackmailed enemy vassals lower their banners at your warhorn signal and strike their own king's flank mid-battle.
4. **Physical Major Sacred Relics on Campaign (Hattin 1187 Risk):** March with the *True Cross* or Caliphal standards for massive fervor—or risk realm-wide morale collapse and an emergency Crusade/Jihad if lost in defeat.
5. **Chivalric *Worthy Foe* Rivalry (Saladin & Richard Code):** Fighting cleanly and honoring captives of a noble rival builds mutual respect—unlocking truce physicians, replacement warhorses in battle, and exclusive peace terms.
6. **Naval Fire Ships (*Brulotes*):** Launch tar-and-naphtha fire vessels at night to shatter superior enemy port blockades.
7. **Siege Psychological Warfare:** Nighttime Ayyubid *naqqara* war-drums draining defender morale, multilingual amnesty arrows sparking desertions, or ruthless intimidation at heavy cost to Honor.
8. **Real-Time Village Rescues:** Arrive mid-raid to defend fleeing villagers and grain carts before fires spread, directly preserving village prosperity.
9. **Trial by Combat (*Gage de Bataille*):** Settle treason charges, fief disputes, or honor feuds by sword in the *Haute Cour* personally or via a companion champion.
10. **Solemn Crusade / *Nadr* Vows:** Swear timed public oaths at the Holy Sepulchre, Krak, or Umayyad Mosque for volunteer zealots and legendary piety—or suffer disgrace if broken.
11. **Midnight *Fida'i* (*Hashashin*) Tent Ambushes:** Antagonize Masyaf or ruthless rivals and risk waking to a warning dagger beside your pillow—or fighting assassins in light mail inside your tent at night.
12. **Deep Undercover City Infiltration:** Sneak into hostile cities as a pilgrim or merchant to bribe jailers, sabotage siege cisterns, or meet traitors using Persuasion and Levantine languages.
13. **Historical Wounds, Epidemics & Levantine Medicine (*Bimaristan* / St. Lazarus):** Treat campaign scars at great hospitals in Damascus or Jerusalem, or embrace the fearless **Knights of St. Lazarus** path.
14. **Post-Siege Spoils Disputes & Camp Mutinies:** Negotiate citadel banners, treasury shares, and mercy after joint conquests—or quell mercenary mutinies with gold, speeches, or steel.
15. **Bespoke Named Heirloom Weapons:** Commission custom Damascus blades or Frankish armor from master smiths that gain renown and intimidation as you defeat famous lords, passed down to your heir.
16. **Found Your Own Military Order or *Ribat* Brotherhood:** Grant a castle charter defining your chapter's doctrine, heraldry, and equipment to attract unique elite knights.
17. **Royal Falconry Hunts & *Hudna* Truce Banquets:** Bond with rival Frankish barons and Muslim emirs during truces—or survive staged "hunting accidents."
18. **Grand International *Furusiya* & Truce Tournament:** Biannual festival in Acre or Damascus featuring **Mounted Lance Jousting**, **Horse-Archery *Qabaq***, and **Grand Melee** across all 6 factions.
19. **Playable Dynastic Succession (*"The King Is Dead, Long Live the Heir"*):** Abdicate in old age or continue playing as your adult heir (or elected Order successor), inheriting fiefs, heirloom weapons, nemeses, and a **Succession Crisis**.
20. **Rebuilding 5 Historical Wonders of the Holy Land:** Late-game prestige megaprojects (*Harbor of the Chain in Acre*, *Great Hospital of St. John in Jerusalem*, *Nur al-Din Bimaristan in Damascus*, *Pharos & Arsenal of Alexandria*, *Concentric Citadel of Krak*) granting realm-wide bonuses.

### 20 Advanced DLC UI Improvements
1. **Pre-Battle *Sand Table* Deployment:** Place divisions (`0–8`), formations, and opening orders on a topographic sketch before spawning when scouting is active.
2. **Interactive Overhead Siege Planner:** Bird's-eye fortress map displaying wall integrity, sap/counter-mine tunnels, garrison rations, trebuchet targets, and infiltrated posterns.
3. **Battle Phase & Relief Timeline Ribbon:** Top-edge countdown for incoming allied relief columns, sunset, or peak *khamsin* sandstorms.
4. **Mount Health & Armor Heatstroke Gauge:** Clean HUD arcs tracking warhorse health/speed and midday thermal exhaustion alongside shield durability.
5. **Cinematic Champion Duel HUD:** Minimalist duel overlay featuring stance, shield poise, and live spectator army morale reactions.
6. **Post-KO Tactical Camera with `x2` / `x4` Fast-Forward:** Switch smoothly between divisions, issue orders via captains, and speed up decided battles after falling unconscious.
7. **3 Quick Player Loadout Presets:** One-click inventory switching between *Heavy Field*, *Siege Assault*, and *Light Desert / Naval* gear.
8. **Pre-Battle Tactical Forecast Card:** Pre-engagement modal comparing class ratios, exact cell terrain (*wadi*, dunes, ford, plain), solar hour, and active doctrines.
9. **Nautical Port & Fleet Chart:** Maritime port interface showing hull condition, coastal winds, sea travel times/costs, active blockades, and corsair sightings.
10. ***Shadow Board* Espionage & Intrigue Map:** Schematic court network displaying infiltrated agents, realm counter-intelligence alert levels, intercepted letters, and plot progress.
11. **Interactive Dynastic Family Tree / Order Chapter Table:** Visual lineage tree for secular realms, automatically switching to the **Chapter Vote Table** for Military Orders.
12. **3D Nemesis & Sworn Rivals Poster:** Parchment gallery showcasing rival 3D portraits, scars, `Win / Loss` records, last known location, and unique trophy previews.
13. **Live 3D Noble Auction Hall:** Rotating 3D item/horse showcase with competing lords' portraits, bluff/interest cues, and quick-bid controls.
14. **Visual Tournament Bracket & Royal Box:** Full knockout tree from round of 16 to finals, attending nobles, live odds, and prize/title previews.
15. **Illustrated Court Audience & Decree Cards:** Illuminated decree/*fatwa* cards previewing estate backing and estimated Treasury, Piety, Order, and Loyalty shifts.
16. **Unified Captive, Ransom & *Aman* Hostage Manager:** Separates batch garrison turn-ins for common prisoners from noble ransom offers, truce value, and escape risk.
17. **Contextual Lord Dialogue Sidebar:** In-conversation panel showing known personality, exact relation, owed favors, recent grievances, and family ties without opening notes.
18. **3D Trophy, Banner & Relic Vault:** Interactive hall inside the *House Book* to inspect captured standards and relics and assign active passive bonuses.
19. **Weekly Chancellor / Wazir Executive Digest:** Replaces vanishing weekly log spam with a single foldable 4-section briefing featuring direct *"Go to"* and *"Delegate"* actions.
20. **Interactive Historical Timeline & Victory Compass:** Visual campaign chronicle tracking Acts I–IV seals, **4 Victory Path** meters, and Endgame Crisis proximity.

---

## Repository Structure & Development Workflow

```text
src/            Decompiled Python 3 Warband Module System source (header_*, process_*, module_*, ID_*).
module/         Compiled Warband module data (.txt, .ini, .xml, translations) loaded by the game.
tools/          Build, parity verification, sync, and .NET 10 decompiler CLI (tools/decomp_cli/).
build/          Gitignored staging output from tools/build.py.
```

*(Active engineering specs and the full technical roadmap live on the `dev` and `feature/*` branches).*

### Build, Verify & Local Testing (Contributors)

1. Compile `src/` into `build/` (seeding `variables.txt` and `quick_strings.txt` from `module/`):

```bash
python3 tools/build.py
```

2. Verify 100% token-for-token (float-equivalent) parity against baseline `module/`:

```bash
python3 tools/verify_roundtrip.py
```

3. To compile directly into `module/` after a verified source edit, pass `--out module`:

```bash
python3 tools/build.py --out module
```

4. Restore or place the binary asset folders (`Textures/`, `Resource/`, `SceneObj/`, `Sounds/`, `Music/`) inside `module/` from the standalone release package, then mirror `module/` into your Warband `Modules/` directory:

```bash
GAME_MODULES="/path/to/Mount&Blade Warband/Modules" ./tools/sync.sh
```

5. Launch **Mount & Blade: Warband (1.174)** and select **Sands of Faith V2**.

---

## Credits & Acknowledgements

- **Original Base Mod:** *Sands of Faith v2.3* team and its integrated community kits (*Diplomacy*, *Freelancer*, *PBOD*, *Custom Commander*, *Tournament Play Enhancement*, *Outposts*).
- **Engine:** TaleWorlds Entertainment (*Mount & Blade: Warband*).
