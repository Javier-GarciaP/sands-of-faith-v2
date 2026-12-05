# Diseño Técnico: `commoner-ascent-villages-tournaments` (Spec #6)

## Contexto

La Spec #6 implementa la carrera acumulativa desde plebeyo, torneos anti-grindeo con títulos y *fief de bourse*/*iqta*, liderazgo moral, gestión rentable de aldeas medievales y el ecosistema de contratos, gremios, forajidos, escoltas de peregrinos/*Hajj*, expediciones, Órdenes Militares y progresión moderna (`#16–#20`, `#25–#31`, `#35–#36`, `#77–#88` de `docs/roadmap-v2.md`).

Toda la lógica se encapsula en `src/sof_villages.py` siguiendo el patrón aprobado de Spec #5 (`src/sof_economy.py`), con concatenación mínima en `src/module_scripts.py`, `src/module_simple_triggers.py`, `src/module_triggers.py`, `src/module_game_menus.py` y `src/module_dialogs.py`.

## Mapeo Declarado a Spec #10 (`docs/ui-rules-v2.md`)

Toda la API de `src/sof_villages.py` se integra en la **Pantalla Maestra 3: `Casa, Corte y Aldeas`** (estilo *Bannerlord* oscuro pulido, lienzo `1000x750`):

- **Pestaña `Resumen`:**
  - Tarjeta de Escalafón Social (`1..6`), Epíteto Dinámico, Título de Torneo, *Fief de Bourse*/*Iqta*, Confianza de Comandante y Agravios alimentada por `script_sof_villages_get_player_status` y `script_sof_villages_get_rank_requirements`.
  - Tarjeta de Legado Personal (`#28`), Hitos (`#26`), Tratados de *Scriptorium*/*Bayt al-Hikma* (`#29`) y Favores Contables (`#36`) alimentada por `script_sof_villages_get_scholar_and_legacy_status`, `script_sof_villages_do_choose_legacy` y `script_sof_villages_do_commission_scholar`.
  - Bloque de Contrato Activo / Tablón de Gremios, Forajidos, Peregrinos/*Hajj*, Expediciones y Órdenes alimentado por `script_sof_villages_get_contract_status`, `script_sof_villages_get_expedition_rumor`, `script_sof_villages_do_start_contract` y `script_sof_villages_do_resolve_contract`.
- **Pestaña `Aldeas y Feudos`:**
  - Lista izquierda de feudos (`26%`) y ficha central (`48%`) con las 3 barras finas (*Prosperidad / Convivencia / Milicia*), flujo de refugiados y beneficio semanal neto (`+Xd/sem`) alimentadas por `script_sof_villages_get_village_summary`.
  - Cuadrícula `2x3` de mejoras medievales con `[Construir]` alimentada por `script_sof_villages_get_village_upgrade_info` y `script_sof_villages_do_build_village_upgrade`.
  - Acciones rápidas de política fiscal y entrenamiento de milicia alimentadas por `script_sof_villages_do_set_village_tax_policy` y `script_sof_villages_do_train_village_militia`.

## Registro Exclusivo de Slots en `src/sof_constants.py`

Se respetan estrictamente los rangos asignados a Spec #6 y las reglas de prefijo de `tools/verify_baseline_fixes.py`:

- **Troop slots `400..409`:**
  - Existentes reutilizados: `400` (`slot_sof_player_rank`), `402` (`slot_sof_commander_trust`), `403` (`slot_sof_personal_legacy`), `404` (`slot_sof_fief_de_bourse_center`), `405` (`slot_sof_fief_de_bourse_rent`), `406` (`slot_sof_tournament_patron_title`), `407` (`slot_sof_murder_grievance_score`).
  - Nuevos: `408` (`slot_sof_tournament_wins_count`), `409` (`slot_sof_tournament_last_win_day`).
- **Troop slots `485..499`:**
  - Existentes reutilizados: `487` (`slot_sof_guild_reputation`), `488` (`slot_sof_dynamic_epithet_id`).
  - Nuevos: `489` (`slot_sof_milestone_flags`), `490` (`slot_sof_active_contract_type`), `491` (`slot_sof_active_contract_target`), `492` (`slot_sof_active_contract_stage`), `493` (`slot_sof_active_contract_reward`), `494` (`slot_sof_active_contract_due_day`), `495` (`slot_sof_active_contract_party_id`), `496` (`slot_sof_guild_orders_tier`), `497` (`slot_sof_scholar_treatise_flags`), `498` (`slot_sof_regional_crisis_arc_id`), `499` (`slot_sof_bounty_kills_total`).
- **Party slots `615..634` (prefijo `slot_sof_village_`):**
  - Existentes reutilizados: `615` (`slot_sof_village_economy_tier`), `616` (`slot_sof_village_militia_strength`), `617` (`slot_sof_village_coexistence`), `618` (`slot_sof_village_refugee_count`), `619` (`slot_sof_village_rescue_active` reservado Spec #12), `620` (`slot_sof_village_weekly_profit`).
  - Nuevos: `621` (`slot_sof_village_tax_policy`), `622` (`slot_sof_village_raid_pause_until_day`), `623` (`slot_sof_village_upgrades_mask`), `624` (`slot_sof_village_tournament_cd_day`), `625` (`slot_sof_village_supply_sent_week`), `626` (`slot_sof_village_expedition_flag`).
- **Uso aditivo permitido:** `slot_sof_accounting_favors` (`461`) únicamente de forma aditiva (`+1`) al resolver favores/escoltas limpias.

## Contrato Completo de Scripts API (`src/sof_villages.py`)

- **Consultas (`8`):**
  1. `script_sof_villages_get_player_status`
  2. `script_sof_villages_get_rank_requirements`
  3. `script_sof_villages_get_village_summary`
  4. `script_sof_villages_get_village_upgrade_info`
  5. `script_sof_villages_get_tournament_status`
  6. `script_sof_villages_get_contract_status`
  7. `script_sof_villages_get_scholar_and_legacy_status`
  8. `script_sof_villages_get_expedition_rumor`
- **Acciones (`16`):**
  1. `script_sof_villages_do_init_world`
  2. `script_sof_villages_do_evaluate_rank`
  3. `script_sof_villages_do_grant_fief_de_bourse`
  4. `script_sof_villages_do_record_tournament_win`
  5. `script_sof_villages_do_record_battle_outcome`
  6. `script_sof_villages_do_build_village_upgrade`
  7. `script_sof_villages_do_set_village_tax_policy`
  8. `script_sof_villages_do_train_village_militia`
  9. `script_sof_villages_do_start_contract`
  10. `script_sof_villages_do_resolve_contract`
  11. `script_sof_villages_do_choose_legacy`
  12. `script_sof_villages_do_commission_scholar`
  13. `script_sof_villages_do_deliver_war_prisoners`
  14. `script_sof_villages_do_update_epithet_and_milestones`
  15. `script_sof_villages_do_daily_tick`
  16. `script_sof_villages_do_weekly_tick`

## Rendimiento y Seguridad del Motor

- **Cero `try_for_parties` frecuentes:** solo se usan `simple_triggers` escalonados a `24h` (`script_sof_villages_do_daily_tick`) y `168h` (`script_sof_villages_do_weekly_tick`) iterando únicamente rangos acotados (`p_village_1..p_salt_mine`).
- **Seguridad con partidas (`p_main_party == 0`):** toda operación sobre `slot_sof_active_contract_party_id` verifica `(gt, ":party_id", 0)` y `(party_is_active, ":party_id")` antes de usar o eliminar la partida.
- **Sin presentaciones complejas:** `src/module_presentations.py` no se toca; las pruebas en juego se exponen en `mnu_camp`, `mnu_village` y diálogos mínimos con señores/alcaldes/ancianos.
