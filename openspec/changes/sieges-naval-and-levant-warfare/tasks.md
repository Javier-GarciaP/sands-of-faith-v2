# Tareas: `sieges-naval-and-levant-warfare` (Spec #4)

- [x] 1.1 Crear rama `feature/sieges-naval-and-levant-warfare` desde `dev` y redactar artefactos OpenSpec (`proposal.md`, `specs/`, `design.md`, `tasks.md`).
- [x] 2.1 Añadir constantes simbólicas y slots exclusivos `party 655–689` en `src/sof_constants.py` con prefijos `slot_sof_siege_`, `slot_sof_naval_` y `slot_sof_port_`.
- [x] 3.1 Implementar en `src/sof_sieges.py` las mecánicas de asedios avanzados (`#51–#60`), incluyendo `scn_sof_pool_siege_breach` y `scn_sof_pool_concentric_citadel` acotada a Jerusalén (`p_town_6`), Krak des Chevaliers (`p_castle_11`) y Kerak (`p_castle_23`).
- [x] 3.2 Implementar en `src/sof_sieges.py` la guerra naval, costera y anfibia (`#61–#67`), incluyendo `scn_sof_pool_naval_boarding`, `scn_sof_pool_amphibious_beach`, `pt_sof_pool_aux_fleet` y `pt_sof_pool_corsair_fleet`.
- [x] 3.3 Implementar en `src/sof_sieges.py` el campamento vivo (`#73–#76`: empalizadas, herrería móvil, caza limpia y atalayas) y los triggers escalonados (`6h`/`24h`).
- [x] 3.4 Añadir menús temporales mínimos de prueba (`SOF_SIEGES_MENUS`) y diálogos mínimos (`SOF_SIEGES_DIALOGS`) sin tocar `src/module_presentations.py`.
- [x] 4.1 Enlazar `sof_sieges` en 1 línea en `module_scripts.py`, `module_simple_triggers.py`, `module_triggers.py`, `module_game_menus.py` y `module_dialogs.py`, añadir ganchos mínimos en `game_start`, `mnu_camp`, `mnu_castle_besiege` y `mnu_town`, y actualizar `docs/progress-and-ui-backlog.md`.
- [x] 5.1 Verificar compilación limpia (`python3 tools/build.py`) e integridad de slots/pools (`python3 tools/verify_baseline_fixes.py`), confirmando 0 cambios en `src/module_presentations.py`.
