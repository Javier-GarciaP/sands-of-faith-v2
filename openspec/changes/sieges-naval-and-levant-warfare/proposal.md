# Propuesta: `sieges-naval-and-levant-warfare` (Spec #4)

## Por qué

En *Sands of Faith v2.3*, los asedios se reducen al cuello de botella lineal de una sola escalera o torre, sin guerra subterránea de zapa/contraminas, infiltración nocturna, contrabatería táctica, fuego griego, bloqueos contra contrabandistas, capitulaciones honrosas negociadas, salidas defensivas ni ciudadelas concéntricas. Además, el litoral levantino (Acre, Tiro, Jaffa, Trípoli, San Simeón, Alejandría) carece de travesías portuarias, combate naval de abordaje, caza de corsarios, desembarcos anfibios, bloqueos marítimos y apoyo naval a asedios costeros; y el campamento de campaña carece de fortificación modular, herrería móvil, caza limpia y atalayas temporales.

## Qué cambia

- **Asedios avanzados (`#51–#60`):**
  - `#51` Zapa y minas bajo la muralla (`scn_sof_pool_siege_breach`) con progreso acumulativo hasta abrir brecha física.
  - `#52` Contraminas y escucha subterránea defensiva para detectar y colapsar túneles enemigos.
  - `#53` Asalto nocturno con infiltración de élite al portón para abrir las puertas desde dentro.
  - `#54` Contrabatería y despliegue táctico de máquinas de asedio eligiendo bombardear **almenas** (reduce tiradores defensores) o **graneros** (acelera hambre y rendición).
  - `#55` Fuego griego y lanzadores de nafta (*naffatun*) contra torres, arietes y escudos agrupados (con riesgo de detonación bajo fuego enemigo).
  - `#56` Bloqueo total y guerra de hambre contra contrabandistas nocturnos para provocar desgaste y motines sin destruir la ciudad.
  - `#18/#57` Capitulaciones y rendición honrosa negociada bajo bandera blanca con términos graduados que preservan la prosperidad de la plaza y tu honor.
  - `#58` Soborno de poterna trasera por traición interna para introducir tropas por la retaguardia.
  - `#59` Salidas defensivas (*sorties*) rápidas fuera de murallas para incendiar máquinas de asedio enemigas.
  - `#60` Fortificación concéntrica con repliegue a la ciudadela interior (`scn_sof_pool_concentric_citadel`), acotada estrictamente a las 3 plazas icónicas: **Jerusalén** (`p_town_6`), **Krak des Chevaliers** (`p_castle_11`) y **Kerak** (`p_castle_23`).
- **Guerra naval, costera y anfibia (`#61–#67`):**
  - `#61` Travesías marítimas entre puertos históricos (Acre, Tiro, Jaffa, Trípoli, San Simeón, Alejandría y fondeaderos costeros) con mantenimiento e integridad de cascos.
  - `#62` Combate naval de abordaje sobre cubiertas enlazadas (`scn_sof_pool_naval_boarding`).
  - `#63` Caza de corsarios levantinos (`pt_sof_pool_corsair_fleet`) con patente de corso, recompensas portuarias y carga recuperada.
  - `#64` Desembarcos anfibios en costas defendidas (`scn_sof_pool_amphibious_beach`).
  - `#65` Bloqueo portuario militar y apoyo naval en asedios costeros.
  - `#66` Contratación temporal de flotas auxiliares italianas o egipcias (`pt_sof_pool_aux_fleet`).
  - `#67` Rescate de náufragos y pecios tras temporales costeros.
- **Campamento vivo (`#73–#76`):**
  - `#73` Empalizadas, zanjas y estacas anti-caballería modulares al acampar.
  - `#74` Herrería y taller de campaña móvil (reparación y fabricación de flechas en marcha).
  - `#75` Caza mayor y forrajeo limpio desde el campamento sin saquear aldeas.
  - `#76` Atalayas temporales y puestos de escucha fronterizos que amplían alerta e inteligencia en el mapa.
- **API desacoplada para Spec #10:** toda la lógica reside en `src/sof_sieges.py` exponiendo `script_sof_sieges_get_*` y `script_sof_sieges_do_*` (`reg0..reg10`, `s0..s10`) con triggers escalonados (`6h`/`24h`), sin tocar `src/module_presentations.py`.

## Capacidades

### Nuevas capacidades
- `sieges-naval-and-levant-warfare`: asedios tácticos avanzados (`#51–#60`), guerra naval/costera/anfibia (`#61–#67`) y campamento vivo (`#73–#76`) sobre `src/sof_sieges.py` y slots exclusivos `party 655–689`.

## Impacto

- **Módulo nuevo:** `src/sof_sieges.py` (`SOF_SIEGES_SCRIPTS`, `SOF_SIEGES_SIMPLE_TRIGGERS`, `SOF_SIEGES_TRIGGERS`, `SOF_SIEGES_MENUS`, `SOF_SIEGES_DIALOGS`).
- **Constantes:** ampliación exclusiva en `party 655–689` dentro de `src/sof_constants.py` con prefijos `slot_sof_siege_`, `slot_sof_naval_` y `slot_sof_port_`.
- **Ganchos mínimos:** `src/module_scripts.py`, `src/module_simple_triggers.py`, `src/module_triggers.py`, `src/module_game_menus.py` y `src/module_dialogs.py`.
- **Intactos:** `src/module_presentations.py` (0 cambios), índices base `0..N-1` y pools `sof_pool_*`.
