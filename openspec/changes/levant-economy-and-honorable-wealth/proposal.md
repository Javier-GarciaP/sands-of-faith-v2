# Propuesta: Economía Levantina y Riqueza Honorable (`levant-economy-and-honorable-wealth`)

## Por qué

En *Sands of Faith v2.3*, el progreso económico temprano y medio depende casi exclusivamente del botín militar, el saqueo de aldeas o los prestamistas locales aislados (`prsnt_bank`), sin una red financiera histórica cruzada o islámica ni mecanismos modernos para operar rutas y talleres sin microgestión repetitiva. Para cumplir el Pilar 3 de `docs/roadmap-v2.md` (Spec #5) manteniendo la separación estricta respecto a la UI gráfica de presentación (reservada para Spec #10 según `docs/ui-rules-v2.md`), es necesario construir la capa de lógica económica completa en un módulo independiente (`src/sof_economy.py`) respaldado por sus contratos en `src/sof_constants.py` y una API limpia `script_sof_economy_{get,do}_*`.

## Qué cambia

- **Nuevas constantes y slots en `src/sof_constants.py`:**
  - Constantes de políticas arancelarias (`SOF_TARIFF_BALANCED`, `SOF_TARIFF_FREE_TRADE`, `SOF_TARIFF_PROTECTIONIST`), Repúblicas Marítimas (`SOF_REPUBLIC_VENICE/GENOA/PISA`) e infraestructura (`SOF_INFRA_KHAN/CISTERN/ROAD`).
  - Asignación de *troop slots* libres `462..469`, *party slots* `642..654` (respetando intactos `640..641` de Maravillas) y *faction slots* `225..228` (complementando `223` de inflación).
- **Nuevo módulo autónomo `src/sof_economy.py`:**
  - **Banca y crédito honorable (`#1`, `#2`, `#3`, `#12`, `#34`):** Banca Templaria y letras de cambio en plazas cruzadas; red islámica *Hawala* en Damasco (`p_town_19`), El Cairo (`p_town_10`), Alepo (`p_castle_45`) y plazas islámicas; concesiones de *fondacos* a Venecia, Génova y Pisa en puertos y plazas clave; reputación crediticia (`slot 457`) y Sello Mercantil (`slot 464`); préstamos a señores IA y ejecución de prendas (`slot 461` aditivo en votos/favores, derecho de paso o embargo temporal de rentas).
  - **Comercio mediterráneo, producción y acotes (`#4`–`#11`, `#32`, `#33`, `#43`, `#44`, `#49`):** ciclos estacionales sobre especias, seda, tintes, sal y vidrio/azúcar de Tiro; contratos *Commenda* con seguro opcional (`pt_sof_pool_party_01`); subastas periódicas en Acre, Damasco y Antioquía (`itm_sof_pool_relic_05..06` y caballos árabes); monopolios estratégicos; talleres gremiales con niveles y cadena de valor; **exactamente 3 políticas arancelarias por ciudad**; *khans*, cisternas y calzadas; contratos cívicos y de ingeniería (`skl_engineer`); **cría automática de caballos de linaje** y **almacenes automáticos** sin microgestión semanal; **crisis temporal de inflación en denares** por reino; y memoria viva de seguridad comercial regional.
  - **Calidad de vida económica (`#45`–`#50`):** órdenes automáticas de compra/venta por umbral (`[Auto-Buy]`), red de corresponsales integrada en `script_trade_ledger_write`, proyección semanal y alertas tempranas de liquidez, viaje en caravana como pasajero o escolta contratado, y agenda unificada de plazos.
  - **API para Spec #10 y listas exportadas:** 14 scripts de consulta (`script_sof_economy_get_*`), 15 scripts de acción (`script_sof_economy_do_*`), 4 ganchos de motor/precios/talleres y las listas `SOF_ECONOMY_SCRIPTS`, `SOF_ECONOMY_SIMPLE_TRIGGERS`, `SOF_ECONOMY_TRIGGERS`, `SOF_ECONOMY_MENUS`, `SOF_ECONOMY_DIALOGS`.
- **Ganchos mínimos en `src/module_*.py`:**
  - Conexión puntual en `module_scripts.py`, `module_simple_triggers.py`, `module_triggers.py`, `module_game_menus.py` y `module_dialogs.py` con menús y diálogos mínimos de prueba, sin tocar `src/module_presentations.py` ni `src/module_mission_templates.py`.

## Fuera de alcance

- Presentaciones gráficas finales de la Pantalla Maestra 4 en `src/module_presentations.py` (quedan para Spec #10).
- Cambios en `src/module_mission_templates.py`, combates tácticos (Spec #3) o mejoras productivas de aldeas `128/129` (Spec #6).
- Múltiples monedas físicas o tipos de cambio (acotado explícitamente a denares con evento temporal de inflación).

## Capacidades

### Nuevas capacidades
- `levant-economy-and-honorable-wealth`: Ecosistema completo de banca Templaria/*Hawala*, comercio levantino, *fondacos*, *commenda*, subastas, monopolios, talleres, infraestructura, préstamos a nobles, contratos cívicos/ingeniería y herramientas de calidad de vida económica.

### Capacidades modificadas
- Ninguna (mantiene intactos todos los IDs posicionales base `0..N-1` y la compatibilidad con `prsnt_bank` y `prsnt_budget_report`).

## Impacto

- **Archivos nuevos:** `openspec/changes/levant-economy-and-honorable-wealth/*`, `src/sof_economy.py`.
- **Archivos modificados:** `src/sof_constants.py`, `src/module_scripts.py`, `src/module_simple_triggers.py`, `src/module_triggers.py`, `src/module_game_menus.py`, `src/module_dialogs.py`.
- **Archivos intocados (prohibición verificable):** `src/module_presentations.py`, `src/module_mission_templates.py`.
