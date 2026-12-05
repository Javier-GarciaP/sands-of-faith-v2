# Diseño Técnico: `campaign-acts-endgame-and-cinematics` (Spec #11)

## Contexto

La Spec #11 cierra el ciclo jugable de *Sands of Faith V2* unificando el avance de las Specs #3–#9 bajo una progresión en 4 Actos, selector Campaña/Sandbox, 4 Vías de Victoria, Crisis Final, crónicas/manuscritos iluminados, rumores vivos, música dinámica y ganchos de voces `.ogg`.

Toda la lógica se encapsula en `src/sof_campaign.py` siguiendo exactamente el patrón modular de `src/sof_diplomacy.py` y `src/sof_sieges.py`, con enlaces en 1 línea en `src/module_scripts.py`, `src/module_simple_triggers.py`, `src/module_triggers.py`, `src/module_game_menus.py` y `src/module_dialogs.py`.

## Mapeo Declarado a Spec #10 (`docs/ui-rules-v2.md`)

La API de `src/sof_campaign.py` alimenta dos pantallas maestras del estándar oscuro *Bannerlord* (`1000x750`):

1. **Pantalla Maestra 2 — `Mapa de Campaña Despejado` (Píldora superior-centro):**
   - Indicador de Acto actual (`Acto I–IV`), modo (`Narrativa` / `Sandbox`) y alerta de Crisis Final mediante `script_sof_campaign_get_overview`, `script_sof_campaign_get_crisis_status` y `script_sof_campaign_get_audio_state`.
   - Acción de alternancia de modo (`script_sof_campaign_do_set_mode`) y actualización musical (`script_sof_campaign_do_update_music`).
2. **Pantalla Maestra 5 — `Diplomacia, Dinastía y Tablero de Némesis` (Pestaña `Victoria`):**
   - Las **4 barras finas de progreso (`0..100`)** de las 4 Vías de Victoria (Militar, Económica, Diplomática, Legado/Dinastía) alimentadas por `script_sof_campaign_get_victory_scores` y `script_sof_campaign_do_recalculate_scores`.
   - Tarjeta de **Progresión de Acto y Crisis Final** (requisitos del siguiente Acto, fase/fuerza/plazo de Crisis y botones de contramedida o reclamación de victoria) alimentada por `script_sof_campaign_get_act_requirements`, `script_sof_campaign_get_crisis_status`, `script_sof_campaign_do_trigger_crisis`, `script_sof_campaign_do_crisis_countermeasure` y `script_sof_campaign_do_claim_victory`.
   - Visor de **Manuscritos Iluminados / Crónica y Rumores** alimentado por `script_sof_campaign_get_chronicle_entry`, `script_sof_campaign_do_trigger_chronicle`, `script_sof_campaign_get_living_rumor`, `script_sof_campaign_do_advance_rumor_queue` y `script_sof_campaign_do_dispatch_voice_hook`.

## Registro Exclusivo de Slots en `src/sof_constants.py`

Se utilizan exclusivamente los **Faction slots `280..299`** (almacenados en `fac_player_supporters_faction`), respetando las reglas de prefijo de `tools/verify_baseline_fixes.py`:

- **Reutilizados (`280..285`):**
  - `280` `slot_sof_campaign_act` (`1..4`)
  - `281` `slot_sof_victory_military_score` (`0..100`)
  - `282` `slot_sof_victory_economic_score` (`0..100`)
  - `283` `slot_sof_victory_diplomatic_score` (`0..100`)
  - `284` `slot_sof_victory_legacy_score` (`0..100`)
  - `285` `slot_sof_final_crisis_state` (`0..5`)
- **Nuevos (`286..299`, prefijo `slot_sof_faction_`):**
  - `286` `slot_sof_faction_campaign_mode` (`0=Narrativa, 1=Sandbox`)
  - `287` `slot_sof_faction_act_rewards_mask` (bitmask de recompensas de Acto entregadas)
  - `288` `slot_sof_faction_crisis_phase` (`0..4`)
  - `289` `slot_sof_faction_crisis_start_day`
  - `290` `slot_sof_faction_crisis_deadline_day` (`0` en Sandbox)
  - `291` `slot_sof_faction_crisis_strength` (`0..100`)
  - `292` `slot_sof_faction_crisis_target_center` (`p_town_6` Jerusalén o capital)
  - `293` `slot_sof_faction_victory_achieved_type` (`0..4`)
  - `294` `slot_sof_faction_victory_achieved_day`
  - `295` `slot_sof_faction_chronicle_entries_mask` (bitmask de manuscritos desbloqueados)
  - `296` `slot_sof_faction_last_chronicle_id` (`1..10`)
  - `297` `slot_sof_faction_rumor_queue_index` (índice rotativo de rumores vivos)
  - `298` `slot_sof_faction_music_situation_id` (`1..6`)
  - `299` `slot_sof_faction_voice_hook_id` (`0..6`, gancho `.ogg` ElevenLabs)

## Contrato Completo de Scripts API (`src/sof_campaign.py`)

- **Consultas (`7`):**
  1. `script_sof_campaign_get_overview`
  2. `script_sof_campaign_get_victory_scores`
  3. `script_sof_campaign_get_act_requirements`
  4. `script_sof_campaign_get_crisis_status`
  5. `script_sof_campaign_get_chronicle_entry`
  6. `script_sof_campaign_get_living_rumor`
  7. `script_sof_campaign_get_audio_state`
- **Acciones (`13`):**
  1. `script_sof_campaign_do_init_world`
  2. `script_sof_campaign_do_set_mode`
  3. `script_sof_campaign_do_recalculate_scores`
  4. `script_sof_campaign_do_evaluate_act_progression`
  5. `script_sof_campaign_do_trigger_crisis`
  6. `script_sof_campaign_do_crisis_countermeasure`
  7. `script_sof_campaign_do_claim_victory`
  8. `script_sof_campaign_do_trigger_chronicle`
  9. `script_sof_campaign_do_advance_rumor_queue`
  10. `script_sof_campaign_do_update_music`
  11. `script_sof_campaign_do_dispatch_voice_hook`
  12. `script_sof_campaign_do_daily_tick`
  13. `script_sof_campaign_do_weekly_tick`

## Rendimiento y Seguridad del Motor

- **Cero `try_for_parties` frecuentes:** únicamente `simple_triggers` escalonados a `24h` (recalcular puntajes, evaluar Acto, avanzar Crisis) y `168h` (rotar cola de rumores vivos y sincronizar música contextual), iterando solo rangos acotados (`centers_begin..centers_end`, `fac_kingdom_1..fac_kingdoms_end` y pool de 16 herederos).
- **Cero cambios en `src/module_presentations.py`:** pruebas funcionales mediante submenú mínimo `mnu_sof_campaign_camp_hub` en `mnu_camp` y opción de rumores vivos en `tavernkeeper_talk`.
