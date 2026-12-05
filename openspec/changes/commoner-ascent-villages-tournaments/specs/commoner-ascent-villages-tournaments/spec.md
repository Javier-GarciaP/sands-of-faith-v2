# Spec: `commoner-ascent-villages-tournaments` (Spec #6)

## ADDED Requirements

### Requirement: Escalafón social acumulativo y Fief de Bourse / Iqta
El sistema MUST mantener el rango social del jugador en `slot_sof_player_rank` (`troop` slot `400`, niveles `1..6`) de forma estrictamente acumulativa sin perder capacidades previas al ascender, respetando el inicio rápido `$jugador_rey > 0` en nivel `6`, y permitiendo obtener un *fief de bourse* / *iqta* (nivel `3`) con renta semanal ligada a una ciudad leal.

#### Scenario: Ascenso acumulativo desde plebeyo hasta barón
- **GIVEN** un jugador inicializado en `SOF_RANK_COMMONER` (`1`)
- **WHEN** acumula victorias válidas de torneo o renombre suficiente y obtiene un *fief de bourse* / *iqta* o una aldea/castillo
- **THEN** `script_sof_villages_do_evaluate_rank` asciende `slot_sof_player_rank` progresivamente (`1 -> 2 -> 3 -> 4`) sin degradarlo nunca y manteniendo acceso a campamento, entrenamiento de milicias y renta del estipendio mientras sirva con lealtad.

#### Scenario: Concesión y cobro semanal de Fief de Bourse / Iqta
- **GIVEN** un jugador con relación positiva y renombre suficiente ante un reino o emirato
- **WHEN** invoca `script_sof_villages_do_grant_fief_de_bourse` sobre una ciudad leal
- **THEN** se asignan `slot_sof_fief_de_bourse_center` (`404`) y `slot_sof_fief_de_bourse_rent` (`405`), se garantiza `slot_sof_player_rank >= 3`, y el trigger semanal (`168h`) paga la renta mientras la ciudad permanezca en manos del reino.

### Requirement: Torneos con títulos menores y patrocinio anti-grindeo
El sistema MUST registrar las victorias de torneo mediante `script_sof_villages_do_record_tournament_win`, aplicando un cooldown de 30 días por ciudad y rendimientos decrecientes ante repeticiones rápidas, y otorgando títulos menores honoríficos (`slot_sof_tournament_patron_title`) y progreso de ascenso.

#### Scenario: Victoria de torneo con cooldown anti-grindeo
- **GIVEN** un jugador que gana un torneo en una ciudad `C`
- **WHEN** se ejecuta `script_sof_villages_do_record_tournament_win(C)` por primera vez en 30 días
- **THEN** incrementa `slot_sof_tournament_wins_count`, actualiza `slot_sof_village_tournament_cd_day` a `día_actual + 30`, escala el título honorífico (`1..4`) y concede bonificación plena; si repite en la misma ciudad antes de 30 días, aplica rendimiento reducido y no infla el contador de ascenso.

### Requirement: Confianza de comandante y agravios por asesinatos
El sistema MUST rastrear `slot_sof_commander_trust` (`402`) y `slot_sof_murder_grievance_score` (`407`), recompensando victorias limpias con voluntarios y penalizando saqueos gratuitos o asesinatos injustos con bloqueo/rechazo de reclutamiento, descontento y caída de moral.

#### Scenario: Penalización por saqueo o asesinato injusto
- **GIVEN** un jugador que comete un saqueo gratuito o asesinato injusto
- **WHEN** se registra mediante `script_sof_villages_do_record_battle_outcome` con bandera de agravio
- **THEN** `slot_sof_murder_grievance_score` aumenta (tope `100`), `slot_sof_commander_trust` disminuye y el epíteto dinámico refleja la pérdida de reputación.

### Requirement: Gestión rentable y medieval de aldeas
El sistema MUST sustituir las minas ahistoricas (`128`/`129`) por mejoras productivas medievales (Irrigación, Molino, Mercado Local, Herrería/Taller, Granero, Milicia Fortificada), gestionar política fiscal, milicia local, convivencia cultural, flujo de refugiados y pausa post-saqueo de 7–14 días, y pagar en trigger semanal (`168h`) un beneficio neto real en rango sano (`500–1.300d/sem` tras mantenimiento, `0` si saqueada o en pausa).

#### Scenario: Construcción de mejoras y cálculo semanal rentable
- **GIVEN** una aldea propiedad del jugador no saqueada
- **WHEN** construye mejoras con `script_sof_villages_do_build_village_upgrade` y transcurre el ciclo semanal (`168h`)
- **THEN** `slot_sof_village_economy_tier` y `slot_sof_village_weekly_profit` se actualizan en rango `500..1300d/sem` descontando mantenimiento, se abona el neto al jugador y se registra envío de víveres/reclutas a su centro matriz; si la aldea fue saqueada, la producción queda pausada 7–14 días (`slot_sof_village_raid_pause_until_day`).

### Requirement: Tablones de contratos, escoltas de peregrinos/Hajj, expediciones y progresión moderna
El sistema MUST ofrecer mediante `script_sof_villages_do_start_contract` y `script_sof_villages_do_resolve_contract` contratos por gremio (4 niveles), caza de forajidos, escoltas de peregrinos/*Hajj* (`pt_sof_pool_hajj_caravan`), caravanas de especias, contratos mercenarios, rescates en ruta, expediciones a ruinas/reliquias, patrullas de frontera, encargos de Órdenes Militares y Cofradías *Futuwwa*/*Ghazis*, entrega formal de prisioneros de guerra, interdicción de convoyes y arcos cortos de crisis regionales, además de hitos (`#26`), epítetos dinámicos (`#27`), legados personales (`#28`), *Scriptorium*/*Bayt al-Hikma* (`#29`) y aprendizaje con maestros (`#31`).

#### Scenario: Escolta de peregrinos / Hajj con partida segura
- **GIVEN** el jugador acepta una escolta de peregrinos/*Hajj* desde una ciudad o campamento
- **WHEN** `script_sof_villages_do_start_contract(3, origin_center)` inicia la misión y posteriormente `script_sof_villages_do_resolve_contract(1)` la resuelve con cero bajas
- **THEN** se utiliza `pt_sof_pool_hajj_caravan` validando `(gt, ":party_id", 0)` antes de manipular o retirar la partida, y el jugador recibe recompensa con prima de cero bajas, reputación de gremio/Órdenes y favor contable (`slot 461`).

### Requirement: API limpia para Spec #10 y cumplimiento estricto de UI y slots
El sistema MUST exponer todas sus consultas y acciones como `script_sof_villages_get_*` y `script_sof_villages_do_*` (devolviendo valores en `reg0..reg10` y textos en `s0..s10`), usar exclusivamente `troop 400–409`, `troop 485–499` y `party 615–634`, mantener triggers escalonados (`24h`/`168h`) sin `try_for_parties` frecuentes, y NO modificar `src/module_presentations.py`.

#### Scenario: Compilación limpia y verificación de integridad
- **GIVEN** la implementación completa en `src/sof_villages.py` y los ganchos mínimos en `src/module_*.py`
- **WHEN** se ejecutan `python3 tools/build.py` y `python3 tools/verify_baseline_fixes.py --baseline-ref main`
- **THEN** se generan 32 archivos `.txt` sin errores, cero colisiones en `src/sof_constants.py` y `git diff -- src/module_presentations.py` permanece vacío.
