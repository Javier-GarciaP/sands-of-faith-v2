# Sands of Faith V2 — Historical Mechanics & Master Feature Roadmap

> **Purpose:** Complete functional blueprint for *Sands of Faith V2*, grounded in 12th-century Outremer and Zengid/Ayyubid history and mapped to the verified *Sands of Faith v2.3* engine baseline (`module/`).
> **Rule:** Build nothing directly on raw `.txt` files until OpenSpec change [`module-system-pipeline`](../openspec/changes/module-system-pipeline/proposal.md) is implemented and verified. Each future pillar will become its own OpenSpec change (`proposal`, `specs`, `design`, `tasks`) before coding.

---

## 1. Historical Context (12th-Century Levant)

*Sands of Faith v2.3* is set in the 12th-century Crusader Levant (*Outremer*) and neighboring Muslim states:

- **Factions in baseline (`module/factions.txt`):** `Kingdom of Jerusalem`, `Principality of Antioch`, `Sultanate of Rum`, `Knights Templar`, `Knights Hospitaller`, `Ayyubid Sultanate`, plus the player supporter faction (`Teutonic Knights` culture path).
- **Social mobility (*Homines Novi*):** Unlike rigid Western Europe, severe Latin manpower shortages allowed commoners, *sergeants* (*servientes* — non-noble heavy foot/mounted soldiers), and *turcopoles* (local light cavalry/horse archers) to earn money fiefs (*fiefs de bourse* on port/market revenues), castellanies, and eventually baronies through battlefield competence and royal patronage (e.g., Barisan of Ibelin).
- **Islamic parallels (Zengids & Ayyubids):** Commanders and *mamluks* rose through personal retinues (*askar*), earned *iqta* revenue assignments in exchange for equipping cavalry quotas, and balanced civilian bureaucracy (*Wazir*, *Qadi*, *Muhtasib*) with military regents (*Atabeg*) and gatekeepers (*Hajib*).
- **Court Offices (*Assises de Jérusalem* vs. *Diwan*):**
  - *Landless adventurer camp (`familia`):* **Quartermaster** (food, water, fodder, wages, loot share), **Camp Marshal** (marching order, watches, discipline), **Captains & Squires**.
  - *Crusader Court:* **Seneschal** (finance, royal castles, *Haute Cour*), **Constable** (army second-in-command, mercenaries, military law), **Marshal** (field logistics, horses, spoils), **Chamberlain** (household, oaths), **Chancellor** (royal seal, diplomatic letters), **Bailiff / Viscount** (regional regent / *Cour des Bourgeois* urban justice).
  - *Islamic Court:* **Wazir** (finance & *Diwan*), **Atabeg** (military regent/commander), **Hajib** (chamberlain/access), **Qadi** (law, treaties, morale), **Muhtasib** (market & camp discipline).
