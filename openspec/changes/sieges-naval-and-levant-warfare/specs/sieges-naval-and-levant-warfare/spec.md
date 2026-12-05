# Especificación Funcional: `sieges-naval-and-levant-warfare` (Spec #4)

## Requisitos

### Requisito 1: Asedios avanzados y guerra de fortalezas (`#51–#60`)
El módulo `src/sof_sieges.py` DEBE ofrecer operaciones tácticas durante asedios ofensivos y defensivos sobre centros amurallados (`p_town_1..p_castle_53`):
- **Zapa y minas (`#51`):** permitir invertir oro e Ingeniería para avanzar `slot_sof_siege_sap_progress` (`0..100`). Al alcanzar `100`, la brecha queda abierta y habilita el asalto por brecha sobre `scn_sof_pool_siege_breach`.
- **Contraminas defensivas (`#52`):** el defensor puede elevar `slot_sof_siege_countermine_level` (`0..3`), detectar zapa enemiga y colapsar el túnel reduciendo su progreso y causando bajas a los zapadores.
- **Asalto nocturno con infiltración (`#53`):** preparar y lanzar un destacamento de élite al amparo de la noche para tomar la garita, reducir bajas iniciales y debilitar la guarnición antes del asalto general.
- **Contrabatería y máquinas (`#54`):** desplegar máquinas de asedio (`slot_sof_siege_engine_count`) y seleccionar blanco (`slot_sof_siege_engine_target`: `1` = almenas/tiradores, `2` = graneros/víveres) con efecto periódico en el tick de `6h`.
- **Fuego griego / *naffatun* (`#55`):** adquirir/desplegar cargas de nafta (`slot_sof_siege_naffatun_stock`) con alto daño a máquinas/defensores agrupados y riesgo controlado de detonación accidental.
- **Bloqueo total contra contrabandistas (`#56`):** activar `slot_sof_siege_blockade_active` para cortar provisiones (`slot_sof_siege_blockade_provisions`) e interceptar contrabandistas nocturnos, hundiendo `slot_sof_siege_psywar_morale` sin saquear la ciudad.
- **Capitulaciones y rendición honrosa (`#18/#57`):** negociar bajo bandera blanca condiciones graduadas (honrosa, clemente, estricta) evaluando hambre, moral, relación de fuerzas y honor del jugador; si se acepta, transferir la plaza conservando su prosperidad.
- **Soborno de poterna (`#58`):** sobornar a un guardia descontento (`slot_sof_siege_postern_known = 1`) para infiltrar tropas por la retaguardia y reducir defensas.
- **Salidas defensivas / *sorties* (`#59`):** ejecutar golpes de mano fuera de murallas (con cooldown diario en `slot_sof_siege_sortie_cd_day`) para incendiar máquinas sitiadoras y ganar moral.
- **Fortificación concéntrica (`#60`):** acotada estrictamente a **Jerusalén** (`p_town_6`), **Krak des Chevaliers** (`p_castle_11`) y **Kerak** (`p_castle_23`), donde caer la muralla exterior activa la fase de ciudadela interior (`slot_sof_siege_concentric_phase = 1`) sobre `scn_sof_pool_concentric_citadel`.

#### Escenario: Brecha de zapa y contramina
- **CUANDO** el sitiador avanza la zapa hasta `100` en un centro sin contraminas suficientes,
- **ENTONCES** la brecha queda disponible sobre `scn_sof_pool_siege_breach` y `script_sof_sieges_get_siege_status` reporta `sap_progress = 100`.
- **Y CUANDO** un defensor ejecuta una contramina activa, el progreso de zapa se reduce drásticamente y el atacante sufre desgaste.

#### Escenario: Ciudadela concéntrica acotada a 3 plazas icónicas
- **CUANDO** se consulta `script_sof_sieges_get_siege_status` en `p_town_6`, `p_castle_11` o `p_castle_23`,
- **ENTONCES** el centro se identifica como fortificación concéntrica y habilita el repliegue/asalto a `scn_sof_pool_concentric_citadel`. En cualquier otro centro la bandera concéntrica permanece en `0`.

---

