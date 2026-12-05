# Diseño Técnico: `levant-economy-and-honorable-wealth` (Spec #5)

## Contexto

La Spec #5 implementa el pilar de economía honorable y moderna de *Sands of Faith V2* (`#1–#12`, `#32–#34`, `#43–#50` en `docs/roadmap-v2.md`) como lógica pura desacoplada en `src/sof_economy.py`, respetando los rangos de slots de `src/sof_constants.py`, la partición de pools `sof_pool_*` y las reglas de `docs/ui-rules-v2.md`.

## Metas y No-Metas

### Metas
- Exponer la totalidad de consultas y acciones de Spec #5 a través de scripts reutilizables `script_sof_economy_get_*` y `script_sof_economy_do_*` (retorno tabular en `reg0..reg10` y textos cortos con signo en `s0..s10`).
- Integrar los modificadores reales de precios, tarifas, empresas (`process_player_enterprise`) y libro comercial (`trade_ledger_write`) con ganchos mínimos en `src/module_*.py`.
- Cumplir estrictamente los 3 acotes del roadmap: (1) 3 políticas arancelarias simples en `slot 635`, (2) inflación temporal en denares sin múltiples divisas (`faction 223/225`), y (3) cría de caballos (`#32`) y almacenes (`#49`) automáticos sin microgestión semanal.
- Conservar 100 % intactos `src/module_presentations.py`, `src/module_mission_templates.py`, `prsnt_bank` (party slots `456..464`) y los slots `640–641` de Maravillas.

