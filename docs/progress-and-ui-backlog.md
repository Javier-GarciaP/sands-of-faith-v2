# Sands of Faith V2 — Estado del Roadmap y Backlog de UI (Spec #10)

> **Actualizado:** 2026-12-05 (rama `feature/campaign-acts-endgame-and-cinematics` sobre `dev`).
> **Propósito:** Referencia maestra del avance del [roadmap-v2.md](roadmap-v2.md) y el inventario exacto de APIs que debe conectar **Spec #10** sobre las 5 pantallas de [ui-rules-v2.md](ui-rules-v2.md).

---

## 1. Estado del Roadmap (13 Specs)

| Spec | Dominio | Estado | Rama / Módulo |
| :--- | :--- | :--- | :--- |
| **#1** | `module-system-pipeline` | **Hecho y en `dev`** (`PR #1`, archivada) | `tools/decomp_cli/`, `tools/build.py`, `src/` |
| **#2** | `baseline-stability-fixes` | **Hecho y en `dev`** (`PR #2`, archivada) | `src/sof_constants.py`, pools `sof_pool_*`, `docs/ui-rules-v2.md` |
| **#3** | `tactical-battles-and-epic-war` | **Hecho y en `dev`** (`PR #3`, Oleada 1) | `src/sof_battles.py` (`30` APIs) |
| **#5** | `levant-economy-and-honorable-wealth` | **Hecho y en `dev`** (`PR #3`, Oleada 1) | `src/sof_economy.py` (`33` APIs) |
| **#6** | `commoner-ascent-villages-tournaments` | **Hecho y en `dev`** (`PR #3`, Oleada 1) | `src/sof_villages.py` (`26` APIs) |
| **#4** | `sieges-naval-and-levant-warfare` | **Hecho y en `dev`** (`PR #4`, Oleada 2) | `src/sof_sieges.py` (`29` APIs) |
| **#7–#8** | `household-advisors-and-garrisons` + `companions-and-captains` | **Hecho y en `dev`** (`PR #4`, Oleada 2) | `src/sof_court.py` (`23` APIs) |
| **#9** | `living-diplomacy-dynasty-intrigue` | **Hecho y en `dev`** (`PR #4`, Oleada 2) | `src/sof_diplomacy.py` (`28` APIs) |
| **#11** | `campaign-acts-endgame-and-cinematics` | **Hecho en Oleada 3** *(rama `feature/campaign-acts-endgame-and-cinematics`)* | `src/sof_campaign.py` (`20` APIs, `faction 280–299`) |
| **#10** | `ui-and-visual-overhaul` | **Pendiente — Oleada 3** *(OpenPencil previo)* | `src/module_presentations.py` (5 pantallas `1000x750`) |
| **#12** | `dlc-blood-honor-and-legacy` | **Pendiente — Oleada 4 (DLC)** | 20 mecánicas `#151–#170` sobre slots/pools ya reservados |
| **#13** | `dlc-tactical-and-court-ui` | **Pendiente — Oleada 4 (DLC)** | 20 pantallas tácticas/cortesanas `#171–#190` |

---

## 2. Backlog de Conexión para Spec #10 (189 APIs listas de Oleadas 1 + 2 + Spec #11)

Ninguna spec de Oleadas 1, 2 ni Spec #11 tocó `src/module_presentations.py` (0 líneas). Todas exponen scripts `get_*` (`reg0..reg10`, `s0..s10`) y `do_*` listos para conectar a las 5 pantallas de `docs/ui-rules-v2.md`:

