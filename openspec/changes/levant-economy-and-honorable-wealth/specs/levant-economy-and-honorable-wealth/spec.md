# Especificación: `levant-economy-and-honorable-wealth`

## ADDED Requirements

### Requirement: Banca Templaria, Letras de Cambio y Red Islámica Hawala (#1, #2, #34)
El sistema SHALL proveer banca Templaria en plazas cruzadas (`fac_kingdom_1`, `fac_kingdom_2`, `fac_kingdom_4`, `fac_kingdom_5` o facción cristiana del jugador) mediante depósitos (`slot 455`), deuda (`slot 456`) y vencimiento (`slot 463`), y una red islámica *Hawala* (`slot 462`) operativa en Damasco (`p_town_19`), El Cairo (`p_town_10`), Alepo (`p_castle_45`) y plazas bajo `fac_kingdom_3` o `fac_kingdom_6`, reguladas por reputación crediticia (`slot 457`, `0..100`) y Sello Mercantil (`slot 464`, `0..3`).

#### Scenario: Depósito y retiro interplaza con letra de cambio Templaria
- **WHEN** el jugador deposita denares en una plaza cruzada y solicita un retiro en otra plaza Templaria mediante `script_sof_economy_do_bank_operation`
- **THEN** el saldo se transfiere sin mover oro físico descontando una comisión reducida según `slot_sof_credit_rating` y `slot_sof_merchant_seal_tier`, y registra el incremento de reputación crediticia.

#### Scenario: Transferencia y retiro por red Hawala en Damasco, El Cairo o Alepo
- **WHEN** el jugador opera la red *Hawala* en `p_town_19`, `p_town_10`, `p_castle_45` o cualquier plaza de `fac_kingdom_3` / `fac_kingdom_6`
- **THEN** puede depositar o retirar saldo desde `slot_sof_hawala_balance` (`462`) entre nodos *Hawala* con tasa ajustada por su Sello Mercantil (`464`).

### Requirement: Concesiones de Fondacos y Tres Políticas Arancelarias (#3, #9)
El sistema MUST permitir conceder *fondacos* (`slot 636`) a Venecia (`1`), Génova (`2`) o Pisa (`3`) priorizando los 8 puertos (`party_slot 63 >= 1`) y sumar apoyo naval en `slot_sof_faction_fondaco_bonuses` (`226`). Asimismo, la política arancelaria por ciudad (`slot 635`) MUST acotarse exactamente a 3 políticas simples: `0=Equilibrado`, `1=Libre Comercio` y `2=Proteccionista`.

#### Scenario: Concesión de Fondaco en puerto aliado o propio
- **WHEN** se invoca `script_sof_economy_do_grant_fondaco` sobre un puerto (`slot 63 >= 1`) con república válida `1..3`
- **THEN** se actualiza `slot 636`, se incrementa el bono naval de la facción en `slot 226`, y los bienes de lujo y rentas portuarias semanales aumentan en el centro.

#### Scenario: Selección acotada de política arancelaria
- **WHEN** se invoca `script_sof_economy_do_set_tariff_policy` con un valor fuera de `0..2`
- **THEN** la acción rechaza el cambio devolviendo `reg0 = 0`; solo los valores `0`, `1` y `2` modifican `slot_sof_center_tariff_policy` (`635`).

### Requirement: Préstamos a Nobles IA y Ejecución de Prendas (#12)
El sistema SHALL permitir prestar denares a lores IA (`troop slots 458..460`) y ejecutar garantías (`slot 469`) cuando el plazo (`slot 459`) venza sin pago: voto en corte / favor contable aditivo en `slot 461`, derecho de paso/exención o embargo temporal de rentas del feudo en prenda.

#### Scenario: Ejecución de prenda en favor contable sin sobrescribir saldo previo
- **WHEN** un lord tiene un préstamo vencido (`458 > 0` y `current_day >= 459`) y el jugador ejecuta la prenda modo `0` vía `script_sof_economy_do_enforce_pledge`
- **THEN** `slot_sof_accounting_favors` (`461`) se incrementa de forma estrictamente aditiva sin perder favores previos y la deuda pendiente queda saldada.

