# Especificación: DLC *Sangre, Honor y Legado de Outremer* (`dlc-blood-honor-and-legacy`)

## Requisitos Funcionales (`#151–#170`)

### Bloque A — Épica en el Campo de Batalla y Asedios (`#151–#158`)
1. **#151 Guardia Juramentada (*Mesnie* / *Khassakiyya*) y 3 Cofres de *Loadout*:**
   - Permite reclutar hasta 12 veteranos en el pool `trp_sof_pool_sworn_guard_01..12`, elegir heráldica (`1..4`) y consigna táctica (`Proteger mi vida` / `Vengarme si caigo`).
   - Gestiona 3 cofres persistentes de equipamiento rápido (`trp_sof_pool_loadout_chest_01..03`) y el índice activo (`slot_sof_active_loadout_index`).
2. **#152 Eventos Heroicos en Vivo:**
   - Activa y resuelve tres tipos de evento táctico urgente (`1=Defensa del Rey/Estandarte`, `2=Duelo en la Brecha`, `3=Carga Desesperada`), otorgando moral, renombre y deuda de vida (`slot_sof_accounting_favors`).
3. **#153 Pacto Secreto de Traición al Toque de Cuerno:**
   - Registra un pacto secreto con una facción/vasallo enemigo (`slot_sof_horn_betrayal_pact_faction`, `slot_sof_horn_betrayal_pact_price`) y permite dispararlo en combate para quebrar moral y flanco rival.
4. **#154 6 Grandes Reliquias Sagradas Físicas:**
   - Gestiona las 6 reliquias del pool `itm_sof_pool_relic_01..06`, su portador (`slot_sof_relic_held_id`), la reliquia de guerra santa de la facción (`slot_sof_faction_holy_war_relic`), el aura moral y la pérdida/recuperación estilo Hattin.
5. **#155 Rivalidad Caballeresca (*Enemigo Digno*):**
   - Incrementa `slot_sof_worthy_enemy_score` mediante gestos honorables hacia un señor rival (trato digno a cautivos, duelo limpio, respeto en tregua) y desbloquea reciprocidad (médico en tregua, corcel de reemplazo, paz honorable).
6. **#156 Brulotes Incendiarios (*Fire Ships*):**
   - Construye y mantiene barcazas incendiarias (`slot_sof_naval_fire_ships`) y permite lanzarlas (`pt_sof_pool_fire_ship`) contra bloqueos navales costeros enemigos.
7. **#157 Guerra Psicológica en Asedios (*Naqqara* y Proclamas):**
   - Aplica tácticas nocturnas de tambores *naqqara*, proclamas con salvoconducto o intimidación implacable sobre `slot_sof_siege_psywar_morale` en plazas sitiadas.
8. **#158 Rescate de Aldeas en Vivo:**
   - Marca una aldea amenazada (`slot_sof_village_rescue_active`), prepara el despliegue a `scn_sof_pool_village_rescue` o resolución táctica inmediata preservando prosperidad y convivencia.

### Bloque B — Honor, Intriga Personal y Supervivencia (`#159–#164`)
9. **#159 Juicio por Combate (*Gage de Bataille*):**
   - Registra un desafío legal formal (`slot_sof_faction_trial_combat_target`) y ofrece resolución mediante `mt_duel_with_lord` o sentencia directa de honor/renombre.
10. **#160 Votos Solemnes de Cruzada / *Nadr*:**
    - Permite jurar un voto con plazo en días (`slot_sof_solemn_vow_type`, `slot_sof_solemn_vow_deadline`, `slot_sof_solemn_vow_target`); cumplirlo otorga voluntarios y renombre, incumplirlo penaliza prestigio al vencer el plazo diario.
11. **#161 Emboscadas Nocturnas *Fida'i* (*Hashashin*):**
    - Evalúa amenaza nocturna (`slot_sof_faction_fidai_threat_level`), ofrece ultimátum de la daga en la almohada o combate defensivo vinculado a `scn_sof_pool_fidai_tent` con opción de reforzar guardia.
