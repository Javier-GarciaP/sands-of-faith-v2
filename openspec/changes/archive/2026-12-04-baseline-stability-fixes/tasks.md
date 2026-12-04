# Tareas: `baseline-stability-fixes` (Spec #2)

## 1. Registro maestro de constantes y pools posicionales

- [x] 1.1 Crear `src/sof_constants.py` con el registro completo de slots libres (`troop 400–499`, `party 600–699`, `faction 220–299`), constantes de escalafón social (`SOF_RANK_COMMONER = 1` .. `SOF_RANK_MONARCH = 6`) y delimitadores de pools posicionales; importarlo desde `src/module_constants.py`.
- [x] 1.2 Reservar al final de `src/module_troops.py` (tras `trp_companions_discard`, índice `991`) las `115` plantillas del pool `sof_pool_*` (consejeros `12`, capitanes `8`, herederos `16`, caballeros de Capítulo `12`, némesis `24`, agentes/*Fida'i* `16`, Guardia Juramentada `12` + cofres *loadout* `3`, Orden Militar propia `12`).
- [x] 1.3 Reservar al final de `src/module_items.py` (tras `itm_items_end`, índice `1351`, sin `itp_merchandise`) las `42` plantillas del pool `sof_pool_*` (armas/armaduras de linaje `16`, Grandes Reliquias `6`, trofeos/pendones `20`).
- [x] 1.4 Reservar al final de `src/module_party_templates.py` (tras `pt_entrench`, índice `75`) las `8` plantillas de partida (`pt_sof_relief_column`, flotillas corsaria/auxiliar, brulotes, caravana del *Hajj* y 3 reservas) y al final de `src/module_scenes.py` (tras `scn_town_22_arena_alternate`, índice `723`) las `8` escenas reutilizables.

## 2. Fixes críticos de Outposts, Fuertes y Salarios

- [x] 2.1 Corregir `outpost_demolish`, `outpost_enlist_patrol` y `outpost_to_fort` en `src/module_game_menus.py` (cobrar 500d, limpiar `slot 7`, guardar `(gt, ":var1", 0)` antes de `party_is_active`/`remove_party`, llamar `leave_encounter`, no pisar `slot 7` con `2`, asignar `slot 300 = trp_player` y `slot 5` a la patrulla).
- [x] 2.2 Actualizar `prsnt_budget_report` en `src/module_presentations.py` (ambos bucles: conteo de filas y cálculo de salarios) para cobrar el 50 % semanal a guarniciones de outposts (`slot 0 == 35`) y fuertes (`slot 0 == 53`) activos del jugador, manteniendo el 100 % para sus patrullas (`slot 300 == trp_player`).
- [x] 2.3 Corregir `fort_inspect` en `src/module_game_menus.py` (eliminar ops de escena/agente fuera de misión) y `setup_fort_scene` en `src/module_scripts.py` (añadir `(jump_to_scene, ":var1")`).
- [x] 2.4 Actualizar `player_join_faction` y `player_leave_faction` en `src/module_scripts.py` para sincronizar la facción de `p_outpost_1`, `p_outpost_2` y `p_fort` activos (y sus patrullas asociadas cuando `slot 20 > 0`).

## 3. Fixes de Freelancer, Mando, UI base e Inicios Rápidos

- [x] 3.1 Añadir soporte a `$freelancer_state == 3` en el diálogo de retorno en `src/module_dialogs.py` (`lord_talk`) y restringir `build_outpost` en `src/module_game_menus.py` a `(eq, "$freelancer_state", 0)`.
- [x] 3.2 Corregir los 12 bloques de *Auxiliary Player* en `src/module_mission_templates.py` para restaurar `"$g_player_troop"` (con respaldo `"trp_player"` si `<= 0`) en lugar de pisar siempre con `"trp_player"`.
- [x] 3.3 Corregir `prsnt_dplmc_policy_management` en `src/module_presentations.py` (`slot 204` -> `slot 206` para Mercantilismo) y `tpe_noble_reaction_to_win` en `src/module_scripts.py` (`slot 62` -> `slot 52`).
- [x] 3.4 Inicializar `slot_sof_player_rank` (`troop` slot `400`) en `src/module_scripts.py`: `SOF_RANK_COMMONER` (`1`) por defecto y `SOF_RANK_MONARCH` (`6`) para los inicios rápidos `$jugador_rey = 1..7`.

## 4. Verificación automatizada, compilación y prueba en juego

- [x] 4.1 Crear `tools/verify_baseline_fixes.py` para comprobar automáticamente: (a) cero colisiones y rangos válidos en `src/sof_constants.py`, (b) preservación 100 % exacta de los índices base `0..N-1` en `troops.txt`, `item_kinds1.txt`, `party_templates.txt` y `scenes.txt` compilados en `build/`, y (c) presencia exacta de los pools reservados.
- [x] 4.2 Ejecutar `python3 tools/build.py` y `python3 tools/verify_baseline_fixes.py`; al pasar al 100 %, compilar a `module/` con `python3 tools/build.py --out module`.
- [x] 4.3 Sincronizar al juego con `tools/sync.sh`, verificar arranque limpio en Warband (`rgl_log.txt` sin errores nuevos) y probar en partida (`cheat_mode = 1`) demolición de outpost, `budget_report`, `fort_inspect` y `dplmc_policy_management`.
