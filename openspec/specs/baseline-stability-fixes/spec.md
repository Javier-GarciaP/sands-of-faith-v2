# baseline-stability-fixes Specification

## Purpose

Garantiza la estabilidad base de *Sands of Faith V2* corrigiendo los bugs críticos y crashes heredados de *Sands of Faith v2.3* (outposts, fuertes, salarios, *Freelancer*, *Auxiliary Player / Change Commander*, políticas domésticas, torneos TPE e inicios rápidos) y estableciendo el registro maestro de constantes/slots (`src/sof_constants.py`) junto con los pools posicionales append-only que protegen las partidas guardadas entre V2 y el DLC.

## Requirements

### Requirement: Registro maestro de constantes y slots libres (`src/sof_constants.py`)
El sistema MUST proveer un módulo central `src/sof_constants.py` importable por los archivos de `src/` que defina sin colisiones los rangos de slots reservados para *Sands of Faith V2* y su DLC (`troop 400–499`, `party 600–699`, `faction 220–299`), las constantes de escalafón social (`SOF_RANK_COMMONER = 1` hasta `SOF_RANK_MONARCH = 6`), y los rangos/delimitadores de los pools posicionales reservados.

#### Scenario: Importación y ausencia de colisiones de slots
- **WHEN** `tools/build.py` compila `src/` e importa `sof_constants`
- **THEN** todas las constantes de slots están estrictamente dentro de sus rangos asignados (`troop`: `400..499`, `party`: `600..699`, `faction`: `220..299`), sin valores duplicados dentro del mismo dominio y sin solaparse con los slots base de v2.3 (`troop <= 373`, `party <= 500`, `faction <= 206`).

### Requirement: Reserva única y append-only de pools posicionales
Los pools posicionales para futuras mecánicas V2 y del DLC MUST añadirse estrictamente al final de `module_troops.py`, `module_items.py`, `module_party_templates.py` y `module_scenes.py` sin reordenar, eliminar ni desplazar ningún registro base de v2.3.

#### Scenario: Preservación de índices base de v2.3
- **WHEN** se compila `src/` con `python3 tools/build.py`
- **THEN** los primeros `992` registros de `troops.txt` (`0..991`), `1352` registros de `item_kinds1.txt` (`0..1351`), `76` registros de `party_templates.txt` (`0..75`) y `724` registros de `scenes.txt` (`0..723`) conservan exactamente los mismos IDs y posiciones que la línea base v2.3.

#### Scenario: Existencia de pools reservados al final
- **WHEN** se inspeccionan los archivos compilados tras `tools/build.py`
- **THEN** existen al final los pools reservados con IDs estables y prefijo `sof_pool_`: `115` tropas reservadas, `42` ítems reservados, `8` plantillas de partida reservadas y `8` escenas reservadas.

### Requirement: Seguridad en demolición, mejora y patrullas de Outposts
Las acciones de `mnu_outpost` (`outpost_demolish`, `outpost_to_fort`, `outpost_enlist_patrol`) MUST validar que toda referencia a patrulla sea una partida válida (`> 0`) antes de consultar o eliminar la partida, descontar correctamente el costo de demolición y preservar al propietario del puesto.

#### Scenario: Demolición de outpost sin patrulla activa
- **WHEN** el jugador ejecuta `outpost_demolish` con al menos `500` denares y `slot 20 == 0` (sin patrulla)
- **THEN** se descuentan `500` denares a `trp_player`, se desactiva el puesto, se limpian `slot 19 = 0`, `slot 20 = 0` y `slot 7 = -1`, NO se llama `remove_party(0)` (`p_main_party` permanece intacta), y el menú cierra limpiamente con `leave_encounter` y `change_screen_return`.

#### Scenario: Demolición de outpost con patrulla activa
- **WHEN** el jugador ejecuta `outpost_demolish` con al menos `500` denares y `slot 20 > 0` apuntando a una patrulla activa
- **THEN** se valida `(gt, ":var1", 0)` y `(party_is_active, ":var1")`, se elimina únicamente la patrulla y se completa la demolición descontando `500` denares.

#### Scenario: Alistamiento de patrulla de outpost sin corromper propietario
- **WHEN** el jugador ejecuta `outpost_enlist_patrol`
- **THEN** el puesto mantiene `slot 7 = "trp_player"` (NO se sobreescribe con `2`), y la patrulla creada recibe `slot 0 = 7` (`spt_patrol`), `slot 5 = "$g_encountered_party"` (centro origen) y `slot 300 = "trp_player"` (propietario).

#### Scenario: Mejora de outpost a fuerte sin patrulla
- **WHEN** el jugador ejecuta `outpost_to_fort` cuando `slot 20 == 0`
- **THEN** el script omite la reasignación de patrulla gracias a la guardia `(gt, ":var1", 0)` y no modifica el objetivo de IA de `p_main_party`.

### Requirement: Cobro real de salarios para Outposts, Fuertes y Patrullas
La presentación `prsnt_budget_report` MUST incluir las guarniciones de outposts (`slot 0 == 35`) y fuertes (`slot 0 == 53`) del jugador al 50 % de salario semanal (igual que castillos y ciudades), así como las patrullas del jugador (`slot 0 == 7` y `slot 300 == "trp_player"`) al 100 % de salario semanal.