- **Agrarian reality & popular legitimacy:** With scarce rural labor (*villani* / *fallahin*), protecting villages from raids and disciplining looters (e.g., Saladin's *Mazalim* grievance courts) kept recruits flowing; reckless slaughter, unjust executions, and arbitrary taxes triggered flight, riots, or local scouting for the enemy.
- **Factional diplomacy & betrayals:** Alliances and truces (*hudna*) were fragile, shaped by ruler personality, war exhaustion, factional feuds (moderates like Raymond III of Tripoli vs. hawks like Raynald of Châtillon), dynastic marriages through heirs (Sibylla, Isabella), and constitutional resistance (*Assise sur la ligece*).

---

## 2. Baseline Inventory (`module/` Audit Summary)

*Sands of Faith v2.3* already bundles **Diplomacy 4.3**, **Freelancer**, **Custom Commander**, **Auxiliary Player**, **PBOD**, and **Outposts/Forts** across 1,022 scripts, 379 menus, 104 presentations, 3,704 dialogs, and 992 troops:

| Area | Already in Baseline | Current Limits & Verified Bugs |
| :--- | :--- | :--- |
| **Court & Staff** | Chamberlain (`trp_dplmc_chamberlain`), Constable (`trp_dplmc_constable`), Chancellor (`trp_dplmc_chancellor`), Minister (`$g_player_minister`). | Locked behind owning a fief / walled center / town; generic Diplomacy titles; no pre-fief camp aide; `prsnt_dplmc_policy_management` reads slot `204` twice instead of `206` for Mercantilism. |
| **Recruitment & Patrols** | Village volunteers, town nobles (`recruit_nobles`), capital specials, `dplmc_send_recruiter`, `dplmc_send_patrol`. | Commoners blocked from town knights/recruiters/patrols; village relation only checks simple threshold without battle-care or cruelty memory. |
| **Commoner Path (Freelancer)** | Enlistment in lord armies (`$freelancer_state`), promotion, revolt/desertion. | Capture return dialog bug: `conversation.txt` lacks `$freelancer_state == 3` branch so captured soldiers must retire and re-enlist. |
| **Outposts & Forts** | `p_outpost_1`, `p_outpost_2`, `p_fort`, patrols, garrison storage. | **Crash #1:** `outpost_demolish` calls `remove_party(0)` (`p_main_party`) when patrol slot `20 == 0`. **Crash #2:** `menu_fort` (`fort_inspect`) runs mission-only agent ops before `change_screen_mission`, `setup_fort_scene` skips `jump_to_scene`, `mt_fort_visit` has malformed spawn flags. |
| **Companions & Battle Swap** | 19 NPCs (`trp_npc1..19`), companion-to-lord elevation, `prsnt_change_commander`, `$use_player_auxiliary`. | Instant tavern hiring with no trust arc; no non-noble independent warband tier before barony; **Conflict:** Auxiliary Player resets `set_player_troop` to `trp_player` on mission start, breaking Custom Commander. |
| **Diplomacy, Family & Riots** | Pacts (`alliance`, `defensive`, `trade`, `nonaggression`), affiliated family for vassals, basic tax+relation riots. | Treaties feel automatic/static; **no children/heirs or dynastic aging**; no betrayal/grievance plots; riots ignore commander cruelty or unjust killings. |
| **UI & Visuals** | 104 presentations (`prsnt_reports`, `jrider`, `kmt`, `LCO`), Crusader/Muslim `user_interface_b.dds`, optional ENB. | Unreadable custom font already reverted in `module/`; scattered menus instead of cohesive household/diplomacy/ledger UI; graphical polish still raw. |

---

## 3. Master Feature Catalog (V2 Target Scope)

### Pillar 1 — Toolchain & Baseline Stability (Prerequisites)
1. **Decompiler + Python 3 Module System Pipeline (`module-system-pipeline` — Spec #1):**
   - Headless `.NET 10` CLI decompiler + Python 3 compiler under `src/` and `tools/` with 100% token-for-token parity against baseline `module/*.txt`.
2. **Critical Baseline Bug Fixes (Spec #2 — Stability Patch):**
   - Fix `outpost_demolish` (`(gt, ":patrol", 0)` guard, deduct 500d, clear ownership slot, `leave_encounter`).
   - Fix `menu_fort` / `setup_fort_scene` / `mt_fort_visit` crash on entering forts.
   - Fix Freelancer `$freelancer_state == 3` post-capture rejoin dialog.
   - Fix `prsnt_dplmc_policy_management` Mercantilism slot `206` display bug.
   - Resolve `Auxiliary Player` vs. `Change Commander` (`prsnt_change_commander`) script conflict safely.

### Pillar 2 — Commoner Ascent, Popular Trust & Battle Leadership (Spec #3)
3. **Tiered Social Progression (Career Slot Architecture):**
   - Explicit social rank tracking on `trp_player`: `0: Commoner / Freeman` -> `1: Sergeant / Askar Captain` -> `2: Stipendiary / Fief de Bourse (or Iqta Holder)` -> `3: Landed Baron / Emir` -> `4: Grand Officer / Sovereign`.
   - Commoners cannot raise castles or formal garrisons immediately; they must build local renown, honor, and practical support first.
4. **Smart Battle Leadership & Survival Reputation:**
   - Track player casualty-to-victory ratio and reckless defeats ("meat-grinder" battles vs. disciplined victories where troops survive).
   - Winning battles cleanly with low preventable losses increases **Commander Trust**, boosting party morale, lowering desertion, and making village elders/citizens willing to volunteer even before noble rank.
   - Feeding troops into hopeless slaughters or abandoning allies damages trust and slows organic recruitment.
5. **Popular Sentiment, Unjust Killings & Settlement Consequences:**
   - Track settlement & realm grievance slots (unjust executions/killings, village raids, extortion, failed defense vs. protecting caravans/villages).
   - **High trust:** organic volunteer influx, discounted provisions, informant rumors, and defense militias.
   - **High grievance:** riots (`mnu_dplmc_riot_negotiate` expanded), refusal to muster troops even at neutral relation, desertion spikes, and hostile reputation spreading across neighboring centers.
6. ***Fief de Bourse* / *Iqta* Pre-Barony Tier:**
   - Rulers with high trust can grant an annual/weekly cash stipend tied to town customs or district tax revenues before granting full landed castles/towns, bridging mercenary captaincy and landed nobility.

### Pillar 3 — Household, Advisors, Garrisons & Delegated Operations (Spec #4)
7. **Pre-Fief Camp Household (Commoner Stage):**
   - Unlock a **Camp Aide / Quartermaster** and **Camp Marshal** via `mnu_camp` before owning any fief (using a trusted companion or hired camp retainer).
   - Assign practical tasks scaled to commoner scale: sending small foraging/recruiting details (costing gold/days and carrying ambush risk), camp watch/patrols, ration planning, and camp pay chest.
8. **Historical & Cultural Court Evolution:**
   - Dynamically localize court roles once fiefs/kingdoms are held:
     - *Crusader factions:* **Seneschal**, **Constable**, **Marshal**, **Chamberlain**, **Chancellor**, **Bailiff / Viscount**.
     - *Muslim factions:* **Wazir**, **Atabeg**, **Hajib**, **Qadi**, **Muhtasib**.
   - Unlock advisor roles progressively (e.g., Bailiff/Quartermaster at 1 village or *fief de bourse*, Constable/Marshal at 1 castle, full Chancery at 1 town or sovereign rank).
9. **Proactive Advisor Counsel (Internal Stability vs. War):**
   - Replace passive menu trees with an **Advisor Counsel** briefing that evaluates real game state: garrison ratios, settlement unrest/grievances, treasury runway, war exhaustion, and border threats.
   - Advisors actively recommend priorities (e.g., *"Hold off on war — two villages are near revolt and your treasury covers only 1 week"* vs. *"Border patrol reports a weak enemy raid; muster now"*).
10. **Delegated Recruitment, Village/Town Garrisons & Patrols:**
    - Send designated retainers/recruiters to muster specific cultural units and escort them back to camp or a garrison (with travel time and interception risk on the world map).
    - Allow controlled, rank-gated garrisoning and local militia patrols in villages, outposts, castles, and towns (fixing outpost/fort mechanics so they serve as reliable forward bases).

### Pillar 4 — Companions, Earned Loyalty & Non-Noble Captains (Spec #5)
11. **Gradual Companion Trust & Favors (No Instant Best Friends):**
    - Joining the party only starts a professional contract. Each companion tracks **Trust**, **Respect**, and **Personal Bond** via troop slots.
    - Trust grows through shared victories, surviving crises, honoring promises, equipment/stipend sharing, and completing personal favor quests or moral alignment moments — and drops on cruelty, broken oaths, or reckless casualties.
12. **Tiered Companion Ranks & Non-Noble Retinue Captains:**
    - Rank progression for trusted companions: `Follower` -> `Aide / Sergeant` -> `Captain` -> `Baron / Lord` (or cultural equivalent).
    - High-trust commoner friends can be commissioned as **Independent Captains** (using pre-allocated captain party/hero slots) to recruit their own small warband, patrol assigned routes, escort caravans, or reinforce the player in battle **without needing noble birth**.
13. **Meritocratic Ennoblement & Baronial Friction:**
    - Kings/sovereigns can raise trusted low-born captains to **Baron / Lord** (`Haute Cour` or *Diwan* elevation), assigning fiefs and custom vassal titles while modeling historical aristocratic resentment from proud/hereditary lords (manageable via high standing, gifts, or wartime necessity).

### Pillar 5 — Living Diplomacy, Dynasty, Heirs & Betrayals (Spec #6)
14. **Dynastic Family, Heirs & Aging:**
    - Use a pre-allocated **Heir Hero Pool** in `troops.txt` linked to marriage (`slot 30`) so married characters can raise children/heirs who age over campaign time (`simple_triggers.txt`), receive tutoring/ward assignments, and participate in court politics or succession.
15. **Negotiated Marriage Alliances & Emissaries:**
    - Emissaries propose strategic marriages (between the player, siblings, or heirs and foreign royal princesses/nobles) to cement military aid, dowries, and succession claims — never guaranteed automatically.
16. **Non-Automated Alliances, Ruler Interests & Betrayals:**
    - Replace flat RNG treaty responses with multi-factor evaluation: ruler personality (`slot 52`), personal relation, shared enemies, relative strength, grievances/broken truces, and dowry/tribute weight.
    - **Allied armies & betrayal mechanics:** Allies decide whether to genuinely march to your aid or stall based on self-interest; humiliated, sidelined, or opportunistic kings/vassals can break truces, withhold feudal service (*Assise sur la ligece* resistance), or **betray** you in crisis.
17. **Internal Faction Affairs & Court Politics:**
    - Handle internal baron rivalries, *Haute Cour* / *Mazalim* petitions, tax/policy trade-offs, border incidents (like unauthorized caravan raids breaking a truce), and succession disputes.

### Pillar 6 — UI Readability, Dashboards & Graphical Polish (Spec #7)
18. **Cohesive Court, Household & Diplomacy UI (`presentations.txt`):**
    - Design unified, readable `1000x750` `presentations.txt` panels (prototyped in OpenPencil first if desired):
      - **Household & Retinue Ledger:** Career rank, camp/court officers, active recruiters/patrols, companion trust & captain detachments.
      - **Realm & Popularity View:** Settlement trust, grievance/unrest meters, garrison health, advisor warnings.
      - **Dynasty & Diplomacy Web:** Family tree/heirs, active treaties (*hudna*, alliances), marriage opportunities, and betrayal risk indicators.
19. **Typography, Cultural UI Themes & Visual Atmosphere:**
    - Keep crisp readable fonts (never restore the broken CWE font), polish Crusader/Muslim UI skins (`user_interface_b.dds` variants and presentation banners), and curate lighting/shader/ENB presets (`module/Sands of Faith -ENB/`, `postfx.txt`) without hurting stability on Wine/Linux.

---

## 4. Warband 1.174 Engine Guardrails

- **Positional IDs (`AGENTS.md`):** Never insert or reorder existing troops, items, parties, scripts, or factions inside hardcoded `try_for_range` bounds (`trp_heroes_end`, `p_salt_mine`, `fac_kingdoms_end`, etc.). Pre-allocate any new hero pools (heirs, extra captains) cleanly in a dedicated spec before starting a long campaign, because `troops.txt` index shifts break existing savegames.
- **Safe New Slot Ranges (Verified Unused in Baseline):**
  - Troop slots: `400`–`499` (current max observed: `373`)
  - Party slots: `600`–`699` (current max observed: `500`, `555–557`, `900`, `996–1000`)
  - Faction slots: `220`–`299` (current max observed: `206`)
- **Party Lifecycle Safety:** Always check `(gt, ":party_id", 0)` before calling `party_is_active` or `remove_party` (`0` is `p_main_party`).
- **Performance:** Spread periodic AI/grievance/aging checks across staggered triggers (`24h` / `168h` or round-robin per hour) rather than `O(N^2)` hourly scans.

---

## 5. Planned OpenSpec Delivery Sequence

1. **`module-system-pipeline`** *(Proposed — ready for review)*: `.NET 10` decompiler CLI + Python 3 compiler + 100% round-trip verifier.
2. **`baseline-stability-fixes`**: Outpost/Fort crash fixes, Freelancer capture dialog fix, Policy UI slot fix, Auxiliary Player vs. Change Commander fix.
3. **`commoner-ascent-and-trust`**: Social tiers, smart battle leadership, settlement trust/grievance consequences, *fief de bourse*/*iqta*.
4. **`household-and-advisors`**: Pre-fief camp officers, cultural court titles, proactive advisor counsel, delegated recruiters/garrisons/patrols.
5. **`companions-and-captains`**: Gradual companion trust/favors, non-noble independent captains, meritocratic baronies & noble friction.
6. **`living-diplomacy-and-dynasty`**: Heirs/aging pool, marriage treaties, interest-driven alliances, betrayals & internal court politics.
7. **`ui-and-visual-overhaul`**: Unified ledger/court/diplomacy presentations, readable typography, cultural UI & visual/shader polish.