### Requirement: Ciclos Estacionales, Commenda, Subastas y Monopolios (#4, #5, #6, #7)
El sistema MUST modelar ciclos estacionales sobre especias, seda, tintes, sal y vidrio/azúcar de Tiro (`#4`), inversiones *Commenda* con seguro opcional usando `pt_sof_pool_party_01` y `slot 654` (`#5`), subastas periódicas en Acre (`p_town_4`), Damasco (`p_town_19`) y Antioquía (`p_town_8`) con `itm_sof_pool_relic_05..06` y caballos árabes (`#6`), y licencias temporales de monopolio estratégico (`slot 638`, `646`) (`#7`).

#### Scenario: Inversión en Commenda con seguro en ruta de riesgo
- **WHEN** el jugador financia una *Commenda* asegurada mediante `script_sof_economy_do_invest_commenda`
- **THEN** se descuenta capital y prima, se registra el contrato en `slot 654` (y se despliega `pt_sof_pool_party_01` si no hay otra caravana activa en mapa), y al vencer garantiza o bien dividendos si la ruta fue segura o reembolso protegido por el seguro si sufrió asaltos.

#### Scenario: Puja y adjudicación en subasta periódica
- **WHEN** el jugador puja por encima de la oferta vigente en una subasta activa vía `script_sof_economy_do_auction_bid` y conserva la puja más alta al llegar `slot 650`
- **THEN** recibe el lote (`itm_sof_pool_relic_05..06` o caballo árabe) en su inventario al liquidarse el cierre diario.

### Requirement: Talleres Gremiales, Cría Automática de Caballos, Almacenes Automáticos e Infraestructura (#8, #10, #32, #49)
El sistema MUST integrar niveles de talleres gremiales (`slot 642`) y cadenas de valor en `process_player_enterprise` (`#8`), construir infraestructura regional en `slot 644` (`1=Khan`, `2=Cisterna`, `4=Calzada`) que eleve la seguridad (`slot 645`) (`#10`), y operar tanto la cría de caballos de linaje (`slot 643`) (`#32`) como los almacenes comerciales (`slot 637`, `653`) (`#49`) como **mejoras automáticas sin microgestión semanal manual**.

#### Scenario: Operación automática sin microgestión semanal de almacén y cría
- **WHEN** transcurre un ciclo semanal (`script_sof_economy_do_weekly_tick`) en plazas con `slot 637 >= 1` (almacén) o `slot 643 >= 1` (cría de caballos)
- **THEN** las rentas netas, el reabastecimiento de talleres y los ingresos/ejemplares de cría se liquidan automáticamente sin requerir acciones semanales manuales del jugador.

### Requirement: Contratos Cívicos, de Ingeniería, Crisis Temporal de Inflación y Memoria Comercial (#11, #33, #43, #44)
El sistema MUST ofrecer contratos cívicos de abastecimiento/obra/remesa (`#11`) y de ingeniería dependientes de `skl_engineer` (`#33`) en `troop slots 466..468`. La mecánica `#43` MUST implementarse exclusivamente como evento temporal de inflación de precios en denares (`faction slots 223` y `225`) sin múltiples divisas ni tipo de cambio. La memoria de seguridad comercial (`slot 645`) (`#44`) SHALL persistir por comarca y modular primas y tráfico.

#### Scenario: Crisis temporal de inflación en un reino en guerra prolongada
- **WHEN** un reino sufre desgaste bélico prolongado y entra en crisis inflacionaria (`faction slot 223 > 0` hasta `slot 225`)
- **THEN** los precios en denares de sus mercados reflejan temporalmente dicho porcentaje adicional y regresan a la normalidad al expirar el plazo sin introducir divisas paralelas.

### Requirement: Calidad de Vida Económica y API de Pantalla Maestra 4 (#45, #46, #47, #48, #50)
El sistema SHALL proveer órdenes automáticas de compra/venta (`slot 651`, `652`), corresponsales integrados en `script_trade_ledger_write` (preservando `$current_town`), proyección semanal y alertas de liquidez (`#47`), viaje en caravana como pasajero o escolta (`#48`) y agenda de plazos (`#50`), exponiendo toda la funcionalidad mediante scripts `script_sof_economy_get_*` y `script_sof_economy_do_*` sin tocar `src/module_presentations.py`.

#### Scenario: Registro de corresponsal preservando el centro actual
- **WHEN** el ciclo diario registra precios reales de corresponsales mediante `script_trade_ledger_write`
- **THEN** guarda y restaura `$current_town` intacto y alimenta el libro comercial estándar (`troop slot 155`) con datos de ruta reales.
