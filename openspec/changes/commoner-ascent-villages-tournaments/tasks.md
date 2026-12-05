# Tareas: `commoner-ascent-villages-tournaments` (Spec #6)

- [x] 1. Crear artefactos OpenSpec (`proposal.md`, `specs/`, `design.md`, `tasks.md`) con mapeo declarado a Pantalla 3 (pestañas Resumen y Aldeas/Feudos).
- [x] 2. Añadir constantes y slots exclusivos de Spec #6 en `src/sof_constants.py` (`troop 400–409`, `troop 485–499`, `party 615–634`).
- [x] 3. Implementar `src/sof_villages.py` con escalafón social acumulativo `1..6`, *fief de bourse*/*iqta*, torneos anti-grindeo con títulos menores, confianza de comandante y agravios morales.
- [x] 4. Implementar en `src/sof_villages.py` gestión rentable de aldeas (6 mejoras medievales, política fiscal, milicia local, convivencia, refugiados, pausa post-saqueo y beneficio neto `500–1300d/sem`).
- [x] 5. Implementar en `src/sof_villages.py` tablones de contratos (gremios, forajidos, escoltas de peregrinos/*Hajj* con `pt_sof_pool_hajj_caravan`, caravanas, mercenarios, rescates, expediciones/reliquias, fronteras, Órdenes/Cofradías, prisioneros de guerra, convoyes y arcos de crisis), hitos, epítetos, legados, *Scriptorium* y maestros.
- [x] 6. Implementar triggers escalonados (`24h`/`168h`), menús mínimos de prueba (`mnu_camp`, `mnu_village`) y diálogos mínimos en `src/sof_villages.py`.
- [x] 7. Conectar ganchos mínimos en `src/module_scripts.py`, `src/module_simple_triggers.py`, `src/module_triggers.py`, `src/module_game_menus.py` y `src/module_dialogs.py` sin tocar `src/module_presentations.py`.
- [x] 8. Compilar con `python3 tools/build.py` (32 `.txt` sin errores) y validar con `python3 tools/verify_baseline_fixes.py --baseline-ref main`.