### No-Metas
- No construir presentaciones visuales de Pantalla 4 en `src/module_presentations.py` (reservado a Spec #10).
- No modificar opciones o triggers de aldeas `128/129` (propiedad de Spec #6 / M3).

## Decisiones de Diseño

### 1. Mapeo Declarado a Spec #10 (`docs/ui-rules-v2.md`)
Toda la API de `src/sof_economy.py` se integra en la **Pantalla Maestra 4: `Economía y Banca Templaria / Hawala`**, organizada en las 4 pestañas oficiales:
- **Pestaña `Comparador`:** tabla izquierda (`58%`) alimentada por `script_sof_economy_get_price_comparison`, `script_sof_economy_get_correspondent_report`, `script_sof_economy_get_auto_order`, `script_sof_economy_do_set_auto_order` (switch `[Auto-Buy]`) y `script_sof_economy_get_tariff_and_inflation`; tarjeta derecha inferior **Flujo Semanal** alimentada por `script_sof_economy_get_weekly_projection_and_alerts`.
- **Pestaña `Banca Templaria / Hawala`:** tarjeta derecha superior y vista completa alimentada por `script_sof_economy_get_bank_status`, `script_sof_economy_do_bank_operation`, `script_sof_economy_get_lord_loan_status`, `script_sof_economy_do_lord_loan`, `script_sof_economy_do_enforce_pledge` y `script_sof_economy_get_agenda_entry`.
- **Pestaña `Fondacos`:** alimentada por `script_sof_economy_get_fondaco_status`, `script_sof_economy_do_grant_fondaco`, `script_sof_economy_do_set_tariff_policy`, `script_sof_economy_get_enterprise_chain`, `script_sof_economy_do_upgrade_enterprise_or_warehouse`, `script_sof_economy_get_auction_and_monopoly`, `script_sof_economy_do_auction_bid` y `script_sof_economy_do_acquire_monopoly`.
- **Pestaña `Caravanas`:** alimentada por `script_sof_economy_get_commenda_status`, `script_sof_economy_do_invest_commenda`, `script_sof_economy_get_caravan_travel_options`, `script_sof_economy_do_caravan_travel`, `script_sof_economy_get_civic_contract` y `script_sof_economy_do_civic_or_engineering_contract`.

### 2. Registro de Constantes y Slots en `src/sof_constants.py`
Se respetan los prefijos exigidos por `tools/verify_baseline_fixes.py`:
- **Constantes:** `SOF_TARIFF_BALANCED=0`, `SOF_TARIFF_FREE_TRADE=1`, `SOF_TARIFF_PROTECTIONIST=2`; `SOF_REPUBLIC_NONE=0`, `SOF_REPUBLIC_VENICE=1`, `SOF_REPUBLIC_GENOA=2`, `SOF_REPUBLIC_PISA=3`; `SOF_INFRA_KHAN=1`, `SOF_INFRA_CISTERN=2`, `SOF_INFRA_ROAD=4`.
- **Troop slots (`455..469`, preservando `455..461`):**
  - `462 = slot_sof_hawala_balance`
  - `463 = slot_sof_bank_debt_due_day`
  - `464 = slot_sof_merchant_seal_tier`
  - `465 = slot_sof_commenda_party_id`
  - `466 = slot_sof_civic_contract_center`
  - `467 = slot_sof_civic_contract_type`
  - `468 = slot_sof_civic_contract_due_day`
  - `469 = slot_sof_lord_pledge_enforced`
- **Party slots (`635..654`, preservando `635..641` y prohibido `640..641`):**
  - `642 = slot_sof_center_guild_workshop_tier`
  - `643 = slot_sof_center_horse_breeding_tier`
  - `644 = slot_sof_center_infra_flags`
  - `645 = slot_sof_center_trade_safety_memory`
  - `646 = slot_sof_center_monopoly_until_day`
  - `647 = slot_sof_center_auction_lot_item`
  - `648 = slot_sof_center_auction_high_bid`
  - `649 = slot_sof_center_auction_high_bidder`
  - `650 = slot_sof_center_auction_end_day`
  - `651 = slot_sof_center_auto_order_good`
  - `652 = slot_sof_center_auto_order_thresholds`
  - `653 = slot_sof_center_warehouse_stock_value`
  - `654 = slot_sof_party_commenda_state`
- **Faction slots (`223` + `225..228`):**
  - `225 = slot_sof_faction_inflation_until_day`
  - `226 = slot_sof_faction_fondaco_bonuses`
  - `227 = slot_sof_faction_trade_season_mod`
  - `228 = slot_sof_faction_tariff_revenue`

### 3. Contrato Completo de Scripts (`src/sof_economy.py`)
- **Consultas (`14`):** `sof_economy_get_price_comparison`, `sof_economy_get_auto_order`, `sof_economy_get_bank_status`, `sof_economy_get_lord_loan_status`, `sof_economy_get_weekly_projection_and_alerts`, `sof_economy_get_agenda_entry`, `sof_economy_get_fondaco_status`, `sof_economy_get_tariff_and_inflation`, `sof_economy_get_enterprise_chain`, `sof_economy_get_auction_and_monopoly`, `sof_economy_get_commenda_status`, `sof_economy_get_caravan_travel_options`, `sof_economy_get_civic_contract`, `sof_economy_get_correspondent_report`.
- **Acciones (`15`):** `sof_economy_do_init_world`, `sof_economy_do_bank_operation`, `sof_economy_do_lord_loan`, `sof_economy_do_enforce_pledge`, `sof_economy_do_grant_fondaco`, `sof_economy_do_set_tariff_policy`, `sof_economy_do_upgrade_enterprise_or_warehouse`, `sof_economy_do_invest_commenda`, `sof_economy_do_auction_bid`, `sof_economy_do_acquire_monopoly`, `sof_economy_do_civic_or_engineering_contract`, `sof_economy_do_set_auto_order`, `sof_economy_do_caravan_travel`, `sof_economy_do_daily_tick`, `sof_economy_do_weekly_tick`.
- **Ganchos internos (`4`):** `sof_economy_get_price_modifier`, `sof_economy_get_tariff_and_safety_mod`, `sof_economy_do_adjust_enterprise_regs`, `sof_economy_do_process_lord_loan_tick`.

## Riesgos y Mitigaciones

- **Riesgo 1: `refresh_center_inventories` duplicado en `module_scripts.py` (`42618` vs `62489`).**
  - *Mitigación:* no depender del duplicado inactivo (`62489`); enganchar en `module_triggers.py` tras `script_refresh_center_inventories` (que `find_object` resuelve al índice `574`) si es necesario y concentrar los ciclos diarios/semanales en `SOF_ECONOMY_SIMPLE_TRIGGERS`.
- **Riesgo 2: Colisión con `prsnt_bank` (`party slots 456..464`) o `slot 461` (`accounting_favors`).**
  - *Mitigación:* Spec #5 solo usa *troop slots* `455..469` (nunca `party_*_slot` con esos IDs) y actualiza `461` de forma estrictamente aditiva.
- **Riesgo 3: Tokens de diálogo huérfanos en `process_dialogs.py`.**
  - *Mitigación:* validar todo el grafo de tokens `sof_econ_*` compilando con `python3 tools/build.py`.
