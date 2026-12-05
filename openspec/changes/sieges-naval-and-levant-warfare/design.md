# Diseño Técnico: `sieges-naval-and-levant-warfare` (Spec #4)

## Contexto

La Spec #4 implementa los asedios tácticos avanzados (`#51–#60`), la guerra naval, costera y anfibia (`#61–#67`) y el campamento vivo (`#73–#76`) de `docs/roadmap-v2.md`. Toda la lógica se encapsula en `src/sof_sieges.py` siguiendo exactamente el patrón modular de `src/sof_battles.py`, `src/sof_economy.py` y `src/sof_villages.py`, con enlace de 1 línea en `src/module_scripts.py`, `src/module_simple_triggers.py`, `src/module_triggers.py`, `src/module_game_menus.py` y `src/module_dialogs.py`.

## Mapeo Declarado a Spec #10 (`docs/ui-rules-v2.md`)

Toda la API de `src/sof_sieges.py` se conectará en **Spec #10** sobre las 5 Pantallas Maestras (lienzo `1000x750`, estilo *Bannerlord* oscuro pulido), sin añadir pantallas propias en `src/module_presentations.py`:

- **Pantalla Maestra 2: `Mapa de Campaña Despejado` (barra de campaña + filtro `Guerra`):**
  - Acceso al estado de **Campamento Vivo** (empalizadas, herrería móvil, caza limpia, atalayas) alimentado por `script_sof_sieges_get_camp_status` y acciones `script_sof_sieges_do_camp_palisade`, `script_sof_sieges_do_camp_smithy`, `script_sof_sieges_do_camp_hunt`, `script_sof_sieges_do_camp_watchtower`.
  - Acceso al estado **Naval y Costero** (flota propia, casco, patente de corso, flota auxiliar, puertos, bloqueos y rescates) alimentado por `script_sof_sieges_get_naval_status`, `script_sof_sieges_get_port_info` y acciones `script_sof_sieges_do_port_travel`, `script_sof_sieges_do_naval_maintenance`, `script_sof_sieges_do_hire_aux_fleet`, `script_sof_sieges_do_corsair_action`, `script_sof_sieges_do_naval_blockade`, `script_sof_sieges_do_amphibious_landing`, `script_sof_sieges_do_rescue_shipwreck`.
