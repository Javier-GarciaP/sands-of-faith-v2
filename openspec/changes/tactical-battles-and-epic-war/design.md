# Diseño Técnico: `tactical-battles-and-epic-war` (Spec #3)

## 1. Arquitectura Modular
Siguiendo el patrón aprobado en `Spec #5` (`src/sof_economy.py`), toda la lógica de Spec #3 reside en `src/sof_battles.py`, exportando listas concatenadas con una sola línea en los módulos base:
- `SOF_BATTLES_SCRIPTS` -> `src/module_scripts.py`
- `SOF_BATTLES_MISSION_TRIGGERS` -> `src/module_mission_templates.py` (en `lead_charge`)
- `SOF_BATTLES_SIMPLE_TRIGGERS` -> `src/module_simple_triggers.py`
- `SOF_BATTLES_TRIGGERS` -> `src/module_triggers.py`
- `SOF_BATTLES_MENUS` -> `src/module_game_menus.py`
- `SOF_BATTLES_DIALOGS` -> `src/module_dialogs.py`

Ajustes puntuales mínimos fuera de `src/sof_battles.py`:
- `module/module.ini`: activar `load_mod_resource = Papas_Community_Animations`.
- `src/module_scripts.py`: reparar `order_sp_brace_begin_end` (modo Astas `3` + `set_fixed_point_multiplier(100)`), desconflictar `$key_special_3` en `init_key_config` (`224 -> 47` tecla `V`), inicializar Spec #3 en `game_start`.
- `src/module_mission_templates.py`: igualar `$attacker_reinforcement_stage < $g_reinforcement_stage` en `lead_charge`, remapear facciones cruzadas/islámicas en AI Special Orders y anexar `SOF_BATTLES_MISSION_TRIGGERS`.
- `src/module_presentations.py`: **NO SE TOCA** (contrato estricto de `docs/ui-rules-v2.md`).

## 2. Mapeo Declarado a las 5 Pantallas Maestras (`docs/ui-rules-v2.md`)
Las APIs de `src/sof_battles.py` se conectarán en **Spec #10** a las siguientes pantallas:

1. **Pantalla 1 — HUD Táctico de Batalla + Rueda Radial Centrada (8 segmentos):**
   - **Barra superior (balance/moral/clima/fase):** `script_sof_battles_get_hud_summary`
   - **Tarjetas inferiores de divisiones (`0..8`):** `script_sof_battles_get_division_status`
   - **Widget inferior derecho (calor/fatiga/atajos `[M]`/`[N]`):** `script_sof_battles_get_hud_summary`, `script_sof_battles_do_call_mount`, `script_sof_battles_do_parley_or_rally`
   - **Rueda Radial de 8 segmentos:**
     1. *Formaciones (La Boîte / Cuña / Escudos)* -> `script_sof_battles_do_order_formation`
     2. *Muro de Lanzas* -> `script_sof_battles_do_order_spearwall`
     3. *Caballería (Karr wa-Farr)* -> `script_sof_battles_do_order_karr_wa_farr`
     4. *Tiradores (Salva / Fuego Alterno)* -> `script_sof_battles_do_order_volley`
     5. *División Rápida (`0..8`)* -> `script_sof_battles_do_quick_split`
     6. *Retaguardia y Retirada* -> `script_sof_battles_do_tactical_retreat`
     7. *Pedir Socorro / Refuerzos* -> `script_sof_battles_do_request_relief` + `script_sof_battles_get_relief_status`
     8. *Parlamento / Estandarte / Grito* -> `script_sof_battles_do_parley_or_rally`

2. **Pantalla 2 — Mapa de Campaña Despejado:**
   - **Píldora superior de clima y terreno + barra inferior de agua, forraje y moral:** `script_sof_battles_get_supplies_status`, `script_sof_battles_do_resupply`, `script_sof_battles_do_hire_guide`, `script_sof_battles_do_set_doctrine`, `script_sof_battles_do_drop_baggage`, `script_sof_battles_do_seek_fortress_refuge`.
   - **Filtro Guerra y Pronóstico Pre-Choque:** `script_sof_battles_get_scouting_report`, `script_sof_battles_do_scout_enemy`, `script_sof_battles_do_assign_war_council_role`.

3. **Pantalla 5 — Diplomacia, Dinastía y Tablero de Némesis (pestaña `Némesis e Intriga`):**
   - **Ficha de Némesis (`V/D`, cicatrices, epíteto) y Crónica Militar:** `script_sof_battles_get_nemesis_info`, `script_sof_battles_get_chronicle_summary`.

## 3. Asignación Exclusiva de Slots (`src/sof_constants.py`)
Sin colisiones y respetando todos los rangos de Spec #2:
- **Troop `440–454`:** `440..447` (existentes de Némesis) + `448..454` (`slot_sof_battle_veteran_rank`, `slot_sof_battle_veteran_kills`, `slot_sof_battle_fervor_aura`, `slot_sof_battle_fatigue_score`, `slot_sof_battle_chronicle_wins`, `slot_sof_battle_chronicle_duels`, `slot_sof_battle_chronicle_banners`).
- **Party `600–614`:** `600..606` (existentes de agua/forraje/calor/doctrina/campamento/atalaya/scouting) + `607..614` (`slot_sof_party_weather_state`, `slot_sof_party_terrain_ambush`, `slot_sof_party_guide_type`, `slot_sof_party_war_role`, `slot_sof_party_baggage_dropped`, `slot_sof_party_banner_captured`, `slot_sof_party_fervor_bonus`, `slot_sof_party_tactic_mode`).
- **Party `690–699`:** `690..692` (existentes de reliquia/socorro) + `693..699` (`slot_sof_relief_eta_seconds`, `slot_sof_relief_troop_count`, `slot_sof_relief_active_flag`, `slot_sof_relief_spawned_flag`, `slot_sof_relic_morale_aura`, `slot_sof_relic_trophy_count`, `slot_sof_relief_lord_helper`).

## 4. Seguridad y Rendimiento
- Toda operación sobre partidas valida `(gt, ":party_id", 0)` antes de `party_is_active` o `remove_party`.
- Los ticks de mapa corren cada `6h` (suministros/clima) y `24h` (socorro/némesis), evitando bucles pesados.
- En batalla, el disparo de lluvia de flechas corre a `0.2s` solo cuando hay divisiones con modo Salva/Fuego Alterno activo; fatiga/calor/*Karr wa-Farr*/socorro corren cada `2.0s`.
