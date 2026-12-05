# Propuesta: DLC *Sangre, Honor y Legado de Outremer* (Spec #12)

## Resumen
Implementar en un módulo aislado (`src/sof_dlc.py`) las **20 mecánicas épicas del DLC (`#151–#170`)** definidas en `docs/roadmap-v2.md`, reutilizando estrictamente los pools reservados `sof_pool_*` y los rangos de slots ya asignados en `src/sof_constants.py` sin alterar índices base v2.3 ni tocar `src/module_presentations.py`.

## Motivación
Las Specs #3–#9 y #11 cubren el núcleo jugable de *Sands of Faith V2*. El Pilar 9 (*Sangre, Honor y Legado de Outremer*) añade la capa de alto impacto emocional, táctico y de legado de largo plazo: escolta personal juramentada, eventos heroicos en vivo, pactos de traición al toque de cuerno, Grandes Reliquias físicas, rivalidad caballeresca *Enemigo Digno*, brulotes incendiarios, guerra psicológica en asedios, rescate de aldeas, Juicio por Combate, votos solemnes, emboscadas *Fida'i*, infiltración urbana real, medicina de campaña y Orden de San Lázaro, motines pos-asedio, armas de linaje, fundación de Orden Militar/*Ribat* propia, cetrería/banquetes de tregua, torneo internacional *Furusiya*, sucesión dinástica jugable y las 5 Maravillas Históricas de Tierra Santa.

## Alcance
- **Nuevo módulo:** `src/sof_dlc.py` exportando `SOF_DLC_SCRIPTS`, `SOF_DLC_SIMPLE_TRIGGERS`, `SOF_DLC_TRIGGERS`, `SOF_DLC_MENUS` y `SOF_DLC_DIALOGS`.
- **Constantes y slots:** completar constantes simbólicas y huecos libres exclusivos del DLC en `src/sof_constants.py` (`troop 477–484` y `faction 269–279` con prefijo `slot_sof_faction_`).
- **Enlace mínimo:** 1 línea por archivo en `module_scripts.py`, `module_triggers.py`, `module_simple_triggers.py`, `module_game_menus.py` y `module_dialogs.py`, más entrada temporal de prueba en `mnu_camp` y llamada de inicialización en `game_start`.
- **Cero UI final:** `src/module_presentations.py` permanece intacto (`0` cambios). Toda la lógica se expone mediante APIs `script_sof_dlc_get_*` y `script_sof_dlc_do_*` con retornos `reg0..reg10` y `s0..s10` para su posterior conexión en **Spec #10** y **Spec #13**.
- **Documentación:** actualización de `docs/progress-and-ui-backlog.md` marcando Spec #12 hecha y listando sus APIs en el backlog visual.

## Fuera de alcance
- Presentaciones visuales en `src/module_presentations.py` (corresponden a Specs #10 y #13).
- Inserción de nuevas tropas, ítems, escenas o plantillas fuera de los pools `sof_pool_*` ya reservados en Spec #2.
- Bucles frecuentes `try_for_parties` (todos los ticks periódicos son escalonados a `24h` y `168h`).
