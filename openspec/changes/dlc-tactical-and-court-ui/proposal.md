# Propuesta — Spec #13 (`dlc-tactical-and-court-ui`)

## Resumen
Implementar las **20 vistas tácticas, cortesanas y de legado del DLC (`#171–#190`)** de *Sands of Faith V2: Sangre, Honor y Legado de Outremer* bajo el estándar visual único definido en `docs/ui-rules-v2.md` (*Bannerlord* oscuro pulido y simplificado, lienzo `1000x750`, márgenes seguros `x: 40..960`, `y: 35..715`).

## Motivación
La Spec #12 (`src/sof_dlc.py`) entregó las 20 mecánicas del DLC (`#151–#170`) con 47 scripts API (`script_sof_dlc_*`), pero solo contaba con un menú temporal de campamento. Esta spec conecta todas las APIs del DLC y las APIs base (`sof_battles_*`, `sof_sieges_*`, `sof_economy_*`, `sof_court_*`, `sof_diplomacy_*`, `sof_campaign_*`) a **6 presentaciones modales interactivas `1000x750`** accesibles desde un hub limpio en campamento y con navegación por pestañas entre sí.

## Alcance
- Módulo autocontenido `src/sof_dlc_ui.py` (con helpers propios de layout `1000x750`, sin depender de archivos de Spec #10 para evitar conflictos en desarrollo paralelo).
- **6 presentaciones `prsnt_sof_dlc_*`** que cubren íntegramente `#171–#190`:
  1. `prsnt_sof_dlc_sand_table` (`#171`, `#173`, `#174`, `#178`)
  2. `prsnt_sof_dlc_siege_table` (`#172`, `#157`, `#158`, `#164`)
  3. `prsnt_sof_dlc_duel_and_loadouts` (`#175`, `#176`, `#177`, `#151`, `#159`)
  4. `prsnt_sof_dlc_nautical_shadow` (`#179`, `#180`, `#181`, `#182`, `#153`, `#155`, `#156`, `#160`, `#161`, `#162`, `#169`)
  5. `prsnt_sof_dlc_court_auction` (`#183`, `#184`, `#185`, `#186`, `#187`, `#167`, `#168`)
  6. `prsnt_sof_dlc_legacy_dispatch` (`#188`, `#189`, `#190`, `#154`, `#163`, `#165`, `#166`, `#170`)
- Enlaces **append-only** al final de `src/module_presentations.py`, `src/module_scripts.py` y `src/module_game_menus.py` (más opción `camp_sof_dlc_ui_hub` en `mnu_camp`), preservando el 100 % de los índices base v2.3.

## Exclusiones
- No se modifican mallas ni recursos binarios; se usan únicamente mallas existentes en `src/ID_meshes.py` (`mesh_white_plane`, `mesh_checkbox_off/on`, `mesh_ui_kingdom_shield_1..6`, `mesh_cb_ui_icon_infantry/archer/horseman`).
- Prototipado en OpenPencil omitido explícitamente por decisión del usuario.
