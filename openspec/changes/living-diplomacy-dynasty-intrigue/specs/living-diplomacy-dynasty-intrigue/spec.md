# Especificación Funcional: `living-diplomacy-dynasty-intrigue` (Spec #9)

## Requisito 1 — Diplomacia Viva y Vías No Violentas

- **Treguas *hudna* y fatiga de guerra:** cada reino acumula fatiga de guerra (`0..100`) en conflictos prolongados y la reduce en paz o durante una *hudna*. Una *hudna* negociada exige duración mínima de `30–40` días y firma paz efectiva si había guerra abierta.
- **Alianzas por interés real:** ninguna alianza es automática; se evalúa la personalidad del gobernante (`slot 52`), la relación, el honor del jugador y la fatiga de guerra, calculando también el riesgo de traición en crisis.
- **Embargos y contrabando (`#21`):** el jugador puede decretar o respetar un embargo comercial contra una facción rival (ganando favor religioso/diplomático) o romperlo mediante contrabando clandestino (alto ingreso en denares, riesgo de alerta y pérdida de honor).
- **Mediación *Sulh* (`#15`), Patronazgo *Waqf* (`#14`) y Regalos Culturales (`#17`):** acciones no violentas que otorgan legitimidad, honor, relación y favores contables (`slot_sof_accounting_favors`), con cooldowns para evitar explotación.
- **Clero y *Ulemas* (`#20`), Huéspedes *Aman* (`#24`) y Asilo (`#22`):** peticiones ante el Patriarcado Latino o *Ulemas* (arbitraje de paz, levantar embargo, legitimación), intercambio de huéspedes de honor para estabilizar pactos y acogida de exiliados políticos.
- **Embajadas externas (`#41`, `#16`), Órdenes vs. Comunas (`#42`) y Eventos del Levante (`#39/#96/#97`):** acuerdos con Bizancio, Venecia/Roma y Bagdad; postura ante la rivalidad comercial Órdenes-Comunas; y eventos periódicos rotativos (Flota Cruzada, Columna Oriental, Terremoto en Siria, Plaga de Langostas, Gran Caravana *Hajj*).

## Requisito 2 — Asimetría Dinastía vs. Capítulos de Órdenes Militares

- **Reinos seculares (`fac_kingdom_1, 2, 3, 6` y facción secular del jugador):**
  - Generación de herederos en el pool `trp_sof_pool_heir_01..16` ligados al jugador/cónyuge (`slot 30`).
  - Envejecimiento periódico en campaña, asignación de tutor y enfoque educativo (Marcial, Diplomacia, Administración, Intriga), designación de heredero principal y bodas dinásticas con otros reinos seculares.
- **Órdenes Militares (`fac_kingdom_4` Templarios, `fac_kingdom_5` Hospitalarios):**
  - Bloqueo explícito de bodas dinásticas, generación de herederos dinásticos para la Orden y secuestro de princesas.
  - Sistema de **Elección de Capítulo** con los 12 Comendadores del pool `trp_sof_pool_chapter_knight_01..12` (6 Templarios, 6 Hospitalarios), cada uno con peso de voto (`1..5`), campaña de apoyos y resolución periódica del Capítulo.

## Requisito 3 — Intriga Abierta, Espionaje y Masyaf

- **Red de agentes (`trp_sof_pool_agent_01..16`):** reclutamiento y despliegue con roles diferenciados (Espionaje Económico `#23`, Militar, Contrainteligencia, Sabotaje).
- **Contrainteligencia creciente:** cada operación encubierta eleva la alerta del reino objetivo (`slot_sof_faction_counterintel_alert`), incrementando el riesgo de captura del agente.
- **Operaciones encubiertas:** sabotaje de suministros de campaña, secuestro y rescate/chantaje de lores o princesas (respetando asimetría de Órdenes, costo en oro, cooldown `30–60` días por reino y penalización severa de honor), y fomento de traiciones respetando inmunidad post-defección.
- **Masyaf / *Hashashin* (`#19`):** relación dedicada (`slot_sof_faction_masyaf_relation`) que habilita compra de inteligencia diplomática, inmunidad temporal y la táctica de la "daga en la almohada" para forzar retirada o tregua sin asesinato.

## Requisito 4 — Rendimiento, Integración UI y Restricciones

- Cero `try_for_parties` frecuentes: únicamente `simple_triggers` a `24h` y `168h` iterando rangos acotados de facciones y pools.
- Toda consulta y acción expuesta vía `script_sof_diplomacy_get_*` y `script_sof_diplomacy_do_*` con retornos en `reg0..reg10` y `s0..s10`.
- Cero cambios en `src/module_presentations.py`; pruebas funcionales expuestas mediante entradas mínimas en `mnu_camp` y `lord_talk`.
