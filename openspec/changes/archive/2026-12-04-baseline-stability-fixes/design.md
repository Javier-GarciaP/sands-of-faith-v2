# Diseño Técnico: `baseline-stability-fixes` (Spec #2)

## Contexto

La Spec #1 (`module-system-pipeline`) dejó operativo el flujo `src/ -> tools/build.py -> module/`, con 100 % de paridad token a token frente a *Sands of Faith v2.3*. Esta Spec #2 es la primera modificación controlada de `src/` y cumple dos objetivos fundacionales:

1. **Establecer la capa de constantes y pools posicionales** (`src/sof_constants.py` + registros append-only al final de tropas, ítems, plantillas de partida y escenas) para que las Specs #3–#13 (incluido el DLC) nunca desplacen IDs ni rompan partidas guardadas.
2. **Corregir los bugs críticos de estabilidad, economía y flujo base de v2.3** verificados directamente en `src/`.

## Metas y No-Metas

### Metas
- Crear `src/sof_constants.py` con el registro completo de slots libres (`troop 400–499`, `party 600–699`, `faction 220–299`) y constantes de rangos (`1..6`).
- Reservar una sola vez los pools posicionales al final de `module_troops.py`, `module_items.py`, `module_party_templates.py` y `module_scenes.py` manteniendo intactos los índices base (`0..N-1`).
- Corregir todos los bugs críticos v2.3 de outposts, fuertes, salarios, *Freelancer*, *Auxiliary Player / Change Commander*, `dplmc_policy_management`, `tpe_noble_reaction_to_win` e inicialización de rangos en `$jugador_rey = 1..7`.
- Proveer un script de verificación automatizada (`tools/verify_baseline_fixes.py`) que valide: cero colisiones de slots, preservación exacta de los índices base de v2.3, existencia de los pools y compilación limpia con `tools/build.py`.

### No-Metas
- No tocar combate táctico (*spear bracing*, `shield_bash`, oleadas, triggers de combate): corresponde a Spec #3.
- No introducir menús ni UI nueva de V2: corresponde a Specs #5–#13.
- No modificar archivos `.brf`, texturas ni escenas 3D binarias.

## Decisiones de Diseño

### 1. Módulo dedicado `src/sof_constants.py`
En lugar de mezclar las nuevas constantes dentro del `src/module_constants.py` descompilado (más de 1.000 líneas con nombres legacy de Diplomacy/PBOD/TPE), se crea `src/sof_constants.py` y se importa desde `src/module_constants.py` (`from sof_constants import *`) o directamente donde se necesite.
- **Ventaja:** mantiene el diff mínimo, legible y fácil de auditar en un solo archivo fuente.
- **Rangos bloqueados:**
  - `troop` slots `400–499` (máximo base verificado: `373`).
  - `party` slots `600–699` (máximo base verificado: `500`; `555–557`, `900`, `996–999` ya usados por el mod base).
  - `faction` slots `220–299` (máximo base verificado: `206`).

### 2. Pools posicionales append-only (compatibilidad de *saves*)
En Warband, `item_kinds1.txt` tiene `itm_items_end` como último ítem (`1351`), y varios bucles del juego usan `try_for_range, ":item", 0, "itm_items_end"` para mercados, inventario de tiendas y *cheat menu*.
- **Decisión clave para `module_items.py`:** añadir los `42` ítems reservados **después de `itm_items_end`** (índices `1352..1393`) con flag `0` (sin `itp_merchandise`). Así:
  1. No se desplaza el índice de `itm_items_end` (`1351`) ni de ningún ítem v2.3 (`0..1351`).
  2. Ningún bucle base `0..itm_items_end` los mete por accidente en tiendas o botines aleatorios.
  3. Las futuras specs pueden referenciarlos por ID (`itm_sof_pool_lineage_01`, etc.) o por rango `("itm_sof_pool_items_begin", "itm_sof_pool_items_end")`.
