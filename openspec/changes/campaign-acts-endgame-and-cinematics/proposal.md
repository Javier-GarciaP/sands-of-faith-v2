# Propuesta: `campaign-acts-endgame-and-cinematics` (Spec #11)

## Resumen

Implementar la capa de campaña estructurada y cierre épico (*Endgame*) de *Sands of Faith V2* (**Progresión en 4 Actos, Selector Campaña Narrativa vs. Sandbox, 4 Vías de Victoria, Crisis Final, Cinemáticas 3D in-engine, Manuscritos Iluminados, Rumores Vivos, Música Dinámica y Ganchos de Voces `.ogg`**), completando la Spec #11 de `docs/roadmap-v2.md`.

## Problema y Motivación

En *Sands of Faith v2.3*, la campaña carece de arcos narrativos claros, de metas alternativas a la conquista total y de un clímax final que dé sentido a las mecánicas acumuladas en Specs #3–#9 (batallas, asedios, banca, ascenso plebeyo, corte, capitanes, diplomacia y dinastía). Tampoco existe distinción entre una campaña guiada con Crisis Final y un modo Sandbox libre, ni una capa unificada de crónicas, rumores dinámicos y música por momento histórico.

## Alcance

1. **Selector Campaña Narrativa vs. Sandbox:** configurable desde el inicio o el campamento; en Sandbox se desactivan los vencimientos obligatorios de Crisis Final conservando hitos, Actos y victorias opcionales.
2. **Progresión en 4 Actos (Actos I–IV):** evaluación automática por renombre, rango social (`slot_sof_player_rank`), feudos propios, riqueza acumulada y días de campaña, con transiciones narrativas, recompensas únicas y eventos de Acto.
3. **4 Vías de Victoria (Militar, Económica, Diplomática, Legado/Dinastía):** cálculo real `0..100` en `slot_sof_victory_*` (`281–284`) leyendo slots ya implementados en Specs #3–#9 (centros propios, victorias de crónica, banca Templaria/*Hawala*, talleres/fondacos, alianzas/*hudna*, *waqf*/clero, legado personal, hitos, tratados, herederos y votos de Capítulo).
4. **Crisis Final:** activación al alcanzar el Acto IV o superar el umbral de victoria (coalición/invasión decisiva por Jerusalén o el Levante), fases de resistencia, contramedidas (militares, diplomáticas y logísticas) y resolución de victoria/epílogo.
5. **Cinemáticas 3D in-engine, manuscritos iluminados, rumores vivos, música dinámica y ganchos de voces `.ogg`:** scripts reutilizables para disparar manuscritos/crónicas por Acto y evento clave, cola de rumores dinámicos en tabernas y campamento, selector de situación musical por Acto/Crisis y ganchos preparados para la capa posterior opcional de voces ElevenLabs (`.ogg`, sin requerir archivos de audio nuevos).
6. **Arquitectura desacoplada de UI:** toda la lógica vive en `src/sof_campaign.py` exponiendo `script_sof_campaign_get_*` y `script_sof_campaign_do_*` (`reg0..reg10`, `s0..s10`) con triggers escalonados (`24h`/`168h`), sin tocar `src/module_presentations.py`.

## Criterios de Aceptación

- `src/sof_constants.py` utiliza exclusivamente `faction 280–299` (reutilizando `280–285` y usando prefijo `slot_sof_faction_` en `286–299`).
- Cero modificaciones en `src/module_presentations.py` y cero alteraciones en índices base `0..N-1` ni pools base.
- `python3 tools/build.py` y `python3 tools/verify_baseline_fixes.py` (tanto en `build/` como en `module/`) terminan con `OK` sin errores.
