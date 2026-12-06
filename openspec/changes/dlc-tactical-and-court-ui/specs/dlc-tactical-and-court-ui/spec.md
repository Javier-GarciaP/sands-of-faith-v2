# Especificación Funcional — Spec #13 (`dlc-tactical-and-court-ui`)

## Requisitos Visuales Obligatorios (`docs/ui-rules-v2.md`)
- **R1 (Lienzo y márgenes):** Todas las presentaciones operan con `set_fixed_point_multiplier(1000)` en `0..1000 × 0..750`, respetando márgenes seguros `x: 40..960`, `y: 35..715`.
- **R2 (Paleta Bannerlord oscuro pulido):** Paneles mate `0x141312` / `0x161513`, bordes finos bronce `0xB5945B`, oro activo `0xC9A45C`, texto crema `0xEDE6D8`, secundario gris piedra `0x9E9689`, positivo `0x3FA36C`, negativo `0xC24B4B`, alerta `0xD4953A`. Cero muros de texto.
- **R3 (Navegación y cierre):** Barra superior con 6 pestañas de navegación entre pantallas del DLC y subrayado dorado en la activa; botón `[Done]` abajo-derecha en todas las presentaciones.
- **R4 (Mallas reales):** Uso exclusivo de mallas declaradas en `src/ID_meshes.py`.

## Cobertura de las 20 Vistas del DLC (`#171–#190`)
1. **`prsnt_sof_dlc_sand_table`:**
   - `#171` *Sand Table* pre-batalla: selección de formación (*La Boîte*, *Cuña*, *Escudos*, *Estándar*) y doctrina activa (`sof_battles_do_order_formation`, `sof_battles_do_set_doctrine`, `sof_battles_do_scout_enemy`).
   - `#173` Cinta de fases de batalla y llegada de socorro (`sof_battles_get_hud_summary`, `sof_battles_get_relief_status`, `sof_dlc_get_heroic_event_status`, `sof_dlc_do_trigger_heroic_event`).
   - `#174` Indicador de montura, fatiga y desgaste térmico por calor (`sof_battles_get_supplies_status`).
   - `#178` Tarjeta de pronóstico pre-choque con composición, scouting y Guardia Juramentada (`sof_battles_get_scouting_report`, `sof_dlc_get_sworn_guard_status`).
2. **`prsnt_sof_dlc_siege_table`:**
   - `#172` Mesa Interactiva de Asedio: barras de zapa, contramina, víveres, moral defensora y poterna (`sof_sieges_get_siege_status`, `sof_sieges_get_capitulation_odds`, `sof_sieges_do_siege_sap`, `sof_sieges_do_siege_countermine`, `sof_sieges_do_siege_blockade`, `sof_sieges_do_siege_postern_bribe`).
   - `#157` Guerra psicológica nocturna (*Naqqara*, flechas con salvoconducto, intimidación via `sof_dlc_do_siege_psywar`).
   - `#164` Control de riesgo de motín pos-asedio (`sof_dlc_get_intrigue_dlc_status`, `sof_dlc_do_resolve_post_siege_mutiny`).
   - `#158` Estado y despliegue de rescate de aldea en vivo (`sof_dlc_get_village_rescue_status`, `sof_dlc_do_start_village_rescue`).
3. **`prsnt_sof_dlc_duel_and_loadouts`:**
   - `#175` HUD de Duelo / Juicio por Combate (`#159`): postura, aguante, reacción moral de ejércitos y lanzamiento/resolución (`sof_dlc_do_declare_trial_by_combat`).
   - `#176` Controles de cámara pos-caída con selector de velocidad `x1 / x2 / x4` y seguimiento por división.
   - `#177` Gestor de 3 *Loadouts* (*Campal Pesado / Asalto de Muralla / Desierto Ligero*) con cambio en 1 clic y apertura de cofre (`sof_dlc_get_loadout_status`, `sof_dlc_do_switch_loadout`).
   - `#151` Gestión rápida de Guardia Juramentada (reclutar, consigna *Proteger/Vengar*, heráldica via `sof_dlc_get_sworn_guard_status`, `sof_dlc_do_sworn_guard_manage`).
