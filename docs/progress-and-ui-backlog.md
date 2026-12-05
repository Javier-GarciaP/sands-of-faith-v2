# Sands of Faith V2 — Estado del Roadmap y Backlog de UI (Spec #10)

> **Actualizado:** 2026-12-04 (rama `feature/wave-1-integration` sobre `dev`).
> **Propósito:** Referencia rápida para saber qué del [roadmap-v2.md](roadmap-v2.md) ya está implementado, qué falta para las Oleadas 2–4 y qué APIs exactas debe conectar **Spec #10** sobre las 5 pantallas de [ui-rules-v2.md](ui-rules-v2.md).

---

## 1. Estado del Roadmap (13 Specs)

| Spec | Dominio | Estado | Rama / Módulo |
| :--- | :--- | :--- | :--- |
| **#1** | `module-system-pipeline` | **Hecho y en `dev`** (`PR #1`, archivada) | `tools/decomp_cli/`, `tools/build.py`, `src/` |
| **#2** | `baseline-stability-fixes` | **Hecho y en `dev`** (`PR #2`, archivada) | `src/sof_constants.py`, pools `sof_pool_*`, `docs/ui-rules-v2.md` |
| **#3** | `tactical-battles-and-epic-war` | **Hecho en Oleada 1** *(pendiente PR a `dev` y archivo)* | `feature/tactical-battles-and-epic-war` → `src/sof_battles.py` |
| **#5** | `levant-economy-and-honorable-wealth` | **Hecho en Oleada 1** *(pendiente PR a `dev` y archivo)* | `feature/levant-economy-and-honorable-wealth` → `src/sof_economy.py` |
| **#6** | `commoner-ascent-villages-tournaments` | **Hecho en Oleada 1** *(pendiente PR a `dev` y archivo)* | `feature/commoner-ascent-villages-tournaments` → `src/sof_villages.py` |
| **#4** | `sieges-naval-and-levant-warfare` | **Hecho en Oleada 2** | `feature/sieges-naval-and-levant-warfare` → `src/sof_sieges.py` (`party 655–689`) |
| **#7–#8** | `household-advisors-and-garrisons` + `companions-and-captains` | **Pendiente — Oleada 2** | `src/sof_court.py` (`troop 410–424`, `faction 235–249`) |
| **#9** | `living-diplomacy-dynasty-intrigue` | **Pendiente — Oleada 2** | `src/sof_diplomacy.py` (`troop 425–439`, `faction 220–234`, `250–264`) |
| **#11** | `campaign-acts-endgame-and-cinematics` | **Pendiente — Oleada 3** | `src/sof_campaign.py` (`faction 280–299`) |
| **#10** | `ui-and-visual-overhaul` | **Pendiente — Oleada 3** *(OpenPencil previo)* | `src/module_presentations.py` (5 pantallas `1000x750`) |
| **#12** | `dlc-blood-honor-and-legacy` | **Pendiente — Oleada 4 (DLC)** | 20 mecánicas `#151–#170` sobre slots/pools ya reservados |
| **#13** | `dlc-tactical-and-court-ui` | **Pendiente — Oleada 4 (DLC)** | 20 pantallas tácticas/cortesanas `#171–#190` |

---

## 2. Backlog de Conexión para Spec #10 (APIs listas de Oleada 1)

Ninguna spec de Oleada 1 tocó `src/module_presentations.py`. Todas exponen scripts `get_*` (`reg0..reg10`, `s0..s10`) y `do_*` listos para conectar a las 5 pantallas de `docs/ui-rules-v2.md`:

