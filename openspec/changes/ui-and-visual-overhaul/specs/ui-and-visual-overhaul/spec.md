# Especificación: `ui-and-visual-overhaul` (Spec #10)

## Requisitos Funcionales

### RF-01: Sistema Visual Unificado (`src/sof_ui_kit.py`)
- Lienzo estándar con `set_fixed_point_multiplier(1000)` en coordenadas `0..1000` (X) × `0..750` (Y) y márgenes seguros `x: 40..960`, `y: 35..715`.
- Fondo de panel carbón mate oscuro (`0x141312` / `0x161513`, opacidad `0xDC`–`0xEB`), bordes `1px` bronce envejecido (`0xB5945B` / `0xC6A15B`).
- Paleta tipográfica obligatoria: principal crema (`0xEDE6D8`), secundario piedra (`0x9E9689`), oro activo (`0xC9A45C`), positivo (`0x3FA36C`), negativo (`0xC24B4B`), alerta (`0xD4953A`).
- Escalado nativo exacto de `mesh_white_plane` (`scale = pixels * 50` en `fixed_point_multiplier(1000)`).
- Todas las ventanas modales incluyen pestañas superiores con subrayado dorado y botón `[Done]` en la esquina inferior derecha.

### RF-02: Pantalla 1 — HUD Táctico de Batalla + Rueda Radial (`prsnt_sof_battle_hud`, `prsnt_sof_tactical_wheel`)
- **HUD Táctico (`prsnt_sof_battle_hud`, no bloqueante):**
  - Arriba-centro: barra compacta de fase táctica, clima/calor, socorro y moral usando `script_sof_battles_get_hud_summary`.
  - Abajo-izquierda: tarjetas compactas de divisiones `0..2` (Infantería, Arqueros, Caballería) con iconos `mesh_cb_ui_icon_infantry/archer/horseman` y estado desde `script_sof_battles_get_division_status`.
  - Abajo-derecha: widget reducido de vida/montura/fatiga y atajos `[U] Rueda`, `[M] Caballo`, `[N] Grito`.
- **Rueda Radial Táctica (`prsnt_sof_tactical_wheel`, modal con pausa táctica):**
  - 8 segmentos dispuestos radialmente alrededor de un núcleo selector de división (`Todas / 0..8`):
    1. Formaciones (`La Boîte` / `Escudos` / `Cuña`) → `sof_battles_do_order_formation`
    2. Muro de Lanzas → `sof_battles_do_order_spearwall`
    3. Caballería *Karr wa-Farr* → `sof_battles_do_order_karr_wa_farr`
    4. Tiradores (Salva / Alterno) → `sof_battles_do_order_volley`
    5. División Rápida → `sof_battles_do_quick_split`
    6. Retaguardia y Retirada → `sof_battles_do_tactical_retreat`
    7. Pedir Socorro / Refuerzos → `sof_battles_do_request_relief`
    8. Parlamento / Estandarte / Grito → `sof_battles_do_parley_or_rally`
  - Tira opcional de acciones rápidas de asedio (`Zapa`, `Máquinas`, `Capitulación`) conectadas a `sof_sieges_get_siege_status`, `sof_sieges_do_siege_sap`, `sof_sieges_do_siege_engines`, `sof_sieges_do_siege_capitulation`.
- **Triggers en `lead_charge`:** tecla `key_u` abre la Rueda Radial Táctica (sin colisionar con `V`/`M`/`N`/`I`); tecla `key_h` alterna el HUD táctico compacto.

### RF-03: Pantalla 2 — Panel de Campaña Despejado (`prsnt_sof_campaign_hud`)
- Píldora superior centrada: Acto, Día, Modo y Clima desde `sof_campaign_get_overview` y `sof_battles_get_supplies_status`.
- Arriba-derecha: 3 filtros interactivos (*Comercio*, *Suministros*, *Guerra*) que muestran en una tarjeta compacta el estado resumido correspondiente (incluyendo flota naval desde `sof_sieges_get_naval_status`).
- Abajo-centro: barra limpia de 2 filas:
  - Fila superior: 5 accesos directos a *Casa y Corte*, *Economía y Banca*, *Diplomacia y Némesis*, *Rueda Táctica* y *Reabastecer / Soltar Bagaje*.
  - Fila inferior: Denares, Balance semanal (`sof_economy_get_weekly_projection_and_alerts`), Agua, Forraje, Moral y Rango (`sof_villages_get_player_status`).