| Pantalla / Pestaña (`docs/ui-rules-v2.md`) | Módulos fuente | Scripts API a conectar en Spec #10 | Menús/diálogos temporales a reemplazar |
| :--- | :--- | :--- | :--- |
| **1. HUD Táctico de Batalla + Rueda Radial (8 segmentos)** | `sof_battles.py` (#3) + `sof_sieges.py` (#4) | **Batallas:** `get_hud_summary`, `get_division_status`, `get_scouting_report`, `get_relief_status`; acciones: `do_order_formation`, `do_order_spearwall`, `do_order_karr_wa_farr`, `do_order_volley`, `do_quick_split`, `do_tactical_retreat`, `do_request_relief`, `do_parley_or_rally`, `do_call_mount`. **Asedios:** `get_siege_status`, `get_capitulation_odds`, `do_siege_sap`, `do_siege_countermine`, `do_siege_night_infiltration`, `do_siege_engines`, `do_siege_naffatun`, `do_siege_blockade`, `do_siege_capitulation`, `do_siege_postern_bribe`, `do_siege_sortie`, `do_siege_concentric_phase`. | `mnu_sof_battles_camp_hub`, `mnu_simple_encounter`, `mnu_castle_besiege` |
| **2. Mapa de Campaña Despejado** *(barra 2 filas + píldora Acto/clima + 3 filtros)* | `sof_battles.py` (#3) + `sof_sieges.py` (#4) + `sof_economy.py` (#5) + `sof_villages.py` (#6) + `sof_campaign.py` (#11) | `sof_battles_get_supplies_status`, `sof_battles_get_doctrine_info`, `sof_battles_do_drop_baggage`, `sof_battles_do_seek_fortress_refuge`; **Naval/Campamento:** `sof_sieges_get_port_info`, `sof_sieges_get_naval_status`, `sof_sieges_get_camp_status`, `do_port_travel`, `do_naval_maintenance`, `do_hire_aux_fleet`, `do_corsair_action`, `do_naval_blockade`, `do_amphibious_landing`, `do_rescue_shipwreck`, `do_camp_palisade`, `do_camp_smithy`, `do_camp_hunt`, `do_camp_watchtower`; `sof_economy_get_weekly_projection_and_alerts`; `sof_villages_get_player_status`; **Acto/Modo/Audio (#11):** `sof_campaign_get_overview`, `sof_campaign_get_crisis_status`, `sof_campaign_get_audio_state`, `sof_campaign_do_set_mode`, `sof_campaign_do_update_music`. | `camp_sof_*` en `mnu_camp`, `mnu_sof_sieges_camp_hub`, `mnu_sof_campaign_camp_hub`, ganchos de puerto en `mnu_town` |
| **3. Casa, Corte y Aldeas** *(5 pestañas + panel Consejero)* | `sof_villages.py` (#6) + `sof_court.py` (#7–#8) + `sof_battles.py` (#3) | **Aldeas/Escalafón:** `get_player_status`, `get_rank_requirements`, `get_village_summary`, `get_village_upgrade_info`, `get_tournament_status`, `get_contract_status`, `get_scholar_and_legacy_status`, `get_expedition_rumor` + `do_*`; `sof_battles_get_chronicle_summary`. **Corte/Capitanes (#7–#8):** `get_camp_aide_status`, `get_court_summary`, `get_advisor_recommendations`, `get_garrison_and_patrol_status`, `get_audience_case`, `get_companion_loyalty`, `get_captain_status`; acciones: `do_camp_aide_action`, `do_appoint_office`, `do_use_office_power`, `do_refresh_advisor`, `do_execute_advisor_rec`, `do_dispatch_recruiter`, `do_spawn_patrol`, `do_resolve_audience`, `do_set_coexistence_policy`, `do_companion_favor`, `do_appoint_captain`, `do_dismiss_captain`, `do_elevate_to_baron`. | `mnu_sof_villages_camp_hub`, `mnu_sof_court_camp_hub`, ganchos en `mnu_village` |
| **4. Economía y Banca Templaria / *Hawala*** *(4 pestañas)* | `sof_economy.py` (#5) | `get_price_comparison`, `get_auto_order`, `get_bank_status`, `get_lord_loan_status`, `get_weekly_projection_and_alerts`, `get_agenda_entry`, `get_fondaco_status`, `get_tariff_and_inflation`, `get_enterprise_chain`, `get_auction_and_monopoly`, `get_commenda_status`, `get_caravan_travel_options`, `get_civic_contract`, `get_correspondent_report` + 12 acciones `do_*`. | `mnu_sof_economy_town_hub`, `mnu_sof_economy_center_policy`, `mnu_sof_economy_camp` |
| **5. Diplomacia, Dinastía y Tablero de Némesis** *(4 pestañas)* | `sof_battles.py` (#3) + `sof_diplomacy.py` (#9) + `sof_campaign.py` (#11) | **Némesis (#3):** `sof_battles_get_nemesis_info`, `sof_battles_do_assign_war_council_role`. **Diplomacia/Dinastía/Intriga (#9):** `get_kingdom_status`, `get_alliance_evaluation`, `get_dynasty_or_chapter_status`, `get_heir_details`, `get_intrigue_overview`, `get_agent_details`, `get_levant_event_status`; acciones: `do_propose_hudna`, `do_negotiate_alliance`, `do_set_embargo`, `do_sulh_arbitration`, `do_waqf_patronage`, `do_send_cultural_gift`, `do_clergy_petition`, `do_exchange_aman_hostage`, `do_grant_exile_asylum`, `do_external_embassy`, `do_set_order_commune_stance`, `do_spawn_heir`, `do_assign_heir_tutor`, `do_arrange_dynastic_marriage`, `do_chapter_vote_campaign`, `do_deploy_agent`, `do_covert_operation`, `do_masyaf_deal`. **Pestaña `Victoria` (#11):** `sof_campaign_get_overview`, `sof_campaign_get_victory_scores`, `sof_campaign_get_act_requirements`, `sof_campaign_get_crisis_status`, `sof_campaign_get_chronicle_entry`, `sof_campaign_get_living_rumor`, `sof_campaign_get_audio_state`; acciones: `sof_campaign_do_set_mode`, `sof_campaign_do_recalculate_scores`, `sof_campaign_do_evaluate_act_progression`, `sof_campaign_do_trigger_crisis`, `sof_campaign_do_crisis_countermeasure`, `sof_campaign_do_claim_victory`, `sof_campaign_do_trigger_chronicle`, `sof_campaign_do_advance_rumor_queue`, `sof_campaign_do_update_music`, `sof_campaign_do_dispatch_voice_hook`. | `sof_battles_warcouncil_hub`, `sof_diplomacy_lord_hub`, `mnu_sof_diplomacy_camp_hub`, `mnu_sof_campaign_camp_hub`, `mnu_sof_campaign_chronicle_view`, `sof_campaign_tavern_rumors` |

---

## 3. Pendientes para Cerrar Oleada 3

1. Mergear `feature/campaign-acts-endgame-and-cinematics` (Spec #11) → `dev` vía PR.
2. **Spec #10** (`ui-and-visual-overhaul`): prototipar las 5 pantallas exactas `1000x750` en **OpenPencil** para revisión de José Javier y conectar las ~189 APIs en `src/module_presentations.py`.