- **Para `module_troops.py`:** añadir las `115` plantillas **después de `trp_companions_discard`** (`991`), empezando en el índice `992` con IDs `sof_pool_*` y facción `fac_commoners` / `tf_hero` donde corresponda (consejeros, capitanes, herederos, caballeros de Capítulo, némesis, agentes, cofres de *loadout*) o tropas regulares reservadas (Guardia Juramentada, Orden Militar propia).
- **Para `module_party_templates.py`:** añadir `8` plantillas **después de `pt_entrench`** (`75`): `pt_sof_relief_column`, `pt_sof_corsair_fleet`, `pt_sof_aux_fleet`, `pt_sof_fire_ship`, `pt_sof_hajj_caravan`, y 3 reservas `pt_sof_pool_01..03`.
- **Para `module_scenes.py`:** añadir `8` escenas reutilizables **después de `scn_town_22_arena_alternate`** (`723`) reutilizando terreno/mallas válidas del juego base como marcador seguro (`scn_sof_bridge_ford`, `scn_sof_naval_boarding`, `scn_sof_amphibious_beach`, `scn_sof_siege_breach`, `scn_sof_concentric_citadel`, `scn_sof_fidai_tent`, `scn_sof_village_rescue`, `scn_sof_pool_scene_01`).

### 3. Correcciones puntuales por archivo en `src/`

| Área | Archivo y ubicación | Causa raíz verificada | Corrección mínima |
| :--- | :--- | :--- | :--- |
| **Demolición de outpost** | `src/module_game_menus.py` (`outpost_demolish`, ~L22288) | No cobra 500d; llama `party_is_active(0)` + `remove_party(0)` si `slot 20 == 0`; deja `slot 7` sucio y sin `leave_encounter`. | Añadir `(troop_remove_gold, "trp_player", 500)`, `(party_set_slot, "$g_encountered_party", 7, -1)`, envolver eliminación de patrulla en `(try_begin), (gt, ":var1", 0), (party_is_active, ":var1"), (remove_party, ":var1"), (end_try)`, y llamar `(leave_encounter)` antes de `(change_screen_return)`. |
| **Patrulla de outpost** | `src/module_game_menus.py` (`outpost_enlist_patrol`, ~L22239) | Sobreescribe `slot 7` del puesto con `2`; omite `slot 300` y `slot 5` en la patrulla. | Eliminar `(party_set_slot, "$g_encountered_party", 7, 2)`; añadir `(party_set_slot, ":var1", 300, "trp_player")` y `(party_set_slot, ":var1", 5, "$g_encountered_party")`. |
| **Mejora outpost -> fuerte** | `src/module_game_menus.py` (`outpost_to_fort`, ~L22206) | Llama `(party_is_active, ":var1")` sin `(gt, ":var1", 0)` y reasigna IA de `p_main_party` si no hay patrulla. | Envolver transferencia de patrulla en `(try_begin), (gt, ":var1", 0), (party_is_active, ":var1"), ... (end_try)`. |
| **Salarios de outpost/fuerte** | `src/module_presentations.py` (`budget_report`, ~L10539 y ~L10947) | Solo cuenta `slot 0 == 3` (ciudad) o `2` (castillo); omite `35` (outpost) y `53` (fuerte). | En ambos bloques (conteo de líneas y cobro al 50 %), añadir `this_or_next|party_slot_eq, ":var9", 0, 35` y `this_or_next|party_slot_eq, ":var9", 0, 53` junto a `party_slot_eq, ":var9", 7, "trp_player"` y `(neg|party_slot_eq, ":var9", 19, 0)`. |
| **Inspección de fuerte** | `src/module_game_menus.py` (`fort_inspect`, ~L22422) y `src/module_scripts.py` (`setup_fort_scene`, ~L61969) | `fort_inspect` ejecuta `entry_point_get_position`, `spawn_horse` y `agent_set_*` fuera de escena; `setup_fort_scene` omite `jump_to_scene`. | Eliminar las 9 líneas de ops de escena/agente en `fort_inspect` (ese caballo decorativo no puede generarse antes del `jump_to_scene`); añadir `(jump_to_scene, ":var1")` al final de `setup_fort_scene`. |
| **Facción de outposts/fuertes** | `src/module_scripts.py` (`player_join_faction` ~L27767, `player_leave_faction` ~L27889) | Los bucles solo cubren `p_town_1..p_salt_mine`; `p_outpost_1`, `p_outpost_2` y `p_fort` están después. | Añadir un bloque pequeño para las 3 partidas (`p_outpost_1`, `p_outpost_2`, `p_fort`) cuando `slot 19 >= 1` y `slot 7 == "trp_player"`, actualizando su facción (y su patrulla `slot 20` si `> 0` y activa) de forma coherente al unirse o dejar un reino. |
| **Freelancer** | `src/module_dialogs.py` (~L28502) y `src/module_game_menus.py` (`build_outpost`, ~L22093) | `lord_talk` solo permite volver con `$freelancer_state == 2`, dejando colgado el estado `3` (tras captura); `build_outpost` no comprueba `$freelancer_state`. | En `lord_talk` cambiar `(eq, "$freelancer_state", 2)` por `(this_or_next|eq, "$freelancer_state", 2), (eq, "$freelancer_state", 3)`; en `build_outpost` añadir condición `(eq, "$freelancer_state", 0)`. |
| **Auxiliary Player vs Change Commander** | `src/module_mission_templates.py` (12 bloques con `auxilary_player_active`) | Llama `(set_player_troop, "trp_player")` en vez de respetar `"$g_player_troop"`. | Sustituir los resets fijos por un guard seguro: si `(gt, "$g_player_troop", 0)` usar `(set_player_troop, "$g_player_troop")`, si no `"trp_player"`. |
| **Políticas y TPE** | `src/module_presentations.py` (~L15499) y `src/module_scripts.py` (~L80215) | `dplmc_policy_management` lee `204` dos veces en vez de `206`; `tpe_noble_reaction_to_win` lee `62` en vez de `52`. | Cambiar `204` -> `206` en L15499 y `62` -> `52` en L80215. |
| **Escalafón en inicios rápidos** | `src/module_scripts.py` (`game_start` / inicialización `$jugador_rey` ~L27977 y ~L62814) | No se asigna `slot_sof_player_rank` (`400`). | Inicializar `(troop_set_slot, "trp_player", slot_sof_player_rank, SOF_RANK_COMMONER)` en nueva partida y elevar a `SOF_RANK_MONARCH` (`6`) cuando `$jugador_rey > 0`. |