- **Pantalla Maestra 1: `HUD Táctico de Batalla` + contexto de Asedio (y futura Mesa de Asedio `#172` en Spec #13):**
  - Estado completo de asedio (zapa, contraminas, infiltración nocturna, máquinas/blanco, *naffatun*, bloqueo/provisiones, moral, poterna, fase concéntrica y apoyo naval) alimentado por `script_sof_sieges_get_siege_status` y `script_sof_sieges_get_capitulation_odds`.
  - Acciones de asedio alimentadas por `script_sof_sieges_do_siege_sap`, `script_sof_sieges_do_siege_countermine`, `script_sof_sieges_do_siege_night_infiltration`, `script_sof_sieges_do_siege_engines`, `script_sof_sieges_do_siege_naffatun`, `script_sof_sieges_do_siege_blockade`, `script_sof_sieges_do_siege_capitulation`, `script_sof_sieges_do_siege_postern_bribe`, `script_sof_sieges_do_siege_sortie` y `script_sof_sieges_do_siege_concentric_phase`.

## Registro Exclusivo de Slots en `src/sof_constants.py`

Se usan exclusivamente `party slots 655..689` (respetando prefijos `slot_sof_siege_`, `slot_sof_naval_` y `slot_sof_port_` verificados por `tools/verify_baseline_fixes.py`):

- **Party slots `655..674` (Asedios avanzados y campamento vivo):**
  - Reutilizados: `655` (`slot_sof_siege_sap_progress`), `656` (`slot_sof_siege_countermine_level`), `657` (`slot_sof_siege_blockade_provisions`), `658` (`slot_sof_siege_postern_known`), `659` (`slot_sof_siege_psywar_morale`), `660` (`slot_sof_siege_engine_target`).
  - Nuevos: `661` (`slot_sof_siege_engine_count`), `662` (`slot_sof_siege_naffatun_stock`), `663` (`slot_sof_siege_night_infil_ready`), `664` (`slot_sof_siege_sortie_cd_day`), `665` (`slot_sof_siege_concentric_phase`), `666` (`slot_sof_siege_blockade_active`), `667` (`slot_sof_siege_capitulation_terms`), `668` (`slot_sof_siege_camp_palisade_lvl`), `669` (`slot_sof_siege_camp_smithy_lvl`), `670` (`slot_sof_siege_camp_hunt_cd_day`), `671` (`slot_sof_siege_camp_watchtower_cd`), `672` (`slot_sof_siege_camp_watch_center`).
  - Libres de margen: `673..674`.
- **Party slots `675..689` (Guerra naval, costera y anfibia):**
  - Reutilizados: `675` (`slot_sof_naval_hull_integrity`), `676` (`slot_sof_naval_fire_ships`), `677` (`slot_sof_naval_corsair_flag`), `678` (`slot_sof_naval_blockade_faction`), `679` (`slot_sof_port_fleet_capacity`).
  - Nuevos: `680` (`slot_sof_naval_player_ships`), `681` (`slot_sof_naval_aux_fleet_party`), `682` (`slot_sof_naval_aux_fleet_until`), `683` (`slot_sof_naval_corsair_bounties`), `684` (`slot_sof_naval_blockade_party`), `685` (`slot_sof_naval_amphib_ready_port`), `686` (`slot_sof_naval_wreck_available`), `687` (`slot_sof_naval_coastal_support`).
  - Libres de margen: `688..689`.

## Uso de Pools Posicionales Reservados (sin alterar `0..N-1`)

- Escenas: `scn_sof_pool_siege_breach` (`#51`), `scn_sof_pool_concentric_citadel` (`#60`, solo en `p_town_6`, `p_castle_11`, `p_castle_23`), `scn_sof_pool_naval_boarding` (`#62`), `scn_sof_pool_amphibious_beach` (`#64`).
- Plantillas de partida: `pt_sof_pool_aux_fleet` (`#66`), `pt_sof_pool_corsair_fleet` (`#63`).

## Contrato de Scripts API (`src/sof_sieges.py`)

- **Consultas (`5`):**
  1. `script_sof_sieges_get_siege_status`
  2. `script_sof_sieges_get_capitulation_odds`
  3. `script_sof_sieges_get_port_info`
  4. `script_sof_sieges_get_naval_status`
  5. `script_sof_sieges_get_camp_status`
- **Acciones (`20`):**
  1. `script_sof_sieges_do_init_world`
  2. `script_sof_sieges_do_siege_sap`
  3. `script_sof_sieges_do_siege_countermine`
  4. `script_sof_sieges_do_siege_night_infiltration`
  5. `script_sof_sieges_do_siege_engines`
  6. `script_sof_sieges_do_siege_naffatun`
  7. `script_sof_sieges_do_siege_blockade`
  8. `script_sof_sieges_do_siege_capitulation`
  9. `script_sof_sieges_do_siege_postern_bribe`
  10. `script_sof_sieges_do_siege_sortie`
  11. `script_sof_sieges_do_siege_concentric_phase`
  12. `script_sof_sieges_do_port_travel`
  13. `script_sof_sieges_do_naval_maintenance`
  14. `script_sof_sieges_do_hire_aux_fleet`
  15. `script_sof_sieges_do_corsair_action`
  16. `script_sof_sieges_do_naval_blockade`
  17. `script_sof_sieges_do_amphibious_landing`
  18. `script_sof_sieges_do_rescue_shipwreck`
  19. `script_sof_sieges_do_camp_palisade`
  20. `script_sof_sieges_do_camp_smithy`
  21. `script_sof_sieges_do_camp_hunt`
  22. `script_sof_sieges_do_camp_watchtower`
  23. `script_sof_sieges_do_6h_tick`
  24. `script_sof_sieges_do_daily_tick`

## Rendimiento y Seguridad del Motor

- Triggers escalonados únicamente a `6h` (`script_sof_sieges_do_6h_tick` para progresión de asedios activos y bloqueos) y `24h` (`script_sof_sieges_do_daily_tick` para mantenimiento naval, caducidad de flotas auxiliares, corsarios, temporales/pecios y atalayas), iterando únicamente `p_town_1..p_village_1` (centros amurallados).
- Toda operación sobre `slot_sof_naval_aux_fleet_party` o `slot_sof_naval_blockade_party` comprueba `(gt, ":party_id", 0)` y `(party_is_active, ":party_id")` antes de usar o eliminar la partida.
- `src/module_presentations.py` permanece con `0` cambios.