### Requisito 2: Guerra naval, costera y anfibia (`#61–#67`)
El módulo `src/sof_sieges.py` DEBE gestionar navegación, mantenimiento naval y operaciones costeras sobre los puertos del Levante:
- **Puertos históricos y cascos (`#61`):** inicializar `slot_sof_port_fleet_capacity` en los 6 puertos mayores (Acre `p_town_4`, Tiro `p_town_7`, Jaffa `p_town_16`, Trípoli `p_town_1`, San Simeón `p_castle_4`, Alejandría `p_town_18`) y puertos menores costeros; permitir comprar/fletar naves (`slot_sof_naval_player_ships`), reparar cascos (`slot_sof_naval_hull_integrity`) y realizar travesías marítimas rápidas entre puertos habilitados.
- **Combate naval de abordaje (`#62`):** habilitar encuentro táctico de abordaje sobre `scn_sof_pool_naval_boarding` frente a corsarios o escuadras hostiles.
- **Caza de corsarios con patente de corso (`#63`):** emitir patente de corso (`slot_sof_naval_corsair_flag`), generar flotillas corsarias acotadas con `pt_sof_pool_corsair_fleet` y pagar recompensas portuarias al abatirlas.
- **Desembarcos anfibios (`#64`):** lanzar asaltos desde el mar hacia costas/puertos enemigos usando `scn_sof_pool_amphibious_beach`, aplicando desgaste por fuego defensivo si no hay apoyo auxiliar.
- **Bloqueo marítimo y apoyo naval en asedios costeros (`#65`):** bloquear puertos enemigos (`slot_sof_naval_blockade_faction`) cortando sus provisiones y otorgando apoyo naval directo (`slot_sof_naval_coastal_support`) durante asedios a plazas costeras.
- **Flotas auxiliares italianas o egipcias (`#66`):** contratar flotas temporales (`pt_sof_pool_aux_fleet`) con vencimiento en `slot_sof_naval_aux_fleet_until` para escolta, bloqueo o desembarco.
- **Rescate de náufragos y pecios (`#67`):** activar eventos periódicos tras temporales (`slot_sof_naval_wreck_available`) que permiten rescatar supervivientes/carga por oro y reputación.

#### Escenario: Travesía portuaria y mantenimiento de cascos
- **CUANDO** el jugador zarpa desde Acre (`p_town_4`) hacia Jaffa (`p_town_16`) con naves propias o pasaje fletado,
- **ENTONCES** la partida se traslada al puerto destino descontando tarifa/desgaste de casco en `slot_sof_naval_hull_integrity` y verificando que el casco no esté destruido (`>= 20`).

---

### Requisito 3: Campamento vivo (`#73–#76`)
El módulo `src/sof_sieges.py` DEBE ofrecer 4 operaciones limpias desde el campamento:
- **Empalizadas modulares (`#73`):** levantar/reforzar fortificación de campamento (`slot_sof_siege_camp_palisade_lvl` `0..3`, sincronizado con `slot_sof_party_camp_fortified`) invirtiendo oro/tiempo.
- **Herrería móvil (`#74`):** contratar/mejorar taller de campaña (`slot_sof_siege_camp_smithy_lvl` `0..2`) para reparar equipo y reponer munición/moral de tropa en marcha.
- **Caza limpia (`#75`):** organizar partidas de caza mayor y forrajeo (cooldown diario `slot_sof_siege_camp_hunt_cd_day`) que suministran víveres, forraje y pieles sin saquear aldeas ni generar agravios.
- **Atalayas temporales (`#76`):** desplegar puestos de escucha fronterizos (`slot_sof_siege_camp_watchtower_cd`, sincronizado con `slot_sof_party_watchtower_level`) que incrementan `slot_sof_party_scouting_intel` y alertan de amenazas cercanas.

---

### Requisito 4: Integridad técnica, rendimiento y contrato UI
- Todos los slots nuevos DEBEN pertenecer exclusivamente a `party 655–689` en `src/sof_constants.py` con prefijos `slot_sof_siege_`, `slot_sof_naval_` o `slot_sof_port_`.
- Todos los triggers periódicos DEBEN estar escalonados (`6h` y `24h`) sin `try_for_parties` frecuentes y validando siempre `(gt, ":party_id", 0)` + `(party_is_active, ":party_id")` antes de operar o eliminar partidas.
- `src/module_presentations.py` DEBE permanecer intacto (0 cambios).
- `python3 tools/build.py` y `python3 tools/verify_baseline_fixes.py` DEBEN finalizar con código `0`.