4. **`prsnt_sof_dlc_nautical_shadow`:**
   - `#179` Carta Náutica, estado de cascos, puertos y brulotes incendiarios (`#156`: `sof_sieges_get_naval_status`, `sof_sieges_get_port_info`, `sof_dlc_get_fire_ships_status`, `sof_dlc_do_build_fire_ships`, `sof_dlc_do_launch_fire_ships`).
   - `#180` Tablero de Sombras: red de espionaje, amenaza *Fida'i* (`#161`) e infiltración urbana (`#162`: `sof_diplomacy_get_intrigue_overview`, `sof_dlc_get_intrigue_dlc_status`, `sof_dlc_do_resolve_fidai_ambush`, `sof_dlc_do_urban_infiltration`, `sof_diplomacy_do_deploy_agent`).
   - `#181` Árbol Dinástico / Tabla del Capítulo y Sucesión Jugable (`#169`: `sof_diplomacy_get_dynasty_or_chapter_status`, `sof_dlc_get_succession_status`, `sof_dlc_do_designate_heir`, `sof_dlc_do_execute_succession`, `sof_diplomacy_do_chapter_vote_campaign`).
   - `#182` Cartel de Némesis y *Enemigo Digno* (`#155`), pacto secreto al cuerno (`#153`) y Votos Solemnes (`#160`: `sof_battles_get_nemesis_info`, `sof_dlc_get_worthy_enemy_status`, `sof_dlc_do_worthy_enemy_gesture`, `sof_dlc_do_seal_horn_betrayal_pact`, `sof_dlc_do_trigger_horn_betrayal`, `sof_dlc_get_solemn_vow_status`, `sof_dlc_do_swear_solemn_vow`, `sof_dlc_do_complete_solemn_vow`).
5. **`prsnt_sof_dlc_court_auction`:**
   - `#183` Sala de Subastas en vivo con pujas rápidas (`+100d`, `+500d`) y monopolio (`sof_economy_get_auction_and_monopoly`, `sof_economy_do_auction_bid`).
   - `#184` Llave de Torneo Internacional *Furusiya* (`#168`: *Justa*, *Qabaq*, *Gran Melé* via `sof_dlc_get_furusiya_status`, `sof_dlc_do_enter_furusiya_tournament`).
   - `#185` Tarjetas de Audiencia y Decretos de Corte (`sof_court_get_court_summary`, `sof_court_get_audience_case`, `sof_court_do_resolve_audience`).
   - `#186` Gestor de Cautivos y Huéspedes *Aman* (`sof_diplomacy_get_kingdom_status`, `sof_diplomacy_do_exchange_aman_hostage`).
   - `#187` Marco contextual heráldico de señores y diplomacia de cetrería/banquetes *Hudna* (`#167`: `sof_dlc_do_host_falconry_or_banquet`).
6. **`prsnt_sof_dlc_legacy_dispatch`:**
   - `#188` Vitrina de Trofeos, Grandes Reliquias Sagradas (`#154`) y Armas de Linaje (`#165`: `sof_dlc_get_relic_status`, `sof_dlc_do_assign_relic`, `sof_dlc_get_lineage_weapon_status`, `sof_dlc_do_forge_lineage_weapon`, `sof_dlc_do_record_lineage_kill`).
   - `#189` Despacho Semanal Ejecutivo (tesoro, recomendaciones de consejero, Orden propia `#166` y medicina/San Lázaro `#163`: `sof_economy_get_weekly_projection_and_alerts`, `sof_court_get_advisor_recommendations`, `sof_court_do_execute_advisor_rec`, `sof_dlc_get_own_order_status`, `sof_dlc_do_found_own_order`, `sof_dlc_do_recruit_order_novices`, `sof_dlc_get_wound_and_lazarus_status`, `sof_dlc_do_treat_wound_or_lazarus`).
   - `#190` Línea de Tiempo, Brújula de las 4 Vías de Victoria, Crisis Final y 5 Maravillas Históricas (`#170`: `sof_campaign_get_overview`, `sof_campaign_get_victory_scores`, `sof_campaign_get_crisis_status`, `sof_campaign_do_recalculate_scores`, `sof_dlc_get_wonders_overview`, `sof_dlc_do_invest_wonder`).
