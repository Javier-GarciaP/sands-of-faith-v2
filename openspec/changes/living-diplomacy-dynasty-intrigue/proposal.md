# Propuesta: `living-diplomacy-dynasty-intrigue` (Spec #9)

## Resumen

Implementar el Pilar 6 del roadmap de *Sands of Faith V2* (**Diplomacia Viva, Dinastía vs. Capítulos de Órdenes Militares, Intriga Encubierta y Mundo Reactivo del Levante**), cubriendo los bloques `#26–#30` y las mecánicas `#14–#17`, `#19–#24`, `#39/#96/#97`, `#41–#42` de `docs/roadmap-v2.md`.

## Problema y Motivación

En *Sands of Faith v2.3*, la diplomacia se reduce a pactos automatizados sin memoria ni fatiga de guerra real, no existen herederos ni envejecimiento/tutoría, las Órdenes Militares (Templarios y Hospitalarios) carecen de su gobierno histórico por Elección de Capítulo, y el espionaje/intriga (agentes, sabotaje, secuestros con consecuencias reales, tratos con Masyaf) es inexistente.

## Alcance

1. **Diplomacia viva y vías no violentas:** treguas *hudna* (30–40 días mínimos), fatiga de guerra dinámica, alianzas por interés (personalidad `slot 52`, honor, fatiga), embargos comerciales y contrabando (`#21`), arbitraje *Sulh* (`#15`), patronazgo *Waqf* / hospitales (`#14`), regalos culturales (`#17`), peticiones al Patriarcado Latino / *Ulemas* (`#20`), huéspedes de honor *Aman* (`#24`), asilo político (`#22`), embajadas externas de Bizancio/Venecia-Roma/Bagdad y cartas de franquicia (`#41`, `#16`), rivalidad Órdenes vs. Comunas (`#42`) y eventos dinámicos del Levante (`#39/#96/#97`).
2. **Asimetría Dinastía vs. Capítulos de Órdenes Militares:**
   - Reinos seculares (`fac_kingdom_1, 2, 3, 6` y facción del jugador secular): herederos en `trp_sof_pool_heir_01..16`, envejecimiento, tutoría, designación y bodas dinásticas.
   - Órdenes Militares (`fac_kingdom_4` Templarios y `fac_kingdom_5` Hospitalarios): sin bodas dinásticas ni princesas; gobierno por **Elección de Capítulo y votos de Comendadores** (`trp_sof_pool_chapter_knight_01..12`).
3. **Intriga abierta, Espionaje y Masyaf:** red de agentes (`trp_sof_pool_agent_01..16`), inteligencia económica (`#23`) y militar, contrainteligencia creciente, sabotaje de suministros, secuestro/rescate con cooldown 30–60 días y consecuencias de honor/relación (respetando asimetría de Órdenes), fomentar traiciones con inmunidad post-defección, y tratos con Masyaf / *Hashashin* (`#19`, incluyendo la "daga en la almohada").
4. **Arquitectura desacoplada de UI:** toda la lógica reside en `src/sof_diplomacy.py` exponiendo scripts `script_sof_diplomacy_get_*` y `script_sof_diplomacy_do_*`, con triggers escalonados (`24h`/`168h`), sin tocar `src/module_presentations.py`.

## Criterios de Aceptación

- `src/sof_constants.py` usa exclusivamente `troop 425–439`, `faction 220–234` (reutilizando `220–224` sin colisionar con `225–228`) y `faction 250–264`.
- Cero modificaciones en `src/module_presentations.py` y cero alteraciones en índices base `0..N-1` ni pools base.
- `python3 tools/build.py` genera los 32 `.txt` sin errores y `python3 tools/verify_baseline_fixes.py` devuelve `OK`.
