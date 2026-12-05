# Propuesta: `commoner-ascent-villages-tournaments` (Spec #6)

## Por qué

En *Sands of Faith v2.3*, la progresión desde abajo es frágil y se apoya casi únicamente en combate continuo o minas ahistoricas (`Gold mine` / `Iron mine` en slots `128`/`129`). Los torneos permiten grindeo sin control, las aldeas son poco rentables o irregulares, no existe un escalafón social acumulativo ni *fief de bourse* / *iqta*, y faltan vías aventureras honorables (escoltas de peregrinos/*Hajj*, caravanas, caza de forajidos, encargos de Órdenes Militares y expediciones de reliquias) que sostengan la campaña sin saquear aldeas.

## Qué cambia

- **Escalafón social acumulativo (`slot_sof_player_rank = 400`, niveles `1..6`):** Plebeyo, Sargento/Campeón, Titular de *Fief de Bourse*/*Iqta*, Barón, Gran Oficial de Corte y Rey/Sultán. Cada ascenso conserva todas las capacidades útiles anteriores y respeta los inicios rápidos (`$jugador_rey > 0` arranca en nivel `6`).
- **Torneos con títulos menores y patrocinio anti-grindeo:** cooldown de 30 días por ciudad, rendimientos decrecientes ante repetición acelerada, títulos honoríficos (`slot_sof_tournament_patron_title`) y ofertas de *fief de bourse*/*iqta* con renta semanal ligada a una ciudad leal.
- **Confianza de comandante y consecuencias morales:** victorias limpias elevan `slot_sof_commander_trust` y atraen voluntarios; saqueos gratuitos o asesinatos injustos elevan `slot_sof_murder_grievance_score`, bloqueando reclutamiento y provocando deserciones/descontento.
- **Gestión rentable de aldeas:** sustitución de las minas ahistoricas (`128`/`129`) por mejoras productivas medievales (Irrigación, Molino, Mercado Local, Herrería/Taller, Granero, Milicia Fortificada), política fiscal, milicia local entrenable, convivencia cultural, flujo de refugiados, pausa de 7–14 días post-saqueo y beneficio semanal neto real (`500–1.300d/sem` tras mantenimiento).
- **Tablones de contratos, progresión moderna y aventura sin saqueo (`#25–#29`, `#31`, `#35–#36`, `#77–#88`):** contratos por gremio (4 niveles), hitos con bonos tangibles, epítetos dinámicos, legados personales, mecenazgo en *Scriptorium*/*Bayt al-Hikma*, aprendizaje con maestros, arcos cortos de crisis regionales, caza de forajidos con nombre, escoltas de peregrinos/*Hajj* (`pt_sof_pool_hajj_caravan`) y caravanas de especias, rescates en ruta, expediciones/reliquias, patrullas de frontera, encargos de Órdenes Militares / Cofradías *Futuwwa*/*Ghazis*, entrega formal de prisioneros de guerra e interdicción de convoyes.
- **API desacoplada para Spec #10:** toda la lógica reside en `src/sof_villages.py` exponiendo `script_sof_villages_get_*` y `script_sof_villages_do_*` (valores en `reg0..reg10`, textos en `s0..s10`) con triggers escalonados (`24h`/`168h`), sin tocar `src/module_presentations.py`.

## Capacidades

### Nuevas capacidades
- `commoner-ascent-villages-tournaments`: escalafón social acumulativo `1..6`, torneos anti-grindeo con títulos y *fief de bourse*/*iqta*, liderazgo moral, gestión profunda de aldeas, tablones de contratos/forajidos/peregrinos/*Hajj*/expediciones/Órdenes y progresión por hitos, epítetos y legados.

## Impacto

- **Módulo nuevo:** `src/sof_villages.py` (scripts API, triggers escalonados `24h`/`168h`, menús mínimos de prueba y diálogos mínimos).
- **Constantes:** ampliación exclusiva dentro de `troop 400–409`, `troop 485–499` y `party 615–634` en `src/sof_constants.py`.
- **Ganchos mínimos:** `src/module_scripts.py`, `src/module_simple_triggers.py`, `src/module_triggers.py`, `src/module_game_menus.py` y `src/module_dialogs.py`.
- **Intactos:** `src/module_presentations.py`, índices base `0..N-1` y pools `sof_pool_*`.
