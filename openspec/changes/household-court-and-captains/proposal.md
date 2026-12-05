# Propuesta: Casa, Corte Cultural, Guarniciones, Compañeros y Capitanes (Specs #7 y #8)

## Motivación

En *Sands of Faith v2.3*, la gestión de casa y consejeros está fragmentada en los menús genéricos de Diplomacy (sin reflejar la diferencia histórica entre una corte cruzada de *Outremer* y un *Diwan* islámico), no existe un ayudante de campamento para jugadores plebeyos de Rango 1+, las patrullas/reclutadores carecen de topes sanos y control presupuestario coherente, y el sistema de compañeros presenta dos fallos críticos:
1. Los compañeros de taberna son leales al instante sin construir confianza ni vínculo progresivo.
2. El diálogo `member_fief_grant` permite otorgar feudos siendo mero vasallo (`standing >= 50`) y duplica estandartes (`val_add "$g_companions_banner_id" 0`).

Esta propuesta implementa de forma unificada las **Specs #7 (`household-advisors-and-garrisons`) y #8 (`companions-and-captains`)** del [roadmap-v2.md](../../../docs/roadmap-v2.md), desacopladas de presentaciones visuales para su integración posterior en **Spec #10**.

## Alcance

### Spec #7 — `household-advisors-and-garrisons`
- **Ayudante de Campamento (Rango 1+):** cofre portátil de campaña, forrajeo limpio sin saquear y política de raciones (Normales, Generosas, Racionadas).
- **Corte Cultural Evolutiva:** 5 grandes cargos con nomenclatura histórica según cultura (Cruzada: *Senescal, Condestable, Mariscal, Chambelán, Canciller* vs. Islámica: *Wazir, Atabeg, Hajib, Qadi, Muhtasib*) respaldados por el pool `trp_sof_pool_advisor_01..12` y salario semanal real.
- **Poderes únicos por cargo:** cada silla otorga una facultad exclusiva con cooldown de 7 días (auditoría fiscal, leva/entrenamiento de guarnición, revista de campaña, decreto diplomático e inspección de mercados).
- **Consejero Proactivo (Paz vs. Guerra):** evalúa estado bélico, liquidez, guarniciones y descontento para proponer hasta 2 acciones ejecutables mediante **Aprobar** o **Delegar**.
- **Reclutadores regionales, Guarniciones y Patrullas:** despliegue con topes sanos por rango/feudo, bloqueo durante *Freelancer*, cobro real de mantenimiento (`slot 300 = trp_player`) y guardias de seguridad `(gt, ":party_id", 0)`.
- **Audiencias de Corte (`#37`), Convivencia Cultural (`#38`) y Refugiados (`#40`):** tribunal *Cour des Bourgeois* / *Mazalim* con 4 dilemas levantinos, política de convivencia y atracción pacífica de refugiados en feudos estables.

### Spec #8 — `companions-and-captains`
- **Lealtad gradual de compañeros:** medidores de **Confianza**, **Respeto** y **Vínculo** (`slots 410–412`) que crecen por favores personales (con cooldown anti-grindeo), trato justo y victorias limpias.
- **Capitanes plebeyos con hueste propia:** nombramiento en Rango 4+ usando el pool `trp_sof_pool_captain_01..08` o compañeros con vínculo suficiente (`>= 60`), con rol táctico (*Patrulla*, *Forrajeo/Vanguardia*, *Socorro Móvil*), reparto de botín (`10–40 %`), tope sano (3–5 partidas activas) y guardia `(gt, ":party_id", 0)`.
- **Ascenso a Barón / Comendador:** exclusivo de Rango 6 (*Rey/Sultán/Gran Maestre*), corrige los bugs de `member_fief_grant` (vasallos no pueden otorgar feudos; incremento real de `$g_companions_banner_id` en `+1`) y aplica fricción diplomática manejable con nobles tradicionales.

## Restricciones técnicas

- Módulo autocontenido `src/sof_court.py` enlazado en 1 línea desde `module_scripts.py`, `module_simple_triggers.py`, `module_triggers.py`, `module_game_menus.py` y `module_dialogs.py`.
- Slots exclusivos: `troop 410–424` y `faction 235–249` en `src/sof_constants.py`.
- **Cero cambios** en `src/module_presentations.py`, índices base `0..N-1` y pools reservados.
- Triggers escalonados (`24h`/`168h`), nunca `try_for_parties` frecuentes.
