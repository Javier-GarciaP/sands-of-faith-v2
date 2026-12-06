# Propuesta: Renovación de Interfaz y HUD Táctico (`ui-and-visual-overhaul` — Spec #10)

## Contexto y Motivación

Las Specs #3–#9 y #11 ya implementaron toda la lógica funcional de *Sands of Faith V2* en módulos independientes (`sof_battles.py`, `sof_sieges.py`, `sof_economy.py`, `sof_villages.py`, `sof_court.py`, `sof_diplomacy.py`, `sof_campaign.py`) exponiendo más de 180 scripts `script_sof_*_get_*` y `script_sof_*_do_*`, pero el jugador aún accede a ellas mediante menús temporales dispersos en `mnu_camp`.

Esta especificación implementa el sistema visual unificado definido en `docs/ui-rules-v2.md` (estilo *Bannerlord* oscuro pulido y simplificado sobre lienzo `1000x750`) y conecta las **5 Pantallas Maestras** (`#101–#150` del roadmap) sobre presentaciones reales de Warband en `src/module_presentations.py`.

## Alcance

1. **Kit de Componentes UI (`src/sof_ui_kit.py`):**
   - Generadores Python puros de tuplas Warband para paneles oscuros mate (`0x141312` / `0x161513`), bordes finos bronce `1px` (`0xB5945B` / `0xC6A15B`), barras horizontales de progreso, textos con paleta oficial (`0xEDE6D8`, `0x9E9689`, `0xC9A45C`, `0x3FA36C`, `0xC24B4B`, `0xD4953A`), botones interactivos, barra de pestañas con subrayado dorado y botón `[Done]` abajo-derecha.
   - Uso exclusivo de mallas verificadas existentes en `src/ID_meshes.py` (`mesh_white_plane`, `mesh_checkbox_off`, `mesh_checkbox_on`, `mesh_ui_kingdom_shield_1..6`, `mesh_cb_ui_icon_infantry/archer/horseman`).

2. **Módulo de Presentaciones (`src/sof_ui.py`):**
   - **Pantalla 1 (`prsnt_sof_battle_hud` + `prsnt_sof_tactical_wheel`):** HUD táctico compacto de batalla + Rueda Radial Táctica de 8 segmentos centrada con pausa táctica, conectada a `sof_battles_*` y `sof_sieges_*`, más trigger de teclado limpio en `lead_charge` (`key_u` para rueda táctica, `key_h` para alternar HUD).
   - **Pantalla 2 (`prsnt_sof_campaign_hud`):** Panel de campaña despejado (píldora superior de Acto/Día/Clima, 3 filtros Comercio/Suministros/Guerra, barra inferior de 2 filas con accesos directos a las otras pantallas y métricas clave).
   - **Pantalla 3 (`prsnt_sof_house_court`):** 5 pestañas (`Resumen | Corte Real | Aldeas y Feudos | Guarniciones | Códice`), layout `26% / 48% / 26%` con lista de feudos, barras de estado, cuadrícula `2x3` de mejoras y panel de Consejero (`[Aprobar]` / `[Delegar]`).
   - **Pantalla 4 (`prsnt_sof_economy_bank`):** 4 pestañas (`Comparador | Banca Templaria / Hawala | Fondacos | Caravanas`), layout `58% / 42%` con comparador comercial + toggle Auto-Buy, tarjeta de Banca Templaria/*Hawala* y barras de flujo semanal.
   - **Pantalla 5 (`prsnt_sof_diplomacy_nemesis`):** 4 pestañas (`Reinos | Dinastía / Capítulo | Némesis e Intriga | Victoria`), layout `38% / 62%` con lista de reinos/*hudna*, ficha de Némesis y 4 barras de progreso hacia las 4 Vías de Victoria.

3. **Enlaces APPEND-ONLY sin romper compatibilidad:**
   - `src/module_presentations.py`: añadir `SOF_UI_PRESENTATIONS` al final.
   - `src/module_scripts.py`: añadir `SOF_UI_SCRIPTS` al final.
   - `src/module_mission_templates.py`: añadir `SOF_UI_MISSION_TRIGGERS` a `lead_charge`.
   - `src/module_game_menus.py`: añadir entrada unificada `camp_sof_ui_hub` en `mnu_camp` y `SOF_UI_MENUS` al final.

## Criterios de Aceptación

- Todas las mallas referenciadas existen en `src/ID_meshes.py`.
- Todos los `call_script` invocados existen en `src/ID_scripts.py` con el número exacto de parámetros.
- `python3 tools/build.py` genera los 32 `.txt` sin errores ni warnings de símbolos indefinidos.
- `python3 tools/verify_baseline_fixes.py` pasa al 100 %.
