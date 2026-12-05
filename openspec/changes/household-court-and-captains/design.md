# Diseño Técnico: Casa, Corte Cultural, Guarniciones y Capitanes (Specs #7 y #8)

## Arquitectura Modular

Siguiendo `docs/ui-rules-v2.md` (Sección 3) y el patrón de `src/sof_villages.py`, toda la lógica reside en `src/sof_court.py`, exportando cinco listas enlazadas en una línea desde los archivos maestros:
- `SOF_COURT_SCRIPTS` → `src/module_scripts.py`
- `SOF_COURT_SIMPLE_TRIGGERS` → `src/module_simple_triggers.py` (`24h` y `168h`)
- `SOF_COURT_TRIGGERS` → `src/module_triggers.py` (`[]`)
- `SOF_COURT_MENUS` → `src/module_game_menus.py`
- `SOF_COURT_DIALOGS` → `src/module_dialogs.py`

## Asignación Exclusiva de Slots (`src/sof_constants.py`)

### Troop slots (`410..424`)
| Slot | Constante | Uso |
| :--- | :--- | :--- |
| `410` | `slot_sof_companion_trust` | Confianza del compañero (0..100) |
| `411` | `slot_sof_companion_respect` | Respeto del compañero (0..100) |
| `412` | `slot_sof_companion_bond` | Vínculo acumulado (0..100; >=60 Capitán, >=80 Barón) |
| `413` | `slot_sof_captain_role` | Rol táctico del capitán (0..3) |
| `414` | `slot_sof_captain_loot_share` | Porcentaje de botín del capitán (10..40) |
| `415` | `slot_sof_captain_party_id` | ID de partida activa del capitán (`> 0`) |
| `416` | `slot_sof_captain_origin_rank` | Origen (0=Plebeyo, 1=Compañero, 2=Elevado a Barón) |
| `417` | `slot_sof_companion_favors_done` | Contador de favores personales completados |
| `418` | `slot_sof_companion_last_favor_day` | Día del último favor (cooldown 5 días) |
| `419` | `slot_sof_advisor_office` | Cargo asignado al consejero (`1..5`) |
| `420` | `slot_sof_advisor_culture` | Cultura del consejero (`0=Cruzado`, `1=Islámico`) |
| `421` | `slot_sof_advisor_wage` | Estipendio semanal real del consejero |
| `422` | `slot_sof_camp_aide_active` | Ayudante de Campamento activo en `trp_player` (`0/1`) |
| `423` | `slot_sof_camp_chest_gold` | Oro en cofre de campamento en `trp_player` |
| `424` | `slot_sof_camp_ration_policy` | Política de raciones (`0=Normal`, `1=Generosa`, `2=Racionada`) |

### Faction slots (`235..249`)
| Slot | Constante | Uso |
| :--- | :--- | :--- |
| `235` | `slot_sof_faction_seneschal` | Titular Senescal / Wazir |
| `236` | `slot_sof_faction_constable` | Titular Condestable / Atabeg |
| `237` | `slot_sof_faction_marshal_office` | Titular Mariscal / Hajib |
| `238` | `slot_sof_faction_chancellor` | Titular Canciller / Qadi |
| `239` | `slot_sof_faction_chapter_votes` | Votos de Capítulo en Órdenes Militares |
| `240` | `slot_sof_faction_chamberlain` | Titular Chambelán / Muhtasib |
| `241` | `slot_sof_faction_court_culture` | Cultura de la corte (`0=Cruzado`, `1=Islámico`) |
| `242` | `slot_sof_faction_advisor_rec_1` | Recomendación proactiva #1 del consejero |
| `243` | `slot_sof_faction_advisor_rec_2` | Recomendación proactiva #2 del consejero |
| `244` | `slot_sof_faction_active_recruiters` | Reclutadores activos de la casa |
| `245` | `slot_sof_faction_active_patrols` | Patrullas activas de la casa |
| `246` | `slot_sof_faction_active_captains` | Capitanes plebeyos activos |
| `247` | `slot_sof_faction_audience_pending` | Caso de audiencia pendiente (`0..4`) |
| `248` | `slot_sof_faction_coexistence_policy` | Política de convivencia (`0..2`) |
| `249` | `slot_sof_faction_office_power_cd_day` | Día de desbloqueo del poder único de corte |

## Mapeo a UI Oficial (`docs/ui-rules-v2.md` — Pantalla 3 en Spec #10)

Esta spec **no** modifica `src/module_presentations.py`. Toda su API está diseñada para conectarse directamente a la **Pantalla 3 — Casa, Corte y Aldeas**:

| Elemento en Pantalla 3 (`docs/ui-rules-v2.md`) | Scripts API de `src/sof_court.py` |
| :--- | :--- |
| **Pestaña `Corte Real`** (5 sillas culturales, poderes únicos, audiencias *Cour des Bourgeois* / *Mazalim* y política de convivencia) | `script_sof_court_get_court_summary`, `script_sof_court_get_audience_case`, `script_sof_court_do_appoint_office`, `script_sof_court_do_use_office_power`, `script_sof_court_do_resolve_audience`, `script_sof_court_do_set_coexistence_policy` |
| **Pestaña `Guarniciones`** (ayudante de campamento, reclutadores regionales, patrullas, capitanes plebeyos y ascenso a Barón) | `script_sof_court_get_camp_aide_status`, `script_sof_court_get_garrison_and_patrol_status`, `script_sof_court_get_companion_loyalty`, `script_sof_court_get_captain_status`, `script_sof_court_do_camp_aide_action`, `script_sof_court_do_dispatch_recruiter`, `script_sof_court_do_spawn_patrol`, `script_sof_court_do_companion_favor`, `script_sof_court_do_appoint_captain`, `script_sof_court_do_dismiss_captain`, `script_sof_court_do_elevate_to_baron` |
| **Panel derecho del Consejero** (*Senescal* / *Wazir*, máx. 2 recomendaciones + `[Aprobar]` / `[Delegar]`) | `script_sof_court_get_advisor_recommendations`, `script_sof_court_do_refresh_advisor`, `script_sof_court_do_execute_advisor_rec` |

Los menús temporales `mnu_sof_court_camp_hub`, `mnu_sof_court_advisors`, `mnu_sof_court_garrisons`, `mnu_sof_court_audience` y `mnu_sof_court_captains` (accesibles desde `mnu_camp`) permiten probar todas las funciones en juego hasta que Spec #10 los sustituya por la Pantalla 3.

## Seguridad y Rendimiento

- **Guardia `p_main_party == 0`:** antes de cualquier `party_is_active`, `party_get_num_companions` o `remove_party` sobre partidas de capitanes/patrullas se comprueba `(gt, ":party_id", 0)`.
- **Triggers escalonados:** solo dos simple triggers (`24h` diario y `168h` semanal), sin `try_for_parties` en ticks frecuentes; la validación de capitanes recorre únicamente los pools acotados (`trp_npc1..19` y `trp_sof_pool_captain_01..08`).
- **Mantenimiento real:** toda patrulla y partida de capitán marca `(party_set_slot, ":party_id", 300, "trp_player")` para integrarse con `prsnt_budget_report`, y los consejeros cobran su salario en el tick semanal.