### RF-04: Pantalla 3 — Casa, Corte y Aldeas (`prsnt_sof_house_court`)
- 5 pestañas: `Resumen | Corte Real | Aldeas y Feudos | Guarniciones | Códice`.
- Layout oscuro pulido en 3 columnas (`26% / 48% / 26%`):
  - Izquierda (`26%`): lista seleccionable de feudos/aldeas y estado del jugador (`sof_villages_get_player_status`, `sof_court_get_camp_aide_status`).
  - Centro (`48%`): ficha del feudo/pestaña activa con 3 barras de estado (*Prosperidad / Convivencia / Milicia*), cuadrícula `2x3` de mejoras con botones `[Construir]` (`sof_villages_get_village_summary`, `sof_villages_get_village_upgrade_info`, `sof_villages_do_build_village_upgrade`), cargos de corte (`sof_court_get_court_summary`, `sof_court_do_use_office_power`), guarniciones/patrullas (`sof_court_get_garrison_and_patrol_status`, `sof_court_do_dispatch_recruiter`, `sof_court_do_spawn_patrol`) y códice (`sof_battles_get_chronicle_summary`).
  - Derecha (`26%`): panel del Consejero (*Senescal* / *Wazir*) con máximo 2 recomendaciones desde `sof_court_get_advisor_recommendations` y botones `[Aprobar]` / `[Delegar]` llamando a `sof_court_do_execute_advisor_rec`.

### RF-05: Pantalla 4 — Economía y Banca Templaria / *Hawala* (`prsnt_sof_economy_bank`)
- 4 pestañas: `Comparador | Banca Templaria / Hawala | Fondacos | Caravanas`.
- Layout oscuro pulido en 2 columnas (`58% / 42%`):
  - Izquierda (`58%`): comparador comercial por ciudad (`sof_economy_get_price_comparison`) con precios, margen `%` coloreado y checkbox `[Auto-Buy]` (`mesh_checkbox_off`/`on` → `sof_economy_get_auto_order`, `sof_economy_do_set_auto_order`); vistas específicas para pestañas *Fondacos* (`sof_economy_get_fondaco_status`, `sof_economy_do_grant_fondaco`) y *Caravanas* (`sof_economy_get_commenda_status`, `sof_economy_do_invest_commenda`).
  - Derecha (`42%`): 2 tarjetas apiladas — **Banca Templaria / *Hawala*** (`sof_economy_get_bank_status` + botones rápidos de depósito/retiro vía `sof_economy_do_bank_operation`) y **Flujo Semanal** (`sof_economy_get_weekly_projection_and_alerts` con barras horizontales y total neto dorado).

### RF-06: Pantalla 5 — Diplomacia, Dinastía y Tablero de Némesis (`prsnt_sof_diplomacy_nemesis`)
- 4 pestañas: `Reinos | Dinastía / Capítulo | Némesis e Intriga | Victoria`.
- Layout oscuro pulido en 2 columnas (`38% / 62%`):
  - Izquierda (`38%`): lista de los 6 reinos del Levante con escudo (`mesh_ui_kingdom_shield_1..6`), relación y estado (*Hudna* / *En Guerra*) desde `sof_diplomacy_get_kingdom_status` y botón `[Proponer Hudna]` (`sof_diplomacy_do_propose_hudna`).
  - Derecha (`62%`): ficha de **Némesis** (`sof_battles_get_nemesis_info` con marcador `V/D`, rasgos y botones `[Espiar]` / `[Masyaf]` vía `sof_diplomacy_do_deploy_agent`, `sof_diplomacy_do_masyaf_deal`) + pestaña Dinastía/Capítulo (`sof_diplomacy_get_dynasty_or_chapter_status`, `sof_diplomacy_do_spawn_heir`, `sof_diplomacy_do_chapter_vote_campaign`) + 4 barras finas de progreso hacia las 4 Vías de Victoria (`sof_campaign_get_victory_scores`, `sof_campaign_get_overview`, `sof_campaign_get_crisis_status`, `sof_campaign_do_claim_victory`).

## Requisitos No Funcionales
- **APPEND-ONLY** en `module_presentations.py`, `module_scripts.py`, `module_mission_templates.py` y `module_game_menus.py`.
- Cero variables globales que colisionen con la base v2.3: prefijo estricto `$g_sof_ui_*`.
- Sin dependencias externas ni archivos `.brf` nuevos.