| Pantalla / Pestaña (`docs/ui-rules-v2.md`) | Módulo fuente | Scripts API a conectar en Spec #10 | Menú temporal a reemplazar/ocultar |
| :--- | :--- | :--- | :--- |
| **1. HUD Táctico de Batalla + Rueda Radial (8 segmentos)** | `src/sof_battles.py` (Spec #3) | `get_hud_summary`, `get_division_status`, `get_scouting_report`, `get_relief_status`; acciones: `do_order_formation`, `do_order_spearwall`, `do_order_karr_wa_farr`, `do_order_volley`, `do_quick_split`, `do_tactical_retreat`, `do_request_relief`, `do_parley_or_rally`, `do_call_mount` | `mnu_sof_battles_camp_hub` y entradas temporales en `mnu_simple_encounter` |
| **2. Mapa de Campaña Despejado** *(barra 2 filas + píldora clima + 3 filtros)* | `src/sof_battles.py` + `src/sof_economy.py` + `src/sof_villages.py` | `sof_battles_get_supplies_status`, `sof_battles_get_doctrine_info`, `sof_battles_do_drop_baggage`, `sof_battles_do_seek_fortress_refuge`, `sof_economy_get_weekly_projection_and_alerts`, `sof_villages_get_player_status` | Accesos temporales `camp_sof_economy`, `camp_sof_battles`, `camp_sof_villages` en `mnu_camp` |
| **3. Casa, Corte y Aldeas** *(pestañas `Resumen`, `Aldeas y Feudos`, `Códice`)* | `src/sof_villages.py` (Spec #6) + `src/sof_battles.py` (Crónica) | `get_player_status`, `get_rank_requirements`, `get_village_summary`, `get_village_upgrade_info`, `get_tournament_status`, `get_contract_status`, `get_scholar_and_legacy_status`, `get_expedition_rumor`; acciones: `do_evaluate_rank`, `do_grant_fief_de_bourse`, `do_build_village_upgrade`, `do_set_village_tax_policy`, `do_train_village_militia`, `do_start_contract`, `do_resolve_contract`, `do_choose_legacy`, `do_commission_scholar`; más `sof_battles_get_chronicle_summary` | `mnu_sof_villages_camp_hub` y ganchos temporales en `mnu_village` |
| **4. Economía y Banca Templaria / *Hawala*** *(4 pestañas)* | `src/sof_economy.py` (Spec #5) | `get_price_comparison`, `get_auto_order`, `get_bank_status`, `get_lord_loan_status`, `get_weekly_projection_and_alerts`, `get_agenda_entry`, `get_fondaco_status`, `get_tariff_and_inflation`, `get_enterprise_chain`, `get_auction_and_monopoly`, `get_commenda_status`, `get_caravan_travel_options`, `get_civic_contract`, `get_correspondent_report`; acciones: `do_bank_operation`, `do_lord_loan`, `do_enforce_pledge`, `do_grant_fondaco`, `do_set_tariff_policy`, `do_upgrade_enterprise_or_warehouse`, `do_invest_commenda`, `do_auction_bid`, `do_acquire_monopoly`, `do_civic_or_engineering_contract`, `do_set_auto_order`, `do_caravan_travel` | `mnu_sof_economy_town_hub`, `mnu_sof_economy_center_policy`, `mnu_sof_economy_camp` |
| **5. Diplomacia, Dinastía y Tablero de Némesis** *(pestaña `Némesis e Intriga`)* | `src/sof_battles.py` (Spec #3) | `sof_battles_get_nemesis_info`, `sof_battles_do_assign_war_council_role` *(las pestañas `Reinos`, `Dinastía/Capítulo` y `Victoria` se conectarán con Specs #7–#9 y #11)* | Diálogo temporal `sof_battles_warcouncil_hub` |
| **1 y 2. Asedios Avanzados, Guerra Naval y Campamento Vivo** *(HUD Batalla/Asedio + Mapa de Campaña)* | `src/sof_sieges.py` (Spec #4) | `get_siege_status`, `get_capitulation_odds`, `get_port_info`, `get_naval_status`, `get_camp_status`; acciones: `do_siege_sap`, `do_siege_countermine`, `do_siege_night_infiltration`, `do_siege_engines`, `do_siege_naffatun`, `do_siege_blockade`, `do_siege_capitulation`, `do_siege_postern_bribe`, `do_siege_sortie`, `do_siege_concentric_phase`, `do_port_travel`, `do_naval_maintenance`, `do_hire_aux_fleet`, `do_corsair_action`, `do_naval_blockade`, `do_amphibious_landing`, `do_rescue_shipwreck`, `do_camp_palisade`, `do_camp_smithy`, `do_camp_hunt`, `do_camp_watchtower` | `mnu_sof_sieges_siege_hub`, `mnu_sof_sieges_port_hub`, `mnu_sof_sieges_camp_hub` y diálogo `sof_sieges_capitulation_reply` |

---

## 3. Pendientes Antes de Arrancar Oleada 2

1. *(Opcional)* Probar `feature/wave-1-integration` en Warband (`tools/sync.sh` + revisar `rgl_log.txt`).
2. Abrir PR de `feature/wave-1-integration` → `dev`, mergear y archivar las 3 specs en `openspec/changes/archive/` para que **Oleada 2** (`Specs #4, #7–#8, #9`) parta limpia desde `dev` actualizado.
3. En **Oleada 2**, cada agente debe actualizar la tabla de la Sección 2 de este archivo con sus propios `script_sof_<dominio>_get_*` / `do_*` para que **Spec #10** tenga el inventario completo en un solo lugar.
