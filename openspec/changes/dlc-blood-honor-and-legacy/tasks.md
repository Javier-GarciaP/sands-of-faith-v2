# Tareas: Spec #12 (`dlc-blood-honor-and-legacy`)

- [ ] 1. Crear especificación OpenSpec completa en `openspec/changes/dlc-blood-honor-and-legacy/` (`.openspec.yaml`, `proposal.md`, `specs/dlc-blood-honor-and-legacy/spec.md`, `design.md`, `tasks.md`).
- [ ] 2. Declarar slots y constantes simbólicas del DLC en `src/sof_constants.py` respetando estrictamente `troop 477–484` y `faction 269–279` (`slot_sof_faction_*`).
- [ ] 3. Implementar `src/sof_dlc.py` con las 20 mecánicas `#151–#170`, APIs `script_sof_dlc_get_*` y `script_sof_dlc_do_*`, triggers escalonados (`24h` / `168h`), menús temporales en `mnu_camp` y diálogos de prueba.
- [ ] 4. Enlazar `src/sof_dlc.py` en `module_scripts.py`, `module_triggers.py`, `module_simple_triggers.py`, `module_game_menus.py` y `module_dialogs.py` sin tocar `module_presentations.py`.
- [ ] 5. Compilar y verificar con `python3 tools/build.py`, `python3 tools/verify_baseline_fixes.py`, `python3 tools/build.py --out module --seed-from build` y `python3 tools/verify_baseline_fixes.py --build-dir module`.
- [ ] 6. Actualizar `docs/progress-and-ui-backlog.md` marcando Spec #12 como completada y documentando sus APIs en el backlog de Spec #10/#13.
