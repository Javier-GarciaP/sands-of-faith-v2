# Diseño Técnico: Spec #12 (`dlc-blood-honor-and-legacy`)

## 1. Arquitectura Modular
Toda la lógica del DLC reside en `src/sof_dlc.py`, siguiendo exactamente el patrón de `src/sof_campaign.py` y `src/sof_diplomacy.py`:
- Exporta `SOF_DLC_SCRIPTS`, `SOF_DLC_SIMPLE_TRIGGERS`, `SOF_DLC_TRIGGERS`, `SOF_DLC_MENUS` y `SOF_DLC_DIALOGS`.
- Enlazado con 1 sola importación + `.extend(...)` al final de `module_scripts.py`, `module_triggers.py`, `module_simple_triggers.py`, `module_game_menus.py` y `module_dialogs.py`.
- Inicialización automática desde `script_game_start` llamando a `script_sof_dlc_do_init_world`.
- `src/module_presentations.py` no se modifica en absoluto.

## 2. Asignación Exclusiva de Slots (`src/sof_constants.py`)
Se reutilizan todos los slots reservados del DLC y se completan únicamente huecos libres dentro de los rangos exclusivos (`troop 477–484` y `faction 269–279` con prefijo `slot_sof_faction_`):

| Dominio | Rango / Slots | Uso |
| :--- | :--- | :--- |
| **Troop (existentes)** | `429–434`, `445–447`, `470–476` | Votos solemnes (`429–430`), heridas/medicina (`431–432`), heredero/generación (`433–434`), *Enemigo Digno* (`445`), pacto al cuerno (`446–447`), Guardia Juramentada (`470–472`), rango Orden propia (`473`), arma de linaje (`474–475`), *Loadout* activo (`476`). |
| **Troop (nuevos en hueco `477–484`)** | `477–484` | `slot_sof_sworn_guard_doctrine (477)`, `slot_sof_sworn_guard_heraldry (478)`, `slot_sof_lineage_forge_ready_day (479)`, `slot_sof_lineage_forge_tier (480)`, `slot_sof_st_lazarus_vow (481)`, `slot_sof_solemn_vow_target (482)`, `slot_sof_heroic_event_cd_day (483)`, `slot_sof_furusiya_champion_rank (484)`. |
| **Party (existentes)** | `619`, `640–641`, `659`, `676`, `690` | Rescate de aldea (`619`), Maravillas (`640–641`), guerra psicológica (`659`), brulotes (`676`), reliquia portada (`690`). |
| **Faction (existentes)** | `252`, `265–268` | Reliquia de guerra santa (`252`), carta/doctrina Orden propia (`265–266`), bonos Maravillas (`267`), mecenazgo erudito (`268`). |
| **Faction (nuevos en hueco `269–279`)** | `269–279` | `slot_sof_faction_own_order_center (269)`, `slot_sof_faction_own_order_strength (270)`, `slot_sof_faction_heroic_event_type (271)`, `slot_sof_faction_heroic_event_bonus (272)`, `slot_sof_faction_infiltration_center (273)`, `slot_sof_faction_infiltration_cover (274)`, `slot_sof_faction_fidai_threat_level (275)`, `slot_sof_faction_mutiny_risk (276)`, `slot_sof_faction_banquet_cd_day (277)`, `slot_sof_faction_furusiya_next_day (278)`, `slot_sof_faction_trial_combat_target (279)`. |

## 3. Pools Utilizados (sin alterar índices `0..N-1`)
- `trp_sof_pool_sworn_guard_01..12` (`#151`), `trp_sof_pool_loadout_chest_01..03` (`#151`/`#177`), `trp_sof_pool_order_troop_01..12` (`#166`), `trp_sof_pool_heir_01..16` (`#169`).
- `itm_sof_pool_relic_01..06` (`#154`), `itm_sof_pool_lineage_01..16` (`#165`).
- `pt_sof_pool_fire_ship` (`#156`).
- `scn_sof_pool_village_rescue` (`#158`), `scn_sof_pool_fidai_tent` (`#161`).
- `mt_duel_with_lord` (`#159`).

## 4. Mapeo de APIs hacia Pantallas Maestras (Spec #10) y Pantallas DLC (Spec #13)

| Pantalla / Pestaña (Spec #10 / #13) | APIs `script_sof_dlc_*` a conectar | Mecánicas cubiertas |
| :--- | :--- | :--- |
| **Pantalla 1 — HUD Táctico + Rueda Radial + #175/#177** | `get_sworn_guard_status`, `get_loadout_status`, `get_heroic_event_status`, `get_relic_status`, `do_sworn_guard_manage`, `do_switch_loadout`, `do_trigger_heroic_event`, `do_trigger_horn_betrayal`, `do_siege_psywar`, `do_launch_fire_ships` | `#151`, `#152`, `#153`, `#154`, `#156`, `#157`, `#177` |
| **Pantalla 2 — Mapa Despejado + #179/#189** | `get_overview`, `get_fire_ships_status`, `get_village_rescue_status`, `get_wound_and_lazarus_status`, `do_build_fire_ships`, `do_start_village_rescue`, `do_treat_wound_or_lazarus`, `do_resolve_post_siege_mutiny` | `#156`, `#158`, `#163`, `#164` |
| **Pantalla 3 — Casa, Corte y Aldeas + #184/#188** | `get_lineage_weapon_status`, `get_own_order_status`, `get_furusiya_status`, `get_wonders_overview`, `get_wonder_detail`, `do_forge_lineage_weapon`, `do_record_lineage_kill`, `do_found_own_order`, `do_recruit_order_novices`, `do_enter_furusiya_tournament`, `do_invest_wonder`, `do_assign_relic` | `#154`, `#165`, `#166`, `#168`, `#170` |
| **Pantalla 5 — Diplomacia, Dinastía y Némesis + #180/#181/#182** | `get_worthy_enemy_status`, `get_solemn_vow_status`, `get_intrigue_dlc_status`, `get_succession_status`, `do_seal_horn_betrayal_pact`, `do_worthy_enemy_gesture`, `do_declare_trial_by_combat`, `do_swear_solemn_vow`, `do_complete_solemn_vow`, `do_resolve_fidai_ambush`, `do_urban_infiltration`, `do_host_falconry_or_banquet`, `do_designate_heir`, `do_execute_succession` | `#153`, `#155`, `#159`, `#160`, `#161`, `#162`, `#167`, `#169` |

## 5. Ticks Periódicos
- **Diario (`24h`):** `script_sof_dlc_do_daily_tick` — avanza recuperación de heridas (`#163`), verifica vencimiento de votos solemnes (`#160`), finalización de forja de arma de linaje (`#165`) y evalúa riesgo de emboscada nocturna *Fida'i* (`#161`).
- **Semanal (`168h`):** `script_sof_dlc_do_weekly_tick` — genera novicios en la Orden propia (`#166`), aplica rentas/bonos pasivos de las 5 Maravillas completadas (`#170`) y actualiza el calendario del Torneo *Furusiya* (`#168`).
