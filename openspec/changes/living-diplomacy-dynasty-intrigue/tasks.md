# Tareas: `living-diplomacy-dynasty-intrigue` (Spec #9)

- [x] 1. Crear los artefactos OpenSpec en `openspec/changes/living-diplomacy-dynasty-intrigue/` (`.openspec.yaml`, `proposal.md`, `specs/living-diplomacy-dynasty-intrigue/spec.md`, `design.md`, `tasks.md`).
- [x] 2. Añadir slots exclusivos (`troop 435..439`, `faction 229..234`, `faction 253..264`) y constantes simbólicas de Spec #9 en `src/sof_constants.py`.
- [x] 3. Implementar `src/sof_diplomacy.py` con diplomacia viva (*hudna*, fatiga, alianzas, embargos/contrabando, *Sulh*, *Waqf*, regalos, clero/*Ulemas*, *Aman*, asilo, embajadas externas, Órdenes vs. Comunas y eventos del Levante).
- [x] 4. Implementar en `src/sof_diplomacy.py` la asimetría Dinastía (`trp_sof_pool_heir_01..16`, envejecimiento, tutoría, bodas) vs. Capítulos de Órdenes Militares (`trp_sof_pool_chapter_knight_01..12`, elecciones y votos en `fac_kingdom_4`/`fac_kingdom_5`).
- [x] 5. Implementar en `src/sof_diplomacy.py` la red de intriga y espionaje (`trp_sof_pool_agent_01..16`, intel económica/militar, contrainteligencia, sabotaje, secuestros/rescates con cooldown 30–60d, traiciones con inmunidad y Masyaf / *Hashashin*).
- [x] 6. Enlazar `SOF_DIPLOMACY_*` en 1 línea en `src/module_scripts.py`, `src/module_simple_triggers.py`, `src/module_triggers.py`, `src/module_game_menus.py` y `src/module_dialogs.py` (sin tocar `src/module_presentations.py`).
- [x] 7. Actualizar `docs/progress-and-ui-backlog.md` con el inventario de scripts API de Spec #9 para Pantalla 5.
- [x] 8. Verificar compilación completa con `python3 tools/build.py` (32 `.txt` sin errores) y `python3 tools/verify_baseline_fixes.py` (OK).
