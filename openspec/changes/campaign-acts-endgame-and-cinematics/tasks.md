# Tareas: `campaign-acts-endgame-and-cinematics` (Spec #11)

- [x] 1. Crear artefactos OpenSpec en `openspec/changes/campaign-acts-endgame-and-cinematics/` (`.openspec.yaml`, `proposal.md`, `specs/`, `design.md`, `tasks.md`).
- [x] 2. Declarar slots exclusivos `faction 286..299` (`slot_sof_faction_*`) y constantes simbólicas de Spec #11 en `src/sof_constants.py`.
- [x] 3. Implementar `src/sof_campaign.py` con las 20 APIs (`script_sof_campaign_get_*` y `script_sof_campaign_do_*`), triggers escalonados (`24h`/`168h`), menú temporal de campamento y diálogo de rumores en tabernas.
- [x] 4. Enlazar `src/sof_campaign.py` en `src/module_scripts.py`, `src/module_simple_triggers.py`, `src/module_triggers.py`, `src/module_game_menus.py` y `src/module_dialogs.py` sin tocar `src/module_presentations.py`.
- [x] 5. Actualizar `docs/progress-and-ui-backlog.md` marcando Spec #11 como hecha e inventariando sus APIs en Pantalla 2 y Pantalla 5 (pestaña `Victoria`).
- [x] 6. Compilar y verificar con `python3 tools/build.py`, `python3 tools/verify_baseline_fixes.py`, `python3 tools/build.py --out module --seed-from build` y `python3 tools/verify_baseline_fixes.py --build-dir module`.
