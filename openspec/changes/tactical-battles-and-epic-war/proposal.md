# Propuesta: Batallas Tácticas Avanzadas y Guerra Épica (`tactical-battles-and-epic-war` — Spec #3)

## Resumen
Implementar el **Pilar 2 (Spec #3)** de *Sands of Faith V2*: reparar los fallos críticos de combate de la base v2.3 (*spear bracing*, conflicto de tecla en `shield_bash`, asimetría de oleadas atacante/defensor, remapeo cultural de IA para las 6 facciones de SoF) y añadir las mecánicas tácticas históricas del Levante del siglo XII (*La Boîte*, *Muro de Lanzas*, *Karr wa-Farr*, lluvia de flechas sincronizada, retirada con retaguardia/bagaje/refugio, columnas de socorro en vivo, parlamento y duelo de campeones, suministros de agua/forraje, clima/terreno *khamsin*/calor/noche/*wadis*/vados, doctrinas, captura de estandartes, fatiga/relevo, Némesis, veteranos nombrados, guías beduinos/turcopolos, fervor religioso, *Scouting* y crónica militar).

## Motivación
La auditoría de `v2.3` reveló que varias características tácticas heredadas de PBOD estaban rotas o desalineadas con las 6 facciones históricas del mod, y que las batallas carecían de logística de desierto, tácticas levantinas reales y consecuencias persistentes (Némesis, estandartes, crónica). Además, todas las acciones y consultas deben quedar expuestas como una API de scripts limpia para que **Spec #10** las conecte a la **Rueda Radial de 8 segmentos** y al **HUD Táctico / Mapa** sin conflictos de merge.

## Alcance
- **Reparación de combate base:** activar `Papas_Community_Animations.brf` en `module/module.ini`, corregir `order_sp_brace_begin_end` (modo Astas + `set_fixed_point_multiplier(100)`), clasificar agentes al nacer (`weapon_use_classify_agent`), desconflictar `$key_special_3` (`shield_bash`), igualar oleadas atacante/defensor en `lead_charge` y remapear IA a las 6 facciones reales de SoF.
- **Módulo dedicado `src/sof_battles.py`:** toda la lógica de formaciones, órdenes, clima/terreno, suministros, socorro, parlamento/duelo, doctrinas, estandartes, fatiga, Némesis, veteranos, guías, fervor, reconocimiento y crónica.
- **Slots exclusivos:** `troop 440–454`, `party 600–614`, `party 690–699` en `src/sof_constants.py`.
- **Pools reservados reutilizados:** `trp_sof_pool_nemesis_01..24`, `pt_sof_pool_relief_column`, `itm_sof_pool_trophy_01..20`, `scn_sof_pool_bridge_ford`.
- **Sin presentaciones complejas:** prohibido tocar `src/module_presentations.py`; solo accesos temporales de prueba en `mnu_camp`, `mnu_simple_encounter` y `lord_talk`.

## Fuera de alcance
- Presentaciones visuales finales del HUD táctico, Rueda Radial y barra del mapa (corresponden a **Spec #10**).
- Asedios avanzados y combate naval (corresponden a **Spec #4**).