## Riesgos y Mitigaciones

- **Riesgo 1: `tools/verify_roundtrip.py` fallará a propósito tras modificar `src/`** porque `module/` aún contiene la línea base v2.3 sin fixes ni pools.
  - *Mitigación:* `verify_roundtrip.py` era el validador de paridad de Spec #1 (v2.3 limpia). A partir de Spec #2, compilamos a `build/`, ejecutamos `tools/verify_baseline_fixes.py` (que verifica que los índices base `0..N-1` siguen siendo 100 % idénticos en ID/posición respecto a la línea base y que todas las constantes/pools son válidos), y solo entonces compilamos a `module/` con `python3 tools/build.py --out module` y probamos en Warband vía `tools/sync.sh`.
- **Riesgo 2: `variables.txt` y `quick_strings.txt` con nuevas cadenas/variables.**
  - *Mitigación:* `tools/build.py` ya siembra `variables.txt` y `quick_strings.txt` desde `module/` antes de compilar para que los índices existentes nunca se muevan y las entradas nuevas solo se añadan al final.
- **Riesgo 3: `mt_fort_visit` y escenas de fuerte en juego.**
  - *Mitigación:* probar en Warband (`cheat_mode = 1`) la construcción de outpost, alistamiento de patrulla, revisión de `prsnt_budget_report`, mejora a fuerte, `fort_inspect` y demolición de outpost revisando `rgl_log.txt`.
