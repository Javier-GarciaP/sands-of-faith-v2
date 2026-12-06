# Tareas — Spec #13 (`dlc-tactical-and-court-ui`)

- [x] Crear artefactos OpenSpec (`proposal.md`, `specs/dlc-tactical-and-court-ui/spec.md`, `design.md`, `tasks.md`).
- [x] Implementar helpers visuales `1000x750` (paleta Bannerlord oscura, bordes bronce, barras, barra de 6 pestañas y `[Done]`) en `src/sof_dlc_ui.py`.
- [x] Implementar `prsnt_sof_dlc_sand_table` (`#171`, `#173`, `#174`, `#178`) conectada a `sof_battles_*` y `sof_dlc_*`.
- [x] Implementar `prsnt_sof_dlc_siege_table` (`#172`, `#157`, `#158`, `#164`) conectada a `sof_sieges_*` y `sof_dlc_*`.
- [x] Implementar `prsnt_sof_dlc_duel_and_loadouts` (`#175`, `#176`, `#177`, `#151`, `#159`) conectada a `sof_dlc_*`.
- [x] Implementar `prsnt_sof_dlc_nautical_shadow` (`#179`, `#180`, `#181`, `#182`, `#153`, `#155`, `#156`, `#160`, `#161`, `#162`, `#169`) conectada a `sof_sieges_*`, `sof_diplomacy_*`, `sof_battles_*` y `sof_dlc_*`.
- [x] Implementar `prsnt_sof_dlc_court_auction` (`#183`, `#184`, `#185`, `#186`, `#187`, `#167`, `#168`) conectada a `sof_economy_*`, `sof_court_*`, `sof_diplomacy_*` y `sof_dlc_*`.
- [x] Implementar `prsnt_sof_dlc_legacy_dispatch` (`#188`, `#189`, `#190`, `#154`, `#163`, `#165`, `#166`, `#170`) conectada a `sof_campaign_*`, `sof_economy_*`, `sof_court_*` y `sof_dlc_*`.
- [x] Enlazar de forma append-only `src/module_presentations.py`, `src/module_scripts.py` y `src/module_game_menus.py` (`camp_sof_dlc_ui_hub`).
- [x] Verificar que todos los `call_script` existen en `src/ID_scripts.py` con parámetros válidos y todas las mallas existen en `src/ID_meshes.py`.
- [x] Compilar con `python3 tools/build.py` (32 `.txt` sin errores) y validar con `python3 tools/verify_baseline_fixes.py`.
