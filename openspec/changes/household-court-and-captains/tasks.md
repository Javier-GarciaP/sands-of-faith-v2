# Tareas: Casa, Corte Cultural, Guarniciones, Compañeros y Capitanes (Specs #7 y #8)

- [ ] 1. Crear artefactos OpenSpec en `openspec/changes/household-court-and-captains/`.
- [ ] 2. Declarar constantes y slots exclusivos (`troop 410–424`, `faction 235–249`) en `src/sof_constants.py`.
- [ ] 3. Implementar `src/sof_court.py` (Spec #7: Ayudante de Campamento, Corte cultural Cruzada/Islámica con pool `trp_sof_pool_advisor_01..12`, poderes únicos por cargo, consejero proactivo paz/guerra, reclutadores, guarniciones/patrullas con topes sanos y mantenimiento real, audiencias *Cour des Bourgeois*/*Mazalim*, convivencia cultural y refugiados).
- [ ] 4. Implementar en `src/sof_court.py` la lógica de Spec #8 (lealtad gradual de compañeros por favores/confianza/respeto/vínculo, capitanes plebeyos con `trp_sof_pool_captain_01..08`, rol táctico, reparto de botín, guardia `party_id > 0` y ascenso a Barón/Comendador).
- [ ] 5. Exponer APIs limpias `script_sof_court_get_*` y `script_sof_court_do_*`, triggers escalonados (`24h`/`168h`), menús mínimos de prueba y diálogos de compañeros.
- [ ] 6. Enlazar `SOF_COURT_*` en `module_scripts.py`, `module_simple_triggers.py`, `module_triggers.py`, `module_game_menus.py` y `module_dialogs.py` (incluyendo corrección de bugs en `member_fief_grant` y sin tocar `module_presentations.py`).
- [ ] 7. Actualizar `docs/progress-and-ui-backlog.md` con el inventario de APIs de Specs #7 y #8.
- [ ] 8. Ejecutar `python3 tools/build.py` y `python3 tools/verify_baseline_fixes.py` y verificar cero errores y cero cambios en `src/module_presentations.py`.
