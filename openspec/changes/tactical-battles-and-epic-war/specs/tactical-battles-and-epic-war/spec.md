# Especificación: Batallas Tácticas Avanzadas y Guerra Épica (`tactical-battles-and-epic-war`)

## ADDED Requirements

### Requirement: Reparación del combate base v2.3 y remapeo cultural de IA
El mod MUST activar `Papas_Community_Animations.brf` en `module/module.ini`, clasificar los agentes al aparecer en batalla mediante `weapon_use_classify_agent`, corregir `order_sp_brace_begin_end` para usar modo Astas (`3`) y `set_fixed_point_multiplier(100)`, asignar una tecla libre a `shield_bash` (`$key_special_3 = 47`, tecla `V`), igualar el límite de oleadas de refuerzo atacante/defensor en `lead_charge` (`$g_reinforcement_stage`) y remapear la IA táctica a las 6 facciones reales de *Sands of Faith*.

#### Scenario: Muro de lanzas y oleadas simétricas en batalla campal
- **WHEN** el jugador o una facción cruzada/orden (`fac_kingdom_1`, `fac_kingdom_2`, `fac_kingdom_4`, `fac_kingdom_5`) ordena plantar lanzas en `lead_charge`
- **THEN** las tropas cambian a armas de asta (`modo 3`) con escala fija `100` y las animaciones de `Papas_Community_Animations.brf` disponibles, y tanto atacante como defensor reciben hasta `$g_reinforcement_stage` oleadas simétricas.

#### Scenario: Shield bash sin colisión de ratón
- **WHEN** se inicializan las teclas por defecto en `init_key_config`
- **THEN** `$key_special_3` queda asignado a la tecla `V` (`47`) en lugar del clic izquierdo (`224`).

### Requirement: Formaciones levantinas, Karr wa-Farr y lluvia de flechas sincronizada
El sistema MUST ofrecer mediante scripts API las formaciones *La Boîte*, *Muro de Lanzas*, división rápida (`0..8`), la máquina de estados *Karr wa-Farr* para caballería (`Aproximación -> Carga breve -> Retirada controlada con tiro parto -> Reagrupar y contracargar`) y la lluvia de flechas a `0.2s` en modos *Salva Masiva* (>= 75 % listos) y *Fuego Alterno estilo Jaffa* con pausa automática en cuerpo a cuerpo.

#### Scenario: Ejecución de Karr wa-Farr por división
- **WHEN** se invoca `script_sof_battles_do_order_karr_wa_farr` sobre una división de caballería
- **THEN** el tick de batalla alterna sus estados tácticos de aproximación, carga breve, repliegue ordenado y reagrupación para contracargar perseguidores aislados.

#### Scenario: Disparo sincronizado en Salva Masiva y Fuego Alterno
- **WHEN** una división de tiradores tiene activa la orden de lluvia de flechas
- **THEN** el trigger de `0.2s` coordina descargas simultáneas al alcanzar `>= 75 %` de preparación (Salva Masiva) o alterna filas pares/impares (Fuego Alterno), pausando si el enemigo entra en combate cuerpo a cuerpo.

### Requirement: Retirada táctica, refuerzos en vivo, parlamento y duelo de campeones
El jugador MUST poder ordenar retaguardia de cobertura con evacuación limpia al alcanzar `< 800cm` del borde del mapa, soltar el bagaje en campaña como señuelo de escape, refugiarse en una fortaleza aliada cercana (`distancia <= 8`), solicitar columnas de socorro (`pt_sof_pool_relief_column`) o ayuda de nobles cercanos que entren físicamente en batalla al toque de `snd_vhorn_f`, y abrir parlamento previo o desafío a duelo de campeones (`mt_duel_with_lord`).

#### Scenario: Llegada en vivo de columna de socorro
- **WHEN** el jugador solicita socorro desde una fortaleza aliada cercana y resiste el tiempo de llegada en batalla
- **THEN** los refuerzos entran por el borde aliado al sonido de `snd_vhorn_f` respetando el límite de agentes activos en escena.

#### Scenario: Evacuación ordenada con retaguardia
- **WHEN** se activa la orden de retirada táctica con retaguardia
- **THEN** las tropas no asignadas a retaguardia que alcanzan `< 800cm` del borde se retiran sanas reduciendo bajas de fuga.

### Requirement: Suministros de campaña y clima/terreno táctico del Levante
El sistema MUST gestionar reservas de agua y forraje (`slot_sof_party_water`, `slot_sof_party_forage`) con desgaste en desierto y deserción (`party_inflict_attrition`) al agotarse, recarga en ciudades/oasis/ríos, tormentas *khamsin*, golpe de calor al mediodía por armadura pesada, combate nocturno, emboscadas en *wadis* y defensa en vados/puentes (`scn_sof_pool_bridge_ford`).

#### Scenario: Desgaste por falta de agua y golpe de calor
- **WHEN** la hueste marcha por zonas áridas sin agua ni guía beduino o combate al mediodía con armadura pesada
- **THEN** disminuye la moral y se aplica desgaste progresivo en mapa o fatiga térmica en batalla, mitigados por guías, doctrina *Guerra del Desierto* o combate nocturno.

### Requirement: Doctrinas, estandartes, fatiga, Némesis, veteranos, guías, fervor, Scouting y crónica
El sistema MUST incluir doctrinas de campamento intercambiables, captura/defensa de estandartes con aura de moral, fatiga de combate con premio al relevo de líneas, sistema de Némesis persistente usando `trp_sof_pool_nemesis_*`, ascenso de veteranos nombrados, contratación de guías beduinos/turcopolos, fervor religioso de peregrinos/*ghazis*, reconocimiento previo (*Scouting*) y crónica militar con trofeos.

#### Scenario: Evolución de Némesis y registro en crónica tras batalla
- **WHEN** concluye una batalla con victoria o derrota frente a un caudillo enemigo
- **THEN** `script_sof_battles_do_record_battle_outcome` actualiza el marcador `V/D`, cicatrices y epíteto del Némesis en `troop 440..447`, incrementa victorias/trofeos en la crónica y promociona veteranos sobrevivientes.

### Requirement: Contrato de API limpia para Spec #10 sin tocar presentaciones
Toda consulta y acción de batalla y guerra táctica MUST exponerse mediante `script_sof_battles_get_*` y `script_sof_battles_do_*` devolviendo datos en `reg0..reg10` y cadenas en `s0..s10`, sin modificar `src/module_presentations.py`.

#### Scenario: Integración desacoplada con la Rueda Radial de Spec #10
- **WHEN** Spec #10 invoca los scripts `script_sof_battles_get_*` y `script_sof_battles_do_*`
- **THEN** cada uno de los 8 segmentos de la Rueda Radial y el HUD/Mapa obtiene sus valores numéricos y textos sin dependencias internas de `module_presentations.py`.