#### Scenario: Reporte presupuestario con outpost o fuerte guarnecido
- **WHEN** el jugador posee `p_outpost_1`, `p_outpost_2` o `p_fort` activo con tropas estacionadas y se abre `prsnt_budget_report`
- **THEN** el conteo de filas y el bucle de salarios incluyen el puesto/fuerte y descuentan exactamente el 50 % del salario semanal de sus tropas, y las patrullas con `slot 300 == "trp_player"` descuentan el 100 %.

### Requirement: Estabilidad al inspeccionar Fuertes y sincronización de facción
La inspección de fuertes (`fort_inspect` y `setup_fort_scene`) MUST ejecutarse sin invocar operaciones de escena/agente fuera de misión y realizando correctamente el salto de escena; además, `player_join_faction` y `player_leave_faction` MUST sincronizar `p_outpost_1`, `p_outpost_2` y `p_fort` cuando estén activos.

#### Scenario: Inspección segura del fuerte
- **WHEN** el jugador selecciona `fort_inspect` en `mnu_fort`
- **THEN** no se ejecutan `entry_point_get_position`, `spawn_horse` ni `agent_set_*` en el bloque de consecuencias del menú; la escena se carga limpiamente en `mt_fort_visit` y `setup_fort_scene` ejecuta `(jump_to_scene, ":var1")` tras resolver la escena por terreno.

#### Scenario: Cambio de facción con outposts o fuerte activos
- **WHEN** el jugador ejecuta `player_join_faction` o `player_leave_faction` teniendo `p_outpost_1`, `p_outpost_2` o `p_fort` activo (`slot 19 >= 1`)
- **THEN** la facción de cada puesto/fuerte activo propiedad de `trp_player` se actualiza de forma coherente con la nueva facción del jugador (o `fac_player_supporters_faction` al independizarse, o se mantiene alineada con las reglas de renuncia de juramento) y sus patrullas asociadas siguen la misma regla que las patrullas de otros centros.

### Requirement: Flujo completo de Freelancer y restricciones mientras está alistado
El sistema de *Freelancer* MUST permitir reincorporarse al ejército del señor tras escapar de cautiverio (`$freelancer_state == 3`) y MUST impedir la construcción de outposts mientras el jugador esté alistado (`$freelancer_state > 0`).

#### Scenario: Reincorporación tras captura (`$freelancer_state == 3`)
- **WHEN** el jugador con `$freelancer_state == 3` habla con `"$enlisted_lord"` en `lord_talk` (sin estar prisionero y con relación de facción `>= 0`)
- **THEN** aparece la opción de diálogo para reincorporarse al servicio que redirige a `ask_return_from_leave` (o estado equivalente de reincorporación), restaurando el flujo normal de servicio.

#### Scenario: Bloqueo de outposts durante alistamiento
- **WHEN** el jugador tiene `$freelancer_state > 0` y abre el menú de campamento / gestión de outposts
- **THEN** la opción `build_outpost` en `mnu_manage_outposts` no está disponible hasta dejar el servicio como soldado raso.

### Requirement: Compatibilidad de Auxiliary Player con Change Commander
Los triggers de *Auxiliary Player* en `module_mission_templates.py` MUST respetar la tropa comandante seleccionada en `"$g_player_troop"` en lugar de sobreescribirla con `"trp_player"` fijo.

#### Scenario: Restauración de comandante tras caída o inicio de batalla
- **WHEN** un trigger de *Auxiliary Player* restaura `set_player_troop` en cualquiera de los 12 mission templates que lo incluyen
- **THEN** usa `"$g_player_troop"` (siendo `"trp_player"` solo el respaldo si `"$g_player_troop"` es `<= 0`), preservando la selección activa de *Change Commander*.

### Requirement: Corrección de lecturas de slots en Políticas y Torneos (TPE)
La presentación `prsnt_dplmc_policy_management` y el script `tpe_noble_reaction_to_win` MUST leer los slots correctos de facción y personalidad de señor.

#### Scenario: Carga correcta de Mercantilismo en `prsnt_dplmc_policy_management`
- **WHEN** se abre `prsnt_dplmc_policy_management`
- **THEN** el quinto slider (`:var4`, Mercantilismo) se inicializa leyendo el slot `206` de `fac_player_supporters_faction` (en lugar de `204`), coincidiendo con el slot `206` que escribe `ti_on_presentation_event_state_change`.

#### Scenario: Reacción correcta de nobles en `tpe_noble_reaction_to_win`
- **WHEN** se invoca `script_tpe_noble_reaction_to_win` para un noble
- **THEN** lee el tipo de reputación/personalidad desde el slot `52` (`slot_lord_reputation_type`) en lugar del slot `62`.

### Requirement: Inicialización del escalafón social en nueva partida e inicios rápidos
El sistema MUST inicializar el slot de escalafón social (`slot_sof_player_rank`, troop slot `400`) de `trp_player` al comenzar una partida nueva: `SOF_RANK_COMMONER` (`1`) por defecto y `SOF_RANK_MONARCH` (`6`) cuando se inicia como gobernante mediante los inicios rápidos `$jugador_rey = 1..7`.

#### Scenario: Nueva partida como aventurero vs. inicio rápido como rey
- **WHEN** finaliza la configuración inicial de partida con `$jugador_rey == 0`
- **THEN** `trp_player` tiene `slot 400 == 1` (`SOF_RANK_COMMONER`).
- **WHEN** finaliza la configuración inicial de partida con `$jugador_rey` en `1..7`
- **THEN** `trp_player` tiene `slot 400 == 6` (`SOF_RANK_MONARCH`).
