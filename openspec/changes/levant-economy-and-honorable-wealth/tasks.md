# Tareas: `levant-economy-and-honorable-wealth` (Spec #5)

## 1. Rama, Especificación OpenSpec y Constantes

- [x] 1.1 Crear la rama `feature/levant-economy-and-honorable-wealth` desde `dev`.
- [x] 1.2 Redactar los artefactos OpenSpec en español (`.openspec.yaml`, `proposal.md`, `specs/levant-economy-and-honorable-wealth/spec.md`, `design.md` con mapeo a Pantalla 4 de Spec #10, y `tasks.md`).
- [x] 1.3 Añadir las constantes de dominio (`SOF_TARIFF_*`, `SOF_REPUBLIC_*`, `SOF_INFRA_*`) y los slots (`troop 462..469`, `party 642..654` sin tocar `640–641`, `faction 225..228`) en `src/sof_constants.py`.

## 2. Implementación de `src/sof_economy.py`

- [x] 2.1 Implementar Banca Templaria (`#1`), Red *Hawala* (`#2`), Sello Mercantil/Reputación Crediticia (`#34`) y Préstamos a Nobles + Ejecución de Prendas (`#12`).
- [x] 2.2 Implementar *Fondacos* (`#3`), 3 políticas arancelarias (`#9`), ciclos estacionales (`#4`), *Commenda* con `pt_sof_pool_party_01` (`#5`), subastas (`#6`), monopolios (`#7`) y talleres gremiales (`#8`).
- [x] 2.3 Implementar cría automática de caballos (`#32`), almacenes automáticos (`#49`), infraestructura *khans*/cisternas/calzadas (`#10`), contratos cívicos/ingeniería (`#11`, `#33`), inflación temporal en denares (`#43`) y memoria regional (`#44`).
- [x] 2.4 Implementar órdenes automáticas (`#45`), corresponsales con `script_trade_ledger_write` (`#46`), proyección semanal/alertas (`#47`), viaje en caravana (`#48`) y agenda de plazos (`#50`), exponiendo la API completa `script_sof_economy_{get,do}_*` y listas `SOF_ECONOMY_*`.

## 3. Ganchos Mínimos y Validación

- [x] 3.1 Añadir ganchos mínimos en `src/module_scripts.py`, `src/module_simple_triggers.py`, `src/module_triggers.py`, `src/module_game_menus.py` y `src/module_dialogs.py` sin tocar `src/module_presentations.py` ni `src/module_mission_templates.py`.
- [x] 3.2 Compilar con `python3 tools/build.py` y validar con `python3 tools/verify_baseline_fixes.py --baseline-ref main`.
- [x] 3.3 Restaurar `src/ID_*.py`, verificar diff limpio frente a `dev` y crear commit en español en `feature/levant-economy-and-honorable-wealth`.