12. **#162 Infiltración Urbana Real:**
    - Permite infiltrarse disfrazado (`1=Peregrino`, `2=Mercader`, `3=Juglar`) en una ciudad hostil (`slot_sof_faction_infiltration_center`, `slot_sof_faction_infiltration_cover`) para sobornar guardias, sabotear cisternas o extraer información.
13. **#163 Medicina de Campaña, Heridas Persistentes y Orden de San Lázaro:**
    - Gestiona secuelas de combate (`slot_sof_wound_state`, `slot_sof_wound_recovery_days`), curación en *Bimaristan* / Hospital de Jerusalén y la senda heroica de los Caballeros de San Lázaro (`slot_sof_st_lazarus_vow`, inmunidad al pánico).
14. **#164 Motines Pos-Asedio y Disciplina de Saqueo:**
    - Registra tensión de reparto pos-asedio (`slot_sof_faction_mutiny_risk`) y permite resolverla repartiendo botín con oro, disciplina férrea o mediación honorable.

### Bloque C — Legado, Cultura y Gran Final (`#165–#170`)
15. **#165 Forja de Armas/Armaduras de Linaje:**
    - Permite encargar y bautizar piezas únicas en `itm_sof_pool_lineage_01..16` (`slot_sof_lineage_weapon_item`, `slot_sof_lineage_weapon_kills`, `slot_sof_lineage_forge_ready_day`, `slot_sof_lineage_forge_tier`), acumulando renombre por bajas.
16. **#166 Fundación de Orden Militar / Hermandad *Ribat* Propia:**
    - Permite otorgar carta fundacional en un castillo propio (`slot_sof_faction_own_order_charter`, `slot_sof_faction_own_order_doctrine`, `slot_sof_faction_own_order_center`, `slot_sof_own_order_rank`), generando novicios periódicos del pool `trp_sof_pool_order_troop_01..12`.
17. **#167 Cetrería y Banquetes Diplomáticos (*Hudna*):**
    - Organiza cacerías reales de cetrería o banquetes de tregua (`slot_sof_faction_banquet_cd_day`) que elevan relaciones transculturales, reducen fatiga de guerra y detectan posibles intrigas.
18. **#168 Gran Torneo Internacional *Furusiya*:**
    - Programa el ciclo bianual (`slot_sof_faction_furusiya_next_day`) en Acre o Damasco con 3 disciplinas (*Justa a Lanza*, *Tiro Qabaq*, *Gran Melé*) y seguimiento de campeonatos (`slot_sof_furusiya_champion_rank`).
19. **#169 Sucesión Dinástica Jugable:**
    - Permite designar heredero (`slot_sof_heir_designated`) y ejecutar abdicación voluntaria o sucesión por caída mortal, incrementando `slot_sof_succession_generation`, heredando arma de linaje/tierras y disparando una Crisis de Sucesión inicial acotada.
20. **#170 5 Maravillas Históricas de Tierra Santa:**
    - Gestiona la reconstrucción por etapas (`0..100`) en las 5 plazas icónicas (`p_town_4` Acre, `p_town_6` Jerusalén, `p_town_19` Damasco, `p_town_18` Alejandría, `p_castle_11` Krak des Chevaliers) usando `slot_sof_center_wonder_id`, `slot_sof_center_wonder_progress` y `slot_sof_faction_wonder_bonus_flags`.

## Requisitos No Funcionales
- **Cero cambios en `src/module_presentations.py`.**
- **Compatibilidad de partidas guardadas:** `0..N-1` intactos y pools exactos verificados por `tools/verify_baseline_fixes.py`.
- **Rendimiento:** únicamente triggers escalonados `24h` y `168h`; prohibido `try_for_parties` frecuente.
- **API limpia:** scripts `script_sof_dlc_get_*` y `script_sof_dlc_do_*` con retornos documentados en `reg0..reg10` y `s0..s10`.
