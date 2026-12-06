# Tareas: `ui-and-visual-overhaul` (Spec #10)

- [x] 1. Crear especificación OpenSpec completa en `openspec/changes/ui-and-visual-overhaul/`.
- [x] 2. Implementar helper reutilizable `src/sof_ui_kit.py` con generadores Warband (`1000x750`, paleta oscura pulida, mallas verificadas).
- [x] 3. Implementar `src/sof_ui.py` con las 5 Pantallas Maestras (`prsnt_sof_battle_hud`, `prsnt_sof_tactical_wheel`, `prsnt_sof_campaign_hud`, `prsnt_sof_house_court`, `prsnt_sof_economy_bank`, `prsnt_sof_diplomacy_nemesis`), `SOF_UI_SCRIPTS`, `SOF_UI_MISSION_TRIGGERS` y `SOF_UI_MENUS`.
- [x] 4. Enlazar de forma APPEND-ONLY en `src/module_presentations.py`, `src/module_scripts.py`, `src/module_mission_templates.py` (`lead_charge`) y `src/module_game_menus.py` (`mnu_camp`).
- [x] 5. Verificar que todos los `call_script` existan en `src/ID_scripts.py` con el número exacto de parámetros y que todas las mallas existan en `src/ID_meshes.py`.
- [x] 6. Compilar con `python3 tools/build.py` (32 `.txt` sin errores) y validar con `python3 tools/verify_baseline_fixes.py`.
