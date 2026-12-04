# Propuesta: Estabilidad Base v2.3 y Reserva Maestra de Constantes (`baseline-stability-fixes`)

## Por qué

Con el pipeline de compilación Python 3 y paridad 100 % token a token ya cerrado en `dev` (`module-system-pipeline`), ya podemos editar `src/` de forma segura y reproducible. Sin embargo, antes de construir las mecánicas de *Sands of Faith V2* (Specs #3–#13), la auditoría directa del código descompilado en `src/` confirmó **dos riesgos estructurales** que debemos resolver en la base:

1. **Bugs críticos y crashes heredados de *Sands of Faith v2.3*:**
   - **Outposts:** `outpost_demolish` llama `(remove_party, ":var1")` sin validar `(gt, ":var1", 0)` (si el puesto no tiene patrulla, elimina `p_main_party` = `0` y rompe la partida), no descuenta los 500 denares ni limpia el señor (`slot 7`); además `outpost_enlist_patrol` sobreescribe el `slot 7` del puesto con `2` en vez de conservar a `trp_player` y omite `slot 300` en la patrulla; y `outpost_to_fort` tampoco valida `(gt, ":var1", 0)` al transferir la patrulla.
   - **Exploit económico de guarniciones y patrullas:** `prsnt_budget_report` solo cobra salarios a ciudades (`slot 0 == 3`) y castillos (`slot 0 == 2`), ignorando outposts (`slot 0 == 35`) y fuertes (`slot 0 == 53`), y sus patrullas no tienen `slot 300 == trp_player`, permitiendo mantener ejércitos enteros gratis.
   - **Fuertes:** `fort_inspect` ejecuta operaciones de escena/agente (`entry_point_get_position`, `spawn_horse`, `agent_set_*`) dentro de un menú antes de entrar a la escena; `setup_fort_scene` omite `(jump_to_scene, ":var1")`; y tanto `player_join_faction` como `player_leave_faction` solo recorren `p_town_1..p_salt_mine`, dejando `p_outpost_1`, `p_outpost_2` y `p_fort` huérfanos al cambiar de reino.
   - **Freelancer:** falta el diálogo en `lord_talk` para reincorporarse cuando `$freelancer_state == 3` (tras captura/escape del señor), y el menú `manage_outposts` permite construir puestos mientras el jugador está alistado (`$freelancer_state > 0`).
   - **Mando y UI base:** los bloques de *Auxiliary Player* en `module_mission_templates.py` (12 templates) resetean `(set_player_troop, "trp_player")` en lugar de `"$g_player_troop"`, rompiendo *Change Commander*; `prsnt_dplmc_policy_management` lee `slot 204` dos veces en vez de `slot 206` (Mercantilismo); y `tpe_noble_reaction_to_win` lee `slot 62` en vez de `slot 52` (`slot_lord_reputation_type`).
   - **Inicios rápidos:** los inicios `$jugador_rey = 1..7` no inicializan el escalafón social base (`slot 400 = 6`), lo que generaría incoherencias con la progresión acumulativa de V2.

2. **Compatibilidad de partidas guardadas entre V2 y el DLC:**
   - Warband referencia tropas, ítems, plantillas de partida y escenas por **índice posicional**. Si cada spec futura agrega registros ad-hoc al final de los archivos, las partidas guardadas se romperán entre versiones. Crear ahora `src/sof_constants.py` con el registro maestro de slots libres y reservar una sola vez los pools posicionales al final de `module_troops.py`, `module_items.py`, `module_party_templates.py` y `module_scenes.py` blinda la compatibilidad para todas las Specs #3–#13.

## Qué cambia

- **Nuevo módulo `src/sof_constants.py`:** define las constantes simbólicas del registro maestro de slots libres (`troop 400–499`, `party 600–699`, `faction 220–299`), constantes de escalafón social (`SOF_RANK_COMMONER = 1` .. `SOF_RANK_MONARCH = 6`), y rangos/marcadores de inicio y fin de los pools posicionales reservados.
- **Reserva única de pools posicionales al final de los módulos (append-only):**
  - `src/module_troops.py` (tras `trp_companions_discard`, índice `991`): 115 plantillas reservadas (Consejeros culturales `12`, Capitanes plebeyos `8`, Herederos `16`, Caballeros de Capítulo `12`, Némesis/Forajidos `24`, Agentes/*Fida'i* `16`, Guardia Juramentada `12` + cofres de *loadout* `3`, Orden Militar propia `12`).
  - `src/module_items.py` (al final, tras `itm_items_end` / respetando el cierre del catálogo): 42 plantillas reservadas (Armas/Armaduras de Linaje `16`, Grandes Reliquias `6`, Trofeos/Pendones `20`).
  - `src/module_party_templates.py` (tras `pt_entrench`, índice `75`): plantillas reservadas para `pt_relief_column`, flotillas corsarias/auxiliares, brulotes y caravanas del *Hajj* (`8` entradas).
  - `src/module_scenes.py` (tras `scn_town_22_arena_alternate`, índice `723`): plantillas reutilizables de escenas para puentes/vados, abordaje naval, playa anfibia, muralla con zapa, ciudadelas concéntricas, tienda nocturna *Fida'i* y rescate de aldea (`8` entradas).
- **Corrección de bugs críticos v2.3 en `src/`:**
  - `src/module_game_menus.py`: fixes de `outpost_demolish`, `outpost_enlist_patrol`, `outpost_to_fort`, `fort_inspect`, bloqueo de `manage_outposts` bajo Freelancer (`$freelancer_state > 0`).
  - `src/module_scripts.py`: fix de `setup_fort_scene`, inclusión de `p_outpost_1..2` y `p_fort` en `player_join_faction` / `player_leave_faction`, fix de `slot 52` en `tpe_noble_reaction_to_win`, inicialización del escalafón (`slot 400`) en `game_start` e inicios rápidos `$jugador_rey = 1..7`.
  - `src/module_presentations.py`: cobro de salarios de outposts/fuertes (50 %) y patrullas (100 %) en `prsnt_budget_report`; fix de `slot 206` en `prsnt_dplmc_policy_management`.
  - `src/module_dialogs.py`: diálogo de reincorporación a filas cuando `$freelancer_state == 3`.
  - `src/module_mission_templates.py`: reemplazo de `(set_player_troop, "trp_player")` por `(set_player_troop, "$g_player_troop")` en los bloques de *Auxiliary Player* (y resguardo cuando `$g_player_troop <= 0`).
- **Compilación y verificación:** compilación limpia con `tools/build.py --out module`, validación automatizada de integridad posicional/constantes y prueba de arranque en Warband (`tools/sync.sh` + `rgl_log.txt`).

## Fuera de alcance

- Fixes de combate táctico (*spear bracing*, `Papas_Community_Animations.brf`, `shield_bash`, oleadas de refuerzo atacante/defensor, remapeo cultural de IA y triggers de batalla): pertenecen a **Spec #3 (`tactical-battles-and-epic-war`)**.
- Nueva jugabilidad de rangos, economía de aldeas, corte o UI renovada: pertenecen a **Specs #5–#13**.
- Edición de archivos binarios `.brf`, texturas o escenas 3D en OpenBRF.

## Capacidades

### Nuevas capacidades
- `baseline-stability-fixes`: Estabilidad base de outposts, fuertes, salarios, Freelancer, mando, UI de políticas/torneos, inicialización de rangos y reserva maestra de constantes/pools posicionales (`src/sof_constants.py`).

### Capacidades modificadas
- Ninguna (mantiene intacto el contrato de compilación definido en `module-system-pipeline`).

## Impacto

- **Archivos nuevos:** `src/sof_constants.py`, pruebas/verificador de integridad en `tools/verify_baseline_fixes.py`.
- **Archivos modificados en `src/`:** `module_troops.py`, `module_items.py`, `module_party_templates.py`, `module_scenes.py`, `module_game_menus.py`, `module_scripts.py`, `module_presentations.py`, `module_dialogs.py`, `module_mission_templates.py`.
- **Salida compilada (`module/`):** se recompila desde `src/` mediante `python3 tools/build.py --out module` preservando todos los IDs existentes `0..N-1` sin desplazar ningún índice base de v2.3.
