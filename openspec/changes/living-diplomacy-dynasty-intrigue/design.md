# Diseño Técnico: `living-diplomacy-dynasty-intrigue` (Spec #9)

## Contexto

La Spec #9 implementa la diplomacia viva, la asimetría histórica entre Dinastías Seculares y Capítulos de Órdenes Militares, la red de espionaje/intriga y Masyaf, así como los eventos geopolíticos del Levante (`#14–#17`, `#19–#24`, `#39/#96/#97`, `#41–#42` de `docs/roadmap-v2.md`).

Toda la lógica se encapsula en `src/sof_diplomacy.py` siguiendo exactamente el patrón modular de `src/sof_villages.py`, con concatenación en 1 línea en `src/module_scripts.py`, `src/module_simple_triggers.py`, `src/module_triggers.py`, `src/module_game_menus.py` y `src/module_dialogs.py`.

## Mapeo Declarado a Spec #10 (`docs/ui-rules-v2.md`)

Toda la API de `src/sof_diplomacy.py` se integra en la **Pantalla Maestra 5: `Diplomacia, Dinastía y Tablero de Némesis`** (estilo *Bannerlord* oscuro pulido, lienzo `1000x750`):

- **Pestaña `Reinos`:**
  - Lista izquierda (`38%`) de reinos con relación, estado (*Hudna* / *En Guerra* / *Paz*), fatiga de guerra y tipo de gobierno alimentada por `script_sof_diplomacy_get_kingdom_status` y `script_sof_diplomacy_get_alliance_evaluation`.
  - Panel de acciones diplomáticas (*Hudna*, Alianza por interés, Embargo/Contrabando, Arbitraje *Sulh*, Patronazgo *Waqf*, Regalos culturales, Clero/*Ulemas*, Huéspedes *Aman*, Asilo, Embajadas externas y Órdenes vs. Comunas) alimentado por `script_sof_diplomacy_do_propose_hudna`, `script_sof_diplomacy_do_negotiate_alliance`, `script_sof_diplomacy_do_set_embargo`, `script_sof_diplomacy_do_sulh_arbitration`, `script_sof_diplomacy_do_waqf_patronage`, `script_sof_diplomacy_do_send_cultural_gift`, `script_sof_diplomacy_do_clergy_petition`, `script_sof_diplomacy_do_exchange_aman_hostage`, `script_sof_diplomacy_do_grant_exile_asylum`, `script_sof_diplomacy_do_external_embassy`, `script_sof_diplomacy_do_set_order_commune_stance` y `script_sof_diplomacy_get_levant_event_status`.
- **Pestaña `Dinastía / Capítulo`:**
  - Vista adaptativa según asimetría histórica alimentada por `script_sof_diplomacy_get_dynasty_or_chapter_status` y `script_sof_diplomacy_get_heir_details`:
    - *Reinos Seculares (`fac_kingdom_1, 2, 3, 6`):* árbol de herederos (`trp_sof_pool_heir_01..16`), edad, tutoría y bodas dinásticas (`script_sof_diplomacy_do_spawn_heir`, `script_sof_diplomacy_do_assign_heir_tutor`, `script_sof_diplomacy_do_arrange_dynastic_marriage`).
    - *Órdenes Militares (`fac_kingdom_4, 5`):* tablero de Elección de Capítulo y votos de Comendadores (`trp_sof_pool_chapter_knight_01..12`) con `script_sof_diplomacy_do_chapter_vote_campaign`.
- **Pestaña `Némesis e Intriga`:**
  - Se integra junto a la ficha de Némesis de Spec #3 (`script_sof_battles_get_nemesis_info`), aportando red de agentes (`trp_sof_pool_agent_01..16`), espionaje económico/militar, contrainteligencia, sabotaje, secuestros/rescates, fomento de traiciones y tratos con Masyaf / *Hashashin* mediante `script_sof_diplomacy_get_intrigue_overview`, `script_sof_diplomacy_get_agent_details`, `script_sof_diplomacy_do_deploy_agent`, `script_sof_diplomacy_do_covert_operation` y `script_sof_diplomacy_do_masyaf_deal`.

## Registro Exclusivo de Slots en `src/sof_constants.py`

Se respetan estrictamente los rangos asignados a Spec #9 y las reglas de prefijo de `tools/verify_baseline_fixes.py`:

- **Troop slots `425..439` (sin prefijos `party`/`faction`):**
  - Existentes reutilizados: `425` (`slot_sof_dynasty_parent_id`), `426` (`slot_sof_dynasty_age`), `427` (`slot_sof_dynasty_tutor_id`), `428` (`slot_sof_dynasty_education_focus`), `433` (`slot_sof_heir_designated`), `434` (`slot_sof_succession_generation`).
  - Nuevos: `435` (`slot_sof_dynasty_betrothed_id`), `436` (`slot_sof_chapter_vote_weight`), `437` (`slot_sof_agent_state`), `438` (`slot_sof_agent_target_faction`), `439` (`slot_sof_intrigue_cooldown_day`).
- **Faction slots `220..234` (prefijo `slot_sof_faction_`):**
  - Existentes reutilizados: `220` (`slot_sof_faction_war_exhaustion`), `221` (`slot_sof_faction_hudna_until_day`), `222` (`slot_sof_faction_embargo_target`), `224` (`slot_sof_faction_embassy_flags`). *(No se modifican `225..228` de Spec #5).*
  - Nuevos: `229` (`slot_sof_faction_alliance_target`), `230` (`slot_sof_faction_waqf_patronage`), `231` (`slot_sof_faction_clergy_influence`), `232` (`slot_sof_faction_aman_hostage_trp`), `233` (`slot_sof_faction_sulh_cooldown_day`), `234` (`slot_sof_faction_levant_event_id`).
- **Faction slots `250..264` (prefijo `slot_sof_faction_`):**
  - Existentes reutilizados: `250` (`slot_sof_faction_counterintel_alert`), `251` (`slot_sof_faction_masyaf_relation`), `252` (`slot_sof_faction_holy_war_relic`).
  - Nuevos: `253` (`slot_sof_faction_kidnap_cooldown_day`), `254` (`slot_sof_faction_kidnap_captive_trp`), `255` (`slot_sof_faction_sabotage_supply_days`), `256` (`slot_sof_faction_spy_econ_intel`), `257` (`slot_sof_faction_spy_mil_intel`), `258` (`slot_sof_faction_defection_immunity_day`), `259` (`slot_sof_faction_chapter_election_day`), `260` (`slot_sof_faction_chapter_grandmaster_cand`), `261` (`slot_sof_faction_exile_asylum_count`), `262` (`slot_sof_faction_order_commune_stance`), `263` (`slot_sof_faction_levant_event_until_day`), `264` (`slot_sof_faction_hashashin_immunity_day`).

## Contrato Completo de Scripts API (`src/sof_diplomacy.py`)

- **Consultas (`7`):**
  1. `script_sof_diplomacy_get_kingdom_status`
  2. `script_sof_diplomacy_get_dynasty_or_chapter_status`
  3. `script_sof_diplomacy_get_heir_details`
  4. `script_sof_diplomacy_get_intrigue_overview`
  5. `script_sof_diplomacy_get_agent_details`
  6. `script_sof_diplomacy_get_levant_event_status`
  7. `script_sof_diplomacy_get_alliance_evaluation`
- **Acciones (`21`):**
  1. `script_sof_diplomacy_do_init_world`
  2. `script_sof_diplomacy_do_propose_hudna`
  3. `script_sof_diplomacy_do_negotiate_alliance`
  4. `script_sof_diplomacy_do_set_embargo`
  5. `script_sof_diplomacy_do_sulh_arbitration`
  6. `script_sof_diplomacy_do_waqf_patronage`
  7. `script_sof_diplomacy_do_send_cultural_gift`
  8. `script_sof_diplomacy_do_clergy_petition`
  9. `script_sof_diplomacy_do_exchange_aman_hostage`
  10. `script_sof_diplomacy_do_grant_exile_asylum`
  11. `script_sof_diplomacy_do_external_embassy`
  12. `script_sof_diplomacy_do_set_order_commune_stance`
  13. `script_sof_diplomacy_do_spawn_heir`
  14. `script_sof_diplomacy_do_assign_heir_tutor`
  15. `script_sof_diplomacy_do_arrange_dynastic_marriage`
  16. `script_sof_diplomacy_do_chapter_vote_campaign`
  17. `script_sof_diplomacy_do_deploy_agent`
  18. `script_sof_diplomacy_do_covert_operation`
  19. `script_sof_diplomacy_do_masyaf_deal`
  20. `script_sof_diplomacy_do_daily_tick`
  21. `script_sof_diplomacy_do_weekly_tick`

## Rendimiento y Seguridad del Motor

- **Cero `try_for_parties` frecuentes:** únicamente `simple_triggers` escalonados a `24h` y `168h` iterando las 6 facciones (`fac_kingdom_1..fac_kingdoms_end`) y los pools acotados de tropas (`16` herederos, `12` comendadores, `16` agentes).
- **Cero cambios en `src/module_presentations.py`:** las pruebas funcionales se exponen mediante un submenú ligero en `mnu_camp` (`camp_sof_diplomacy`) y una entrada mínima en `lord_talk`.
