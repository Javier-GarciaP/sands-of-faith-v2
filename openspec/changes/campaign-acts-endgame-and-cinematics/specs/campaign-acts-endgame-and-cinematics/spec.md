# Especificación: `campaign-acts-endgame-and-cinematics` (Spec #11)

## Requisitos Funcionales

### RF-1: Selector Campaña Narrativa vs. Sandbox
- El jugador puede alternar en cualquier momento entre **Campaña Narrativa** (`SOF_CAMPAIGN_MODE_NARRATIVE = 0`, valor por defecto) y **Modo Sandbox** (`SOF_CAMPAIGN_MODE_SANDBOX = 1`) mediante `script_sof_campaign_do_set_mode`.
- En **Modo Sandbox**, los vencimientos obligatorios por reloj de la Crisis Final quedan desactivados (`slot_sof_faction_crisis_deadline_day = 0`), manteniendo intactos los Actos, crónicas, rumores y el cálculo de las 4 Vías de Victoria.

### RF-2: Progresión Automática en 4 Actos (Acto I–IV)
- La campaña progresa monotónicamente de Acto I a Acto IV (`slot_sof_campaign_act` en `fac_player_supporters_faction`):
  - **Acto I (*El Camino del Peregrino*):** inicio de campaña.
  - **Acto II (*Estandartes en el Levante*):** `rank >= 2` o `renown >= 150` o `wealth >= 15.000d` o `day >= 30`.
  - **Acto III (*Tronos de Arena y Sangre*):** `rank >= 4` o `centros_propios >= 1` o `renown >= 450` o `max_victory_score >= 45` o `day >= 120`.
  - **Acto IV (*El Juicio de Tierra Santa*):** `rank >= 5` o `centros_propios >= 3` o `renown >= 900` o `max_victory_score >= 70` o `day >= 240`.
- Cada transición entrega recompensas únicas controladas por bitmask (`slot_sof_faction_act_rewards_mask`), desbloquea el manuscrito del Acto y actualiza la música dinámica.

### RF-3: 4 Vías de Victoria Reales (`0..100`)
- `script_sof_campaign_do_recalculate_scores` lee datos reales de Specs #3–#9 y persiste `0..100` en `281..284`:
  - **Militar (`281`):** centros propios, posesión de Jerusalén (`p_town_6`), victorias en crónica (`slot_sof_battle_chronicle_wins`), rango y renombre.
  - **Económica (`282`):** oro en mano + depósito Templario (`slot_sof_bank_deposit`) + saldo *Hawala* (`slot_sof_hawala_balance`), sello mercantil (`slot_sof_merchant_seal_tier`), solvencia crediticia (`slot_sof_credit_rating`) y almacenes/fondacos/talleres activos.
  - **Diplomática (`283`):** alianzas y treguas *hudna* vigentes, relaciones altas con reinos, patronazgo *Waqf*, influencia clerical, embajadas externas y honor personal.
  - **Legado / Dinastía (`284`):** rango social, legado personal (`slot_sof_personal_legacy`), hitos (`slot_sof_milestone_flags`), tratados eruditos (`slot_sof_scholar_treatise_flags`), herederos activos (`trp_sof_pool_heir_*`) y votos de Capítulo en Órdenes Militares (`slot_sof_faction_chapter_votes`).

### RF-4: Crisis Final y Epílogo de Victoria
- Al llegar al Acto IV o superar `75/100` en cualquier vía de victoria:
  - En modo Narrativo, se activa la **Crisis Final** (coalición decisiva por Jerusalén `p_town_6` o plaza clave del jugador), transitando por fases (`Aviso -> Invasión -> Asedio -> Contraofensiva -> Victoria`) con fuerza `0..100` y plazo en días.
  - El jugador puede ejecutar contramedidas (`Militar`, `Diplomática`, `Logística`) mediante `script_sof_campaign_do_crisis_countermeasure` para desgastar la coalición y alcanzar `SOF_CRISIS_VICTORY`.
- Al alcanzar `100/100` en una vía (o superar la Crisis Final con cualquier vía `>= 85`), `script_sof_campaign_do_claim_victory` registra la victoria y dispara el epílogo iluminado correspondiente.

### RF-5: Manuscritos Iluminados, Cinemáticas 3D in-engine, Rumores Vivos, Música y Gancho de Voces
- `script_sof_campaign_do_trigger_chronicle` y `script_sof_campaign_get_chronicle_entry` gestionan 10 crónicas/manuscritos (Actos I–IV, Crisis y 4 Epílogos) con metadatos de escena 3D in-engine.
- `script_sof_campaign_get_living_rumor` y `script_sof_campaign_do_advance_rumor_queue` proveen rumores contextuales en tabernas (`tavernkeeper_talk`) y campamento (`mnu_sof_campaign_camp_hub`).
- `script_sof_campaign_do_update_music` selecciona la situación musical y pista de `module_music.py` acorde al Acto o la Crisis.
- `script_sof_campaign_do_dispatch_voice_hook` registra y prepara los identificadores lógicos `.ogg` para la futura capa opcional de voces ElevenLabs, reproduciendo un aviso sonoro base (`snd_quest_completed` / `snd_vhorn_f`) sin exigir archivos `.ogg` externos.

## Restricciones Técnicas

- Exclusividad de slots: `faction 280–299` en `src/sof_constants.py` (prefijo `slot_sof_faction_` para `286–299`).
- Rendimiento: solo triggers escalonados a `24h` y `168h`; prohibido `try_for_parties` frecuente.
- Cero cambios en `src/module_presentations.py`.
