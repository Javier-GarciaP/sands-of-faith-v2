# Tareas: `tactical-battles-and-epic-war` (Spec #3)

- [x] 1. Crear OpenSpec (`proposal.md`, `spec.md`, `design.md`, `tasks.md`) con mapeo a Pantallas 1, 2 y 5 de `docs/ui-rules-v2.md`.
- [x] 2. Añadir constantes y slots exclusivos de Spec #3 (`troop 448–454`, `party 607–614`, `party 693–699`) en `src/sof_constants.py`.
- [x] 3. Reparar combate base: activar `Papas_Community_Animations.brf` en `module/module.ini`, corregir `order_sp_brace_begin_end` (Astas + `fixed_point 100`), desconflictar `$key_special_3` (`shield_bash`), igualar oleadas atacante/defensor en `lead_charge` y remapear IA cultural para las 6 facciones de SoF.
- [x] 4. Implementar `src/sof_battles.py` con toda la lógica de formaciones (*La Boîte*, *Muro de Lanzas*, *Karr wa-Farr*, lluvia de flechas a `0.2s`), retirada (retaguardia `< 800cm`, soltar bagaje, refugio en fortaleza `<= 8`), columnas de socorro en vivo (`pt_sof_pool_relief_column` + `snd_vhorn_f`), parlamento y duelo (`mt_duel_with_lord`), clima/terreno (*khamsin*, calor, noche, *wadis*, vados), suministros de agua/forraje, doctrinas, estandartes, fatiga/relevo, Némesis (`trp_sof_pool_nemesis_*`), veteranos, guías beduinos/turcopolos, fervor, *Scouting* y crónica militar.
- [x] 5. Exponer API pública limpia `script_sof_battles_get_*` y `script_sof_battles_do_*` (retornos en `reg0..reg10` y `s0..s10`) para Spec #10.
- [x] 6. Enlazar `src/sof_battles.py` en `module_scripts.py`, `module_mission_templates.py`, `module_simple_triggers.py`, `module_triggers.py`, `module_game_menus.py` y `module_dialogs.py` sin tocar `src/module_presentations.py`.
- [x] 7. Verificar compilación con `python3 tools/build.py` (32 `.txt`) y validación con `python3 tools/verify_baseline_fixes.py --baseline-ref main`.
