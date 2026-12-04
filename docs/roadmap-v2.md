# Sands of Faith V2 — Mecánicas Históricas y Hoja de Ruta Maestra

> **Propósito:** Plano funcional y técnico completo de *Sands of Faith V2*, basado en la historia del Levante en el siglo XII (*Outremer* y reinos zenguíes/ayubíes) y auditado contra los scripts reales de *Sands of Faith v2.3* (`module/`).
> **Regla:** No editar los `.txt` directamente hasta que la spec OpenSpec [`module-system-pipeline`](../openspec/changes/module-system-pipeline/proposal.md) esté implementada y verificada al 100 %. Cada bloque tendrá su propia spec OpenSpec (`proposal`, `specs`, `design`, `tasks`) antes de escribir código.

---

## 1. Contexto Histórico (Levante, Siglo XII)

*Sands of Faith v2.3* transcurre en las Cruzadas del siglo XII, entre los Estados Cruzados (*Outremer*) y las potencias musulmanas vecinas:

- **Facciones base (`module/factions.txt`):** `Kingdom of Jerusalem` (`fac_kingdom_1`), `Principality of Antioch` (`fac_kingdom_2`), `Sultanate of Rum` (`fac_kingdom_3`), `Knights Templar` (`fac_kingdom_4`), `Knights Hospitaller` (`fac_kingdom_5`), `Ayyubid Sultanate` (`fac_kingdom_6`), más la facción del jugador (`fac_player_supporters_faction`) y `Turcopoles` (`fac_manhunters`).
- **Asimetría histórica clave (Reinos Seculares vs. Órdenes Militares):** Jerusalén, Antioquía, Rum y el Sultanato Ayubí tienen casas nobles, damas y sucesión dinástica; en cambio, **Templarios, Hospitalarios y Teutónicos son órdenes monástico-militares** (en `troops.txt` ya figuran con 0 damas y 3 caballeros): se gobiernan por **Elección de Capítulo y Encomiendas**, no por secuestro de princesas ni bodas reales.
- **Movilidad social (*Homines Novi*):** La escasez de hombres en Tierra Santa permitió que plebeyos, *sargentos* (*servientes*) y *turcopolos* ganaran un **estipendio monetario (*fief de bourse*)** sobre aduanas o mercados, luego una castellanía y finalmente una baronía (como Barisán de Ibelín). En el bando islámico equivalía al ascenso en el séquito (*askar* / *mamelucos*) y concesiones temporales de renta (**iqta**).
- **Cargos de Campamento y Corte (*Assises de Jérusalem* vs. *Diwan*):**
  - *Antes de tener tierras (hueste errante / `familia`):* **Intendente** (agua, grano, forraje, pagas y reparto de botín), **Mariscal de Campamento** (marcha, guardias, disciplina) y **Capitanes**.
  - *Corte Cruzada:* **Senescal**, **Condestable**, **Mariscal**, **Chambelán**, **Canciller**, **Bailío / Vizconde** (*Cour des Bourgeois*).
  - *Corte Islámica:* **Wazir**, **Atabeg**, **Hajib**, **Qadi**, **Muhtasib** y tribunales de agravios (*Mazalim*).
- **Doctrina militar real del siglo XII:**
  - **Marcha de combate cruzada (*La Boîte* / Arsuf 1191):** Caja hueca de lanceros y escudos protegiendo ballesteros entre líneas y caballería pesada en reserva, con retaguardia disciplinada esperando una señal de trompeta para la carga general.
  - **Muro de lanzas + descargas por parejas (Jaffa 1192):** Lanceros en primera fila clavando astas en tierra frente a la caballería mientras dos filas de ballesteros alternan fuego y recarga continua.
  - **Táctica *Karr wa-Farr* ("cargar y retirarse"):** Caballería turca/ayubí y turcopolos hostigando flancos, ejecutando **retiradas fingidas** (tiro parto hacia atrás) para romper la cohesión enemiga y contracargar a los perseguidores aislados.
  - **Logística, socorro desde castillos y parlamentos:** Las guerras se decidían tanto por agua, forraje y convoyes de bagaje (Montgisard 1177 vs. Hattin 1187) como por columnas de socorro enviadas desde fortalezas y parlamentos/treguas (*hudna*) o duelos de campeones.

---

## 2. Inventario Verificado del Mod Base (`module/`) y Bugs Detectados

*Sands of Faith v2.3* integra **Diplomacy 4.3**, **Freelancer**, **Custom Commander**, **Auxiliary Player**, **PBOD**, **Tournament Play Enhancement (TPE)** y **Outposts/Forts** en 1.022 scripts, 379 menús, 104 presentaciones, 3.704 diálogos y 992 tropas. La auditoría de código detectó **bugs críticos ya presentes en v2.3** que debemos corregir antes de construir encima:

| Área | Lo que ya trae la base v2.3 | Bugs reales verificados y carencias |
| :--- | :--- | :--- |
| **Batalla y PBOD** | 9 divisiones (`0..8`) con reparto porcentual (`prsnt_prebattle_custom_divisions`), *Ranks/Shieldwall/Wedge/Square*, *Skirmish*, *Volley Fire*, `M` llamar caballo, `N` grito de guerra, `I` barra de proporción, duelos de lores (`mt_duel_with_lord`). | **1)** *Spear bracing* roto por 5 fallos juntos (`Papas_Community_Animations.brf` comentado en `module.ini:533`, `weapon_use_classify_agent` sin llamarse al nacer tropas, `order_sp_brace_begin_end` pone modo `5` Sin Escudo en vez de `3` Astas, falta `set_fixed_point_multiplier(100)` e `slot 42` incompleto).<br>**2)** `shield_bash` colisiona en `$key_special_3 = 224` (clic izq.) con cámara.<br>**3)** **Asimetría de oleadas:** defensor recibe `6` oleadas (`$g_reinforcement_stage`), pero el atacante en `lead_charge` está fijado a `< 2`!<br>**4)** `AI Special Orders` (`slot 82 = 0`) apagado y con IDs de reinos Native sin remapear (`Sultanate of Rum` usa `0` Khergit); triggers duplicados (`T32/T64`, `T06/T43` con `this_or_next|` suelto, `town_default` con código de combate).<br>**5)** `M` llamar caballo falla si cambias de montura o usas *Auxiliary*; `N` grito es solo cosmético. |
| **Puestos y Fuertes** | `p_outpost_1`, `p_outpost_2`, `p_fort`, patrullas, guarnición. | **Crash #1:** `outpost_demolish` llama `remove_party(0)` (`p_main_party`) si `slot 20 == 0`.<br>**Crash #2:** `fort_inspect` llama ops de batalla fuera de escena, `setup_fort_scene` omite `jump_to_scene` y `mt_fort_visit` tiene flags inválidos.<br>**Exploit activo:** `prsnt_budget_report` cobra **0 denares** de salario a guarniciones de outposts/fuertes y a sus patrullas (`slot 300` sin asignar). |
| **Freelancer y Mando** | Alistamiento (`$freelancer_state`), ascensos, *Change Commander*, *Auxiliary Player*. | **Bug:** falta diálogo en `conversation.txt` para reincorporarse tras captura (`$freelancer_state == 3`).<br>**Conflicto:** *Auxiliary Player* pisa `set_player_troop` y rompe *Change Commander*. |
| **Corte, Aldeas y Torneos** | *Chamberlain/Constable/Chancellor*, 9 mejoras de aldea (`slots 127–135`), *TPE* (`tpe_determine_scaled_renown`, `tpe_rep_gain_*`). | **Bugs:** `prsnt_dplmc_policy_management` lee `slot 204` dos veces en vez de `206`; `tpe_noble_reaction_to_win` lee `slot 62` en lugar de `52`; `get_improvement_details` trae `Iron/Gold Mine` (`128/129`, hasta 1.000d/sem) ahistoricos; inicios rápidos `$jugador_rey = 1..7` saltan la progresión; *player join/leave faction* ignora `p_outpost_1..2` y `p_fort`. |
| **Compañeros, Diplomacia e Intriga** | 19 NPCs (`trp_npc1..19`), pactos básicos, familia afiliada, revueltas por impuestos. | Compañeros de taberna leales al instante; `member_fief_grant` permite dar feudos siendo mero vasallo y duplica estandartes (`val_add 0`); **sin hijos/herederos**, **sin secuestros/espionaje**, **sin traiciones complejas ni suministro de campaña**. |
| **UI y Gráficos** | 104 presentaciones (`prsnt_reports`, `jrider`, `kmt`, `LCO`), UI Cruzada/Musulmana, ENB opcional. | Fuente ilegible ya revertida; menús dispersos sin panel unificado de casa, aldeas, batallas o diplomacia. |

---

## 3. Escalafón de Rangos y Cargos (Únicos, Acumulativos y Coherentes)

Para evitar contradicciones entre los inicios rápidos del mod (`$jugador_rey = 1..7`) y la carrera desde abajo, separamos **Rango Feudal/Social** (`troop` slot `400`, siempre acumulativo) de **Cargo en Corte Ajena** (revocable si dejas el reino). Al ascender **conservas todas las capacidades útiles anteriores** o puedes delegarlas:

| Rango / Cargo | Cómo se alcanza | Funcionalidades ÚNICAS que desbloquea | Qué conserva al seguir ascendiendo |
| :--- | :--- | :--- | :--- |
| **1. Plebeyo / Aventurero** *(Inicio por defecto)* | Nueva partida como aventurero o soldado en *Freelancer*. | Ganar confianza local en aldeas/caravanas; **Ayudante de Campamento** (cofre, forrajeo, control de raciones); reputación de comandante cuidadoso; participar en torneos y comandar tácticas de campo básicas. *(Nota: si estás alistado en Freelancer no puedes tener partidas independientes ni outposts).* | Conserva reputación personal, lazos con compañeros y gestión de campamento. |
| **2. Sargento / Campeón de Torneo** | Mérito en *Freelancer*, victorias limpias con baja mortalidad o racha de torneos en dificultad real. | **Títulos menores y patrocinio** (*Campeón de la Ciudad*, *Justador Real*); enviar un **reclutador pequeño** a aldeas amigas; entrenar milicias locales; aceptar encargos encubiertos básicos (rastreo, sobornos menores). *(El reclutador/espionaje menor se activa al llegar a las Specs #6/#8).* | Conserva prestigio en torneos, voluntarios veteranos y operaciones de campo. |
| **3. Titular de *Fief de Bourse* / *Iqta* (o Bailío)** | Alta relación + renombre/torneos ante un Rey o Emir (exige servirle activamente; máx. 1 estipendio activo ampliable). | **Renta semanal garantizada** ligada a aduanas/mercados de una ciudad leal (a cambio de acudir a la leva cuando el Mariscal llame); derecho a reclutar **caballeros locales**; construir **Outpost** propio (`Rank >= 3`) y patrullas de camino; acceso al **Intendente/Chambelán formal** y espionaje menor. | Conserva la renta mientras sirva con lealtad y la ciudad siga en manos del reino; conserva red de informantes. |
| **4. Barón / Señor de Aldea o Castillo** | Concesión de aldea/castillo (o conquista propia, sujeta a legitimidad ante el *Haute Cour*). | **Gestión económica profunda y rentable de aldeas**; **guarniciones** con manutención real en aldeas fortificadas/castillos/fuertes; **Condestable/Mariscal** propio; nombrar **Capitanes plebeyos** con partida propia; pedir columnas de socorro a tus fortalezas; juicios locales (*Cour des Bourgeois* / *Mazalim*). | Conserva toda la gestión directa de aldeas, patrullas, guarniciones y capitanes aunque luego reciba una corona. |
| **5. Gran Oficial Real de Corte** *(Cargo dentro de un reino)* | Nombrado por el Rey/Sultán o elegido en corte (1 silla por rol; incompatible con deserción): | **Poder único por silla:**<br>• **Senescal / Wazir:** políticas fiscales/aduaneras, castillos reales, consejo en ausencia del rey.<br>• **Condestable / Atabeg:** convocar la **leva real y Consejo de Guerra**, dirigir ejércitos aliados y juzgar deserciones.<br>• **Canciller / Qadi:** enviar **emisarios propios**, canje/rescate formal de prisioneros, pactos comerciales y proponer bodas. | Si luego es coronado, conserva maestría de corte (menores costos y mejores bonos) o delega cada silla en un compañero/barón. |
| **6. Rey / Sultán (o Gran Maestre)** | Independencia, sucesión o inicio rápido `$jugador_rey > 0` (arranca ya en Rango 6). | Elevar **Barones/Comendadores** (incluidos amigos plebeyos); asignar cargos de Corte y *fiefs de bourse* a vasallos; **diplomacia total** (alianzas, treguas *hudna*, bodas reales de hijos/herederos, o elecciones de Capítulo en Órdenes); **intriga mayor** (secuestrar lores o princesas, fomentar revueltas/traiciones); resolver crisis internas del reino. | Mantiene intactas todas las facultades de campamento, aldeas, batallas e intriga, o las delega en su consejo. |

---

## 4. Catálogo Completo de Funcionalidades (V2)

### Pilar 1 — Herramientas y Estabilidad Base *(Prerrequisitos: Specs #1 y #2)*
1. **Pipeline Descompilador + Module System Python 3 (`module-system-pipeline` — Spec #1):**
   - CLI `.NET 10` (`tools/decomp_cli/`) + compilador Python 3 (`src/`, `tools/build.py`) + verificación 100 % token a token (`tools/verify_roundtrip.py`).
2. **Parche de Estabilidad Crítica Base v2.3 (`baseline-stability-fixes` — Spec #2):**
   - Arreglar `outpost_demolish` (guardia `party_id > 0`, cobrar 500d, limpiar `slot 7`, `leave_encounter`) y añadir cobro de salarios (50 % guarnición / 100 % patrulla con `slot 300`) en `prsnt_budget_report` para cerrar el lavado de tropas gratis.
   - Arreglar el crash de `fort_inspect` / `setup_fort_scene` / `mt_fort_visit` e incluir `p_outpost_1..2` y `p_fort` en `player_join_faction` / `player_leave_faction`.
   - Arreglar diálogo de retorno tras captura en *Freelancer* (`$freelancer_state == 3`) y bloquear outposts/capitanes mientras estés alistado.
   - Arreglar conflicto *Auxiliary Player* vs. *Change Commander* y el bug de `slot 206` en `prsnt_dplmc_policy_management`.
   - Inicializar rangos correctamente en los inicios rápidos `$jugador_rey = 1..7`.

### Pilar 2 — Batallas Tácticas Avanzadas, Guerras Épicas y Asedios *(Specs #3 y #4)*

#### Spec #3 (`tactical-battles-and-epic-war`)
3. **Reparación Total de Combate Base y Remapeo Cultural:**
   - Activar `Papas_Community_Animations.brf` en `module.ini`, conectar `weapon_use_classify_agent` al spawn, corregir `order_sp_brace_begin_end` (Astas + agacharse + `fixed_point 100` + crédito de daño), arreglar el conflicto de `shield_bash` (`$key_special_3`), igualar oleadas de refuerzo atacante/defensor (`$g_reinforcement_stage`), limpiar triggers duplicados (`T32/T64`, `T06/T43`, `town_default`) y mapear las 6 facciones reales de SoF a sus tácticas históricas.
4. **Formaciones Complejas y División Táctica de Tropas (`0..8`):**
   - **Formación *La Boîte* (Caja de Combate tipo Arsuf):** infantería con escudo/lanza formando muro perimetral, ballesteros dentro en líneas escalonadas, caballería pesada en cuña en reserva protegida esperando trompeta de carga y una división asignada a **retaguardia**.
   - **Muro anti-caballería y división rápida:** piqueros/lanceros plantados + división rápida en 1 clic (`Retaguardia`, `Flanco`, `Equipos de Ballesta A/B`) dentro de `prsnt_prebattle_custom_divisions`, además de avance/retroceso lento conservando la formación sin romper filas.
5. **Órdenes Tácticas Inteligentes y Caballería *Karr wa-Farr*:**
   - **Llamar al caballo (`M`) mejorado:** rastreo dinámico de montura propia y compatible con *Change Commander* / *Auxiliary*.
   - **Grito de guerra (`N`) funcional:** bonificación breve de moral/coraje zonal y efecto intimidador al cargar.
   - **Caballería "Atacar y Retroceder" (*Karr wa-Farr*):** máquina de estados por división (`Aproximación -> Carga breve -> Retirada controlada hacia punto de reunión con disparo parto en arqueros a caballo -> Reagrupar y contracargar perseguidores aislados`).
   - **Lluvia de flechas sincronizada:** disparo a `0.2s` en dos modos: *Salva Masiva* (todos retienen tensión hasta >= 75 % listos y disparan a la vez provocando choque de moral) y *Fuego Alterno estilo Jaffa* (filas pares/impares disparando sin pausa mientras la otra recarga, pausando si el enemigo llega al cuerpo a cuerpo).
6. **Estrategias de Escape y Retirada Táctica:**
   - **Retaguardia de cobertura:** asignar una división que aguante mientras el resto se repliega ordenadamente hacia el borde del mapa; las tropas que alcanzan `< 800cm` del borde evacúan sanas antes de cerrar la batalla.
   - **Soltar el bagaje en el mapa:** sacrificar carga/botín para dejar un señuelo temporal que entretiene a perseguidores y ganar velocidad de escape.
   - **Refugio inmediato en fortaleza cercana:** si hay un castillo, ciudad o fuerte aliado a distancia `<= 8`, replegarse tras sus murallas.
7. **Pedir Ayuda y Refuerzos en Batallas Largas o Peligrosas:**
   - **Emisarios a castillos/fuertes propios (`pt_relief_column`):** enviar un jinete rápido para que la guarnición mande un destacamento de socorro (dejando mínimo de defensa).
   - **Llamada urgente a nobles cercanos:** convocar señores amigos dentro de un radio amplio, evaluando relación, honor e interés propio (no siempre aceptan gratis).
   - **Llegada en vivo dentro de la batalla:** si aguantas la línea el tiempo suficiente en combates largos, la columna de socorro o señor aliado entra físicamente por el borde aliado al toque de cuerno (`snd_vhorn_f`), respetando el límite de agentes en escena.
8. **Guerras Épicas con Diplomacia, Suministros y Parlamento:**
   - **Parlamento previo a la batalla:** negociar rendición, paso seguro o **desafiar a duelo de campeones** (`mt_duel_with_lord`) frente a ambos ejércitos para hundir la moral rival antes del choque.
   - **Consejo de Guerra (Mariscal/Rey):** asignar roles tácticos a lores aliados en campaña (*Vanguardia, Forrajeo, Reserva de asedio, Pantalla*).
   - **Suministros, agua y desgaste en el desierto:** reservas de agua/forraje recargables en oasis/ríos/ciudades/bagaje; quedarse seco activa moral baja y deserción (`party_inflict_attrition`), dando sentido estratégico a los oasis y al sabotaje.
   - **Fatiga de guerra y diplomacia de prisioneros:** evitar guerras interminables forzando negociación de treguas *hudna* y canjes/rescates formales de nobles capturados.
9. **Clima y Terreno Táctico del Levante:**
   - `#68` **Tormentas de arena (*khamsin*):** ráfagas de polvo en mapa y batalla que reducen visibilidad, acortan proyectiles y frenan marchas, favoreciendo emboscadas cercanas.
   - `#69` **Golpe de calor por armadura pesada al mediodía:** luchar bajo el sol pleno con malla completa y yelmo cerrado agota la resistencia y frena tropas antes que al alba o con equipo ligero.
   - `#70` **Combate nocturno con antorchas y sigilo táctico:** oculta maniobras de flanqueo y reduce precisión lejana mientras antorchas y flechas incendiarias iluminan el campo.
   - `#71` **Emboscadas en *wadis*, desfiladeros y palmerales:** ocultar la hueste en pasos estrechos para rodear al rival desde posiciones elevadas antes de que forme línea.
   - `#72` **Batallas de puente y vado (Jordán, Orontes y Nilo):** pasos estratégicos sobre grandes ríos con mapas tácticos centrados en el vado donde una fuerza menor atrincherada frena invasiones.
10. **Doctrinas, Cohesión Moderna y Legado Militar:**
    - `#89` **Doctrinas de entrenamiento en campamento:** especializar la hueste (*Guerra del Desierto, Asalto de Fortalezas, Anti-Caballería, Emboscada Ligera*) con bonos tangibles cambiables entre campañas.
    - `#90` **Captura y defensa de estandartes (*Gonfalón* / *Sanjak*):** enseña visible con aura de moral y cohesión; abatir al portaestandarte y capturarla hunde la moral enemiga y da trofeo valioso.
    - `#91` **Fatiga de combate y relevo táctico de líneas:** tropas sin descanso pierden velocidad de golpe y defensa, premiando rotar unidades frescas desde la reserva.
    - `#92` **Sistema de Némesis y rivalidades emergentes:** capitanes y señores que sobreviven recuerdan la derrota, ganan cicatrices y apodos, adaptan sus tropas y buscan revancha con botín único.
    - `#93` **Veteranos con apodos, cicatrices e historial:** soldados curtidos ascienden a veteranos nombrados (sargentos de escuadra) con mejores atributos y aura de moral.
    - `#94` **Guías beduinos y exploradores turcopolos:** desbloquean atajos del desierto, mayor velocidad sobre arena, alerta temprana de emboscadas y ubicación de oasis ocultos.
    - `#95` **Fervor de peregrinos armados y voluntarios *ghazis*:** resistencia extrema a la huida junto a caballeros de Orden, imán o reliquia, pero pierden cohesión si cae su líder espiritual.
    - `#99` **Reconocimiento previo del terreno (*Scouting*):** enviar exploradores antes de chocar para revelar composición rival exacta, detectar emboscadas y elegir zona de despliegue.
    - `#100` **Crónica de campañas y trofeos de guerra:** registro de victorias, asedios y némesis con trofeos físicos en tienda que otorgan bonos pasivos de moral y renombre.

#### Spec #4 (`sieges-naval-and-levant-warfare`)
11. **Asedios con Múltiples Opciones y Guerra de Fortalezas:**
    - `#51` **Zapa y minas bajo la muralla:** contratar zapadores para cavar galerías bajo una torre y abrir una brecha física como alternativa al cuello de botella de las escaleras.
    - `#52` **Contraminas y escucha subterránea defensiva:** cuadrillas de escucha para detectar zapa rival y lanzar incursiones subterráneas cerradas que hunden el túnel enemigo.
    - `#53` **Asalto nocturno con infiltración al portón:** destacamento reducido de élite escala de noche para tomar la garita y abrir las puertas desde dentro antes del grueso.
    - `#54` **Contrabatería y despliegue táctico de máquinas de asedio:** construir mangoneles, fundíbulos (*trebuchets*) o arietes eligiendo bombardear almenas (reduce tiradores) o graneros (acelera rendición).
    - `#55` **Fuego griego y lanzadores de nafta (*naffatun*):** especialistas con granadas de nafta y sifones incendiarios que queman torres, arietes y escudos agrupados (con riesgo de detonar bajo fuego enemigo).
    - `#56` **Bloqueo total y guerra de hambre contra contrabandistas:** cercar fortalezas cortando caminos e interceptando contrabandistas nocturnos para provocar motines sin destruir la ciudad.
    - `#18/#57` *(Fusión)* **Capitulaciones y rendición honrosa negociada bajo bandera blanca:** ofrecer condiciones graduadas (paso seguro con armas, respeto a civiles y templos, reducción de rescate) respaldadas por tu palabra para conservar intacta la prosperidad de la plaza.
    - `#58` **Poterna abierta por traición interna:** sobornar a un guardia descontento durante el cerco para hallar una puerta trasera abierta al iniciar el asalto e introducir infantería por la retaguardia.
    - `#59` **Salidas desesperadas (*sorties*) de la guarnición:** golpes de mano rápidos fuera de murallas (jugador o IA) para incendiar máquinas de asedio y replegarse tras el rastrillo.
    - `#60` **Fortificaciones concéntricas con repliegue a la ciudadela:** en grandes castillos (Krak des Chevaliers, Margat, Kerak), perder la muralla exterior da paso a una segunda fase en la ciudadela interior (*keep*).
12. **Combate Naval, Costero y Guerra Anfibia en el Levante:**
    - `#61` **Travesías marítimas entre puertos históricos:** fletar o adquirir naves en Acre, Tiro, Jaffa, Trípoli, San Simeón o Alejandría para mover tropas rápido por mar.
    - `#62` **Combate naval de abordaje entre galeras y dromones:** choques sobre cubiertas enlazadas con pasarelas, arqueros en cofas y riesgo mortal de caer al agua con armadura pesada.
    - `#63` **Caza de corsarios levantinos con patente de corso:** recompensas portuarias y porcentaje de carga recuperada al destruir o capturar flotillas corsarias.
    - `#64` **Desembarcos anfibios en costas defendidas:** atacar desde el mar sobre playas cercanas a plazas enemigas (estilo Jaffa) bajo fuego enemigo para flanquear frentes terrestres bloqueados.
    - `#65` **Bloqueo portuario militar:** estacionar flotas frente a un puerto enemigo corta suministros marítimos y permite capturar mercantes hostiles como botín legítimo.
    - `#66` **Contratación de flotas auxiliares italianas o egipcias:** contratos temporales con capitanes genoveses, pisanos, venecianos o almirantes alejandrinos para escoltar desembarcos o reforzar bloqueos.
    - `#67` **Rescate de náufragos y pecios tras temporales:** restos de barcos y supervivientes en las costas tras tormentas para rescatar (oro y prestigio mercantil) o disputar contra saqueadores.
13. **Logística y Campamento Vivo:**
    - `#73` **Campamento fortificado modular:** invertir tiempo y madera al acampar para levantar empalizadas, zanjas y estacas anti-caballería físicas ante ataques nocturnos.
    - `#74` **Herrería y taller de campaña móvil:** herreros o artesanos en el séquito para reparar escudos/armas dañadas y fabricar flechas en marcha con botín metálico y madera.
    - `#75` **Caza mayor y forrajeo limpio desde el campamento:** enviar partidas de caza (gacelas, jabalíes) o recolección silvestre para abastecer despensa y vender pieles sin saquear aldeas.
    - `#76` **Atalayas temporales y puestos de escucha fronterizos:** destacar exploradores en colinas clave para ampliar visión del mapa y alertar de ejércitos o bandidos en ruta.

### Pilar 3 — Economía Levantina Sin Saqueo, Ascenso, Contratos y Aldeas Rentables *(Specs #5 y #6)*

#### Spec #5 (`levant-economy-and-honorable-wealth`)
14. **Banca, Comercio Mediterráneo y Producción Sin Saqueo:**
    - `#1` **Banca Templaria y Letras de Cambio (*Billets à Ordre*):** depositar oro en encomiendas cruzadas y retirarlo en otra plaza por comisión; protege fortuna, genera intereses y abre crédito.
    - `#2` **Red Islámica *Hawala* y Cambistas de Zoco:** transferencias entre Damasco, El Cairo y Alepo vía *hawaladars* de confianza para financiar negocios y campañas sin mover oro físico.
    - `#3` **Concesiones de *Fondacos* a Repúblicas Marítimas:** ceder barrios portuarios a Venecia, Génova o Pisa a cambio de aranceles, mayor tráfico, bienes de lujo y apoyo naval en crisis.
    - `#4` **Ciclos Estacionales de Especias, Seda y Vidrio de Tiro:** temporadas de puertos mediterráneos y monzón indio que oscilan precios de seda, pimienta, incienso, azúcar de caña y vidrio sirio.
    - `#5` **Contratos de Inversión en Caravanas (*Commenda*):** financiar expediciones de terceros con seguro opcional contra bandidos para ganar dividendos pasivos sin escoltarlas personalmente.
    - `#6` **Subastas de Lotes Únicos, Reliquias y Caballos Árabes:** pujas periódicas en Acre, Damasco o Antioquía contra nobles IA por corceles de linaje, acero damasceno, especias raras o manuscritos.
    - `#7` **Monopolios de Recursos Estratégicos del Levante:** licencias temporales sobre salinas del Mar Muerto, ingenios de azúcar de Tiro/Trípoli, bálsamo de Jericó o alumbre de Rum.
    - `#8` **Talleres Gremiales con Niveles y Cadenas de Valor:** evolucionar talleres a casas maestras enlazando materias primas de tus feudos con manufacturas urbanas y pedidos mayoristas.
    - `#9` **Impuestos Inteligentes y Aranceles Diferenciados:** tasas separadas para caravanas extranjeras, mercados internos y comunidades *dhimma*; aranceles justos disparan la prosperidad.
    - `#10` **Inversión en Infraestructura Regional:** construir caravasares (*khans*), pozos/cisternas en rutas áridas y calzadas que reducen bandidaje, aceleran comercio y generan rentas legítimas.
    - `#11` **Contratos Cívicos de Abastecimiento y Reconstrucción:** licitaciones para surtir ciudades tras hambrunas, entregar piedra/madera para obras públicas o escoltar remesas fiscales.
    - `#12` **Préstamos a Nobles Endeudados y Ejecución de Prendas:** prestar a lores IA arruinados; ante impago, ejecutar garantías como votos en corte, derechos de paso o rentas temporales de un feudo.
    - `#32` **Cría y Comercio de Caballos de Linaje (*Asil* y Destreros):** establos selectos con rasgos heredables de velocidad o resistencia para venta de lujo, regalos diplomáticos o equipo del séquito.
    - `#33` **Contratos de Ingeniería y Obras Públicas:** usar Ingeniería alta para diseñar acueductos, reparar puertos o levantar molinos por oro limpio y relación local sin ir a la guerra.
    - `#34` **Reputación Crediticia y Sello Mercantil Propio:** índice de solvencia que habilita compras a crédito, menores tasas de interés y acuerdos comerciales sin avales.
    - `#43` **Crisis Monetaria y Devaluación de Divisas:** reinos en guerras largas rebajan la ley de *besantes*/*dinares*, generando inflación, arbitraje cambiario y reformas monetarias por privilegios.
    - `#44` **Memoria Viva del Comercio Regional:** el mundo recuerda meses la seguridad de cada comarca, atrayendo caravanas y bajando primas de seguro hacia rutas protegidas.
15. **Calidad de Vida Económica Moderna:**
    - `#45` **Órdenes Automáticas para Factores y Caravanas Propias:** reglas simples de compra/venta por umbral para operar rutas recurrentes sin microgestión.
    - `#46` **Red de Corresponsales y Registro de Precios Reales:** reportes periódicos de precios y escaseces de ciudades visitadas enviados al diario.
    - `#47` **Proyección Presupuestaria y Alertas Tempranas de Liquidez:** aviso previo al cierre semanal indicando riesgo de déficit, talleres deficitarios o exceso fiscal.
    - `#48` **Viaje en Caravana como Pasajero o Escolta Contratado:** desplazamiento rápido y seguro entre ciudades pagando pasaje o cobrando estipendio al inicio de partida.
    - `#49` **Almacenes Comerciales Alquilables por Ciudad:** depósitos rentables sin ser señor de la plaza para acopiar en cosecha, vender en escasez o surtir talleres propios.
    - `#50` **Agenda de Plazos, Subastas y Compromisos Diplomáticos:** alertas anticipadas de vencimientos de préstamos, fin de treguas, subastas, monopolios y contratos cívicos.

#### Spec #6 (`commoner-ascent-villages-tournaments`)
16. **Torneos Relevantes con Títulos Menores y Patrocinio:**
    - Corregir `tpe_noble_reaction_to_win` (`slot 52`), exigir dificultad real mínima y cooldown de 30 días por ciudad (anti-grindeo); encadenar victorias frente a una corte dispara **títulos menores honoríficos**, patrocinios nobles y ofertas de un *fief de bourse* sin depender solo de la guerra.
17. **Liderazgo Inteligente, Confianza Popular y Consecuencias Morales:**
    - Recompensar victorias limpias con bajas controladas (sube **Confianza de Comandante** y atrae voluntarios de aldeas/suburbios) y penalizar batallas suicidas ("mataderos") o **asesinatos injustos / saqueos gratuitos** (dispara revueltas, rechazo a reclutar aunque haya relación neutra y deserciones).
18. **Gestión Profunda y Rentable de Aldeas:**
    - Sustituir las minas ahistoricas (`slots 128/129`) por mejoras productivas medievales reales (**irrigación, molino, mercado local, herrería/taller, granero**), balanceando ingresos netos semanales reales (topados en rango sano `500–1.300d/sem` tras descontar mantenimiento), impuestos vs. descontento, **milicia defensiva propia** y suministro de víveres/reclutas hacia tu castillo/ciudad (con pausa de 7–14 días si la aldea es saqueada).
19. **Progresión Moderna, Gremios y Arcos Narrativos:**
    - `#25` **Tablón de Contratos por Gremio con Reputación Escalable:** cuatro niveles en gremios mercantiles, órdenes hospitalarias, tribunales cívicos y círculos eruditos con tarifas y encargos encadenados.
    - `#26` **Crónica de Hazañas e Hitos con Recompensas Tangibles:** logros de campaña (*Príncipe Mercader de Acre*, *Guardián del Camino Real*) con bonos permanentes reales (menor comisión bancaria, +1 empresa urbana, descuentos en subastas).
    - `#27` **Epítetos Dinámicos con Reacción del Mundo:** apodos reconocidos por NPCs (*El Justo*, *El Mercader*, *El Sabio*, *El Sin Palabra*) que alteran crédito, rendiciones, contratos y actitud de guardias.
    - `#28` **Ramas de Especialización Personal (Legado de Carrera):** rasgos permanentes no bélicos (*Financiero de Outremer*, *Políglota del Levante*, *Patrón de Artesanos*, *Mediador Nato*) con diálogos exclusivos y bonos estructurales.
    - `#29` **Mecenazgo de Traductores, Médicos y Cronistas (*Scriptorium* / *Bayt al-Hikma*):** contratar eruditos para traducir tratados de agronomía, medicina, ingeniería o derecho con mejoras permanentes para tu facción.
    - `#31` **Aprendizaje Práctico con Maestros y Gremios:** entrenar Comercio, Persuasión, Ingeniería o Cirugía pagando estancias o prácticas sin subir de nivel solo combatiendo.
    - `#35` **Arcos Narrativos Cortos de Crisis Regionales:** cadenas de 3–5 misiones ramificadas (moneda falsa en Tiro, brote en Damasco, disputa portuaria en Acre) resolubles por investigación, oro, diplomacia o fuerza.
    - `#36` **Deudas de Gratitud (Favores Contables con NPCs):** favores explícitos por rescates, mediaciones o salvar caravanas, canjeables para inclinar votaciones, obtener información o asegurar apoyo.
20. **Combate Rentable y Aventura Sin Atacar Aldeas:**
    - `#77` **Tablón de Recompensas y Caza de Forajidos con Nombre:** pagos altos y equipo único por capturar o abatir jefes bandidos y desertores con guarida propia y guardaespaldas.
    - `#13/#78/#98` *(Fusión)* **Protección, Escolta Armada y Temporadas de Peregrinaje (*Pascua* y *Hajj*):** proteger y escoltar columnas de peregrinos hacia Jerusalén o Damasco con bonos crecientes por cero bajas, piedad, donaciones voluntarias, favor religioso y temporadas estacionales de alta demanda y emboscadas.
    - `#79` **Escolta de Caravanas de Especias y Seda:** acompañar mercaderes entre Damasco, El Cairo, Alejandría y Antioquía con adelanto, primas por cada emboscada repelida y descuentos comerciales.
    - `#80` **Contratos Mercenarios con Bonos por Objetivos de Campaña:** primas extra por romper cercos, capturar estandartes, despejar pasos o resistir en frontera.
    - `#81` **Rescate Táctico de Nobles y Mercaderes Prisioneros en Ruta:** interceptar escoltas rivales o campamentos bandidos para liberar cautivos, recibiendo recompensas familiares y relación directa.
    - `#30/#82/#86` *(Fusión)* **Expediciones a Ruinas, Monasterios, Oasis y Recuperación de Reliquias/Estandartes Caídos:** rumores locales revelan ruinas romanas, monasterios perdidos, oasis olvidados y antiguos campos de batalla donde combatir saqueadores o fanáticos para recuperar manuscritos, reliquias o pendones perdidos (vender a coleccionistas, devolver por grandes sumas, donar por influencia religiosa o portar por bono de moral).
    - `#83` **Contratos de Patrulla y Defensa de Fronteras:** fortalezas como Kerak, Montreal o los Montes Amanus pagan semanalmente por patrullar y destruir incursiones antes de que alcancen granjas.
    - `#84` **Encargos Militares de las Órdenes (Templarios, Hospitalarios y San Lázaro):** escoltar tesoros, proteger médicos o limpiar bastiones en ruinas a cambio de oro, destreros y equipo de la Orden.
    - `#85` **Misiones de Cofradías Islámicas Fronterizas (*Futuwwa* y *Ghazis*):** pagos en oro, acero damasceno y caballos árabes por proteger rutas del *Hajj* y limpiar el desierto de saqueadores.
    - `#87` **Entrega Formal de Prisioneros de Guerra a Guarniciones:** entregar soldados capturados a plazas de tu bando para canje oficial o trabajos militares, cobrando al instante sin perder honor ni depender de esclavistas.
    - `#88` **Interdicción de Convoyes Militares de Suministro:** contratos para emboscar carretas de armas, forraje y pagas enemigas, obteniendo botín militar legítimo sin tocar aldeas ni perder honor.

### Pilar 4 — Servidumbre, Consejeros Proactivos, Gobierno Local y Patrullas *(Spec #7)*

#### Spec #7 (`household-advisors-and-garrisons`)
21. **Ayudante de Campamento y Corte Cultural Evolutiva:**
    - Ayudante/Intendente disponible desde el campamento siendo plebeyo; al tener feudos/reino, los consejeros toman nombres y facultades culturales reales (*Senescal, Condestable, Mariscal, Chambelán, Canciller, Bailío* vs. *Wazir, Atabeg, Hajib, Qadi, Muhtasib*) según la Sección 3.
22. **Consejero Proactivo (Interno vs. Guerra), Reclutadores, Guarniciones y Patrullas:**
    - Informe del Consejo que evalúa finanzas, descontento, guarniciones y amenazas antes de recomendar guerra o estabilidad interna.
    - Envío de reclutadores por el mapa, guarniciones escalables y patrullas con límites por rango/feudo (evitando spam en el mapa mundial y respetando costos reales de mantenimiento).
23. **Gobierno Local y Cohesión en Feudos:**
    - `#37` **Audiencias Periódicas de Corte y Dilemas de Gobierno:** casos del Levante (riegos, fraudes en el zoco, refugiados, roces entre colonos y locales) equilibrando tesoro, piedad, prosperidad y estabilidad.
    - `#38` **Convivencia Cultural y Gestión de Minorías:** medidor de cohesión comunitaria al gobernar otra cultura/credo (tolerancia fiscal, jueces locales *Qadi*/*Ra'is* o asimilación estricta) con impacto directo en comercio, ingresos y revueltas.
    - `#40` **Flujos de Refugiados y Colonización Pacífica:** mantener paz, impuestos justos y caminos seguros atrae población civil desde zonas en guerra, elevando permanentemente prosperidad y mano de obra.

### Pilar 5 — Compañeros, Lealtad Ganada y Capitanes No Nobles *(Spec #8)*

#### Spec #8 (`companions-and-captains`)
24. **Confianza Gradual y Favores Personales:**
    - Los compañeros ganan **Confianza, Respeto y Vínculo** con el tiempo mediante favores, victorias limpias y trato justo (no por pagarles en una taberna).
25. **Capitanes Plebeyos y Ascenso a Barón:**
    - Amigos de alta confianza pueden dirigir partidas independientes (capitanes con límite total sano de 3–5 partidas activas) o ser elevados por un Rey a **Barón / Comendador** (arreglando el bug actual que permite dar feudos siendo mero vasallo o duplica estandartes), generando fricción manejable en la nobleza tradicional.

### Pilar 6 — Diplomacia Viva, Dinastía, Intriga y Mundo Reactivo *(Spec #9)*

#### Spec #9 (`living-diplomacy-dynasty-intrigue`)
26. **Intriga Encubierta y Secuestros ("Como en la Vida Real"):**
    - Planificar desde tu red de espías/compañeros el **secuestro de un lord o de una princesa** (costo en oro, preparación, alerta de vigilancia creciente por reino y cooldown de 30–60 días para evitar abuso): rescates altos, chantaje de tregua/neutralidad o presión matrimonial (con duro costo de honor, odio de su casa y riesgo de captura/ejecución de tus agentes si falla).
    - Sobornos, sabotaje de suministros de campaña, intercepción de mensajeros reales en el mapa e intentos de incapacitar rivales.
27. **Familia, Herederos y Bodas Dinásticas:**
    - Pool preasignado de **Herederos** en `troops.txt` ligado al cónyuge (`slot 30`), envejecimiento en campaña, tutoría y bodas negociadas por emisarios (para reinos seculares; las Órdenes Militares usan Capítulos y Encomiendas).
28. **Alianzas No Automatizadas, Traiciones y Asuntos Internos:**
    - Tratados evaluados por personalidad (`slot 52`), agravios, honor y fatiga de guerra (con treguas mínimas de 30–40 días e inmunidad post-defección para evitar colapsos en cadena); reyes y vasallos que pueden ayudar de verdad o **traicionar** en plena crisis.
29. **Vías No Violentas, Influencia Política e Inteligencia:**
    - `#14` **Patronazgo de Santuarios, Hospitales y *Madrasas* (*Waqf*):** fundaciones benéficas que dan legitimidad duradera, calman tensiones culturales y abren apoyos diplomáticos.
    - `#15` **Mediación de Disputas y Arbitraje de Sangre (*Sulh* y Treguas de Dios):** juez neutral entre barones, clanes beduinos o gremios, ganando honor, pagos de ambas partes y favores políticos.
    - `#16` **Compra de Cartas de Franquicia, Ciudadanía y Títulos Menores:** invertir fortuna comercial en exenciones aduaneras y títulos honoríficos en cortes necesitadas de liquidez.
    - `#17` **Diplomacia de Regalos Exóticos y Embajadas Culturales:** presentes históricos (halcones, sedas bizantinas, manuscritos, caballos árabes, medicinas) ajustados al gusto de cada gobernante.
    - `#19` **Red de Tratos con los *Hashashin* (Masyaf y Alamut):** comprar inteligencia diplomática, inmunidad o la táctica de la "daga en la almohada" para forzar la retirada de un rival sin asesinato.
    - `#20` **Influencia ante el Patriarcado Latino y los *Ulemas*:** solicitar arbitrajes de paz, sanciones morales, levantamiento de embargos o legitimación sobre poblaciones de distinta fe.
    - `#21` **Contrabando Estratégico y Embargos de Guerra:** respetar embargos papales/sultánicos de hierro, madera naval y caballos o romperlos clandestinamente con grandes ganancias y riesgo político.
    - `#22` **Asilo Político y Captación de Exiliados:** refugiar nobles caídos, artesanos o mercaderes perseguidos a cambio de derechos dinásticos, técnicas productivas o redes extranjeras.
    - `#23` **Espionaje Económico y Manipulación de Mercados:** agentes que anticipan hambrunas, compras militares o ataques a rutas para acaparar bienes y dominar precios.
    - `#24` **Intercambio de Huéspedes de Honor (*Aman* / Rehenes Diplomáticos):** sellar pactos y treguas intercambiando jóvenes nobles tratados con distinción para desincentivar rupturas traicioneras.
30. **Geopolítica Externa y Mundo Reactivo del Siglo XII:**
    - `#41` **Embajadas Externas de Bizancio, Roma y Bagdad:** emisarios externos con subsidios condicionados, demandas de tregua, cupos de seda imperial o sanciones diplomáticas.
    - `#42` **Rivalidad Comercial entre Órdenes Militares y Comunas Italianas:** mediar por comisión, aliarse con un bloque o aprovechar fricciones portuarias entre Templarios, Hospitalarios y comunas italianas.
    - `#39/#96/#97` *(Fusión)* **Eventos Históricos Dinámicos, Oleadas y Desastres del Levante:** llegadas de flotas cruzadas de primavera a Acre/Tiro y columnas orientales a Damasco/El Cairo, junto a terremotos en Siria (que dañan murallas concretas y abren ventanas de asedio), plagas de langostas y grandes caravanas del *Hajj* que sacuden precios, bandidaje y contratos de socorro.

### Pilar 7 — UI Gráfica Moderna, HUD Táctico y Pulido Visual *(Spec #10)*

#### Spec #10 (`ui-and-visual-overhaul`)
31. **Presentaciones Unificadas (`1000x750`) y Atmósfera Visual Base:**
    - Paneles claros (prototipables en OpenPencil si lo apruebas antes): **Libro de Casa y Hueste**, **Panel de Aldeas y Suministros**, **Mesa de Diplomacia, Dinastía e Intriga** y **Consejo Táctico de Batalla**, junto con pulido visual/ENB compatible con Wine/Linux.
32. **HUD de Batalla y Feedback Táctico (`#101–#110`):**
    - `#101` Rueda radial de órdenes tácticas estilo portulano (`prsnt_battle`, operando como presentación modal con pausa táctica nativa en Warband 1.174 para elegir con ratón/tecla sin bloquear la cámara; cámara lenta opcional solo si se adopta WSE2); `#102` Minimapa cartográfico en pergamino con relieve, brújula y vectores (`prsnt_mini_map`); `#103` Tarjetas compactas de estado por división (`0–8`); `#104` Indicador radial de durabilidad del escudo y contador de munición; `#105` Barra dual de proporción y moral con marcadores de oleadas (`prsnt_troop_ratio_bar`).
    - `#106` Registro de bajas filtrado con iconos de daño; `#107` Indicadores direccionales de impacto y bloqueo; `#108` Sellos proyectados en el horizonte (`position_get_screen_projection`) para refuerzos/oficiales; `#109` Medidor de preparación para salvas y *Karr wa-Farr*; `#110` Overlay de rutas y ventajas de terreno en la vista táctica (`Backspace`).
33. **Mapa de Campaña y Navegación (`#111–#120`):**
    - `#111` Barra superior unificada de estatus de campaña (denares, balance, comida, agua, moral, fecha); `#112` Medallón astrolabio de hora, terreno y desgaste climático; `#113` Capas y filtros visuales en el mapa estratégico (`prsnt_world_map`); `#114` Tooltips jerarquizados para asentamientos y ejércitos; `#115` Notificaciones tipo *toast* con sello de lacre.
    - `#116` Rastreador lateral plegable de misiones y contratos; `#117` Anillos de alcance de patrullas, asedio y refugio; `#118` Buscador y salto rápido de feudos, señores y oasis; `#119` Micro-emblemas de estado sobre asentamientos (`map_icons.txt`); `#120` Marcadores personales fijables en el mapa portulano.
34. **Gestión de Inventario, Mercado, Comercio y Economía (`#121–#130`):**
    - `#121` Comparador visual lado a lado de equipamiento (`prsnt_equipment_overview`); `#122` Filtros por categoría y ordenación rápida en botín e inventario; `#123` Insignias de precio relativo (`Ganga`/`Normal`/`Caro`) y margen comercial; `#124` Desglose visual con barras del balance semanal (`prsnt_budget_report`); `#125` Medidor de carga y penalización real de velocidad.
    - `#126` Banda de provisiones con días de autonomía y bono de variedad; `#127` Candado de protección y vista previa de venta masiva (`prsnt_auto_sell_options`); `#128` Resaltado claro de requisitos incumplidos (`prsnt_all_items`); `#129` Antigüedad de rumores y rutas en el Libro de Comercio (`prsnt_trade_ledger_basic`); `#130` Tarjeta de amortización al comprar talleres o usar banca (`prsnt_bank_quickview`).
35. **Gestión de Tropa, Árbol de Unidades, Compañeros y Corte (`#131–#140`):**
    - `#131` Árbol de tropas interactivo con roles y vista previa de equipo (`prsnt_faction_troop_trees`); `#132` Matriz visual de equipamiento de compañeros con alertas (`prsnt_companions_overview`/`prsnt_jq_companions_quickview`); `#133` Diagrama de afinidad y compatibilidad interna; `#134` Gestor de guarniciones por lotes (`+1`/`+5`/`+10`/`Todos`) con cálculo salarial en vivo; `#135` Dosier de señores con estandarte, personalidad y feudos (`prsnt_taragoth_lords_report`/`prsnt_kmt_lord_holdings`).
    - `#136` Resumen de ascensos disponibles y mejora agrupada (`prsnt_party_size_and_morale`); `#137` Gráfico de composición al configurar divisiones (`prsnt_prebattle_custom_divisions`); `#138` Organigrama visual de la Corte y cargos vacantes; `#139` Semáforo de salud, recuperación y riesgo de deserción; `#140` Panel compacto de destacamentos, capitanes y patrullas activas.
36. **Estética General, Menús, Códice del Levante y Accesibilidad (`#141–#150`):**
    - `#141` Tema visual dinámico Cruzado vs. Islámico (cenefas, sellos, geometría *girih*); `#142` Jerarquía tipográfica dual con numerales tabulares y sombra de contraste; `#143` Pantallas de carga estilo manuscrito con micro-guías y citas del siglo XII; `#144` Informe post-batalla visual (`prsnt_mod_battle_report`); `#145` Códice del Levante (enciclopedia visual integrada).
    - `#146` Barra inferior de atajos contextuales sincronizada (`prsnt_redefine_keys`); `#147` Presets de escala y densidad en `prsnt_mod_option` (1080p, 1440p+, Minimalista); `#148` Modo de alto contraste y daltonismo con diferenciación por forma; `#149` Creación de personaje con mapa interactivo de origen y vista previa (`prsnt_character_creation`); `#150` Control de opacidad del HUD y modo inmersión/fotografía (`prsnt_helmet_view`).

### Pilar 8 — Campaña por Actos, Endgame, Cinemáticas y Audio Épico *(Spec #11)*

#### Spec #11 (`campaign-acts-endgame-and-cinematics`)
37. **Progresión en 4 Actos y Selector de Perfil de Campaña:**
    - **Objetivos secundarios escalonados sin encarrilar:** *Acto I (Supervivencia y Nombre)*: primer contrato/forajido, fama inicial y grupo propio; *Acto II (Sello y Renta)*: *fief de bourse*/*iqta*, primer negocio/banca o título de torneo; *Acto III (Señorío y Corte)*: feudos rentables, corte cultural y capitanes/heredero; *Acto IV (Corona y Legado)*: elegir vía de victoria y superar la Crisis Final.
    - Selector al iniciar partida entre **Campaña por Actos** y **Sandbox Libre**, con toggles opcionales en `prsnt_mod_option` para mecánicas exigentes (calor, fatiga, agua).
38. **4 Condiciones de Victoria Real + Crisis de Fin de Juego:**
    - *Hegemonía Militar:* controlar Jerusalén + 3 plazas clave (Acre, Damasco, Antioquía o Alejandría) y resistir la **Contraofensiva Final** (Gran Cruzada europea o Yihad unificada desde Egipto/Bagdad).
    - *Paz del Levante (Diplomática):* alianzas/treguas hegemónicas y reconocimiento de potencias externas como árbitro supremo.
    - *Príncipe Mercader (Económica):* dominar monopolios, red de *fondacos*, solvencia máxima y financiar la reconstrucción de Tierra Santa.
    - *Gran Maestre (Orden Militar):* asegurar el corredor de peregrinaje (Acre–Jaffa–Jerusalén–Krak) y liderar el Capítulo.
39. **Cinemáticas Únicas en Dos Formatos (3D In-Engine + Manuscritos Iluminados):**
    - **8–10 cinemáticas 3D in-engine** (`mission_cam_animate_to_position` con actores, música y subtítulos) reservadas a momentos cumbre: coronación, nombramiento de Barón/Gran Maestre, boda real, entrada triunfal en Jerusalén, brecha de zapa, duelo de campeones, desembarco anfibio y cierre de victoria.
    - **Secuencias ilustradas estilo manuscrito iluminado** (presentaciones 2D con láminas, transición suave, audio y texto narrado) para hitos frecuentes (abrir *fondaco*, llegada de flota cruzada, terremoto, reliquia recuperada, epílogo).
40. **Voces Épicas *(Fase posterior / opcional — post-núcleo jugable)*, Rumores Vivos y Música Dinámica:**
    - **Doblaje, narraciones y gritos en batalla (ElevenLabs → `.ogg`, Fase posterior):** mejora planificada para después de cerrar el núcleo jugable (`module/Sounds/` + `sounds.txt`), con archivos `.ogg` generados en ElevenLabs para narraciones de Actos/cinemáticas y diálogos decisivos (`play_sound`), más órdenes tácticas, cargas y gritos épicos posicionales 3D en batalla (`agent_play_sound`).
    - **Rumores vivos en tabernas y mercados:** taberneros, peregrinos y mercaderes señalan subastas, ruinas, forajidos con nombre o escaseces activas (3–4 objetivos inmediatos visibles sin buscar en menús).
    - **Paisaje sonoro y música dinámica (`music.txt`):** pistas diferenciadas para mundo cruzado, zocos islámicos, desierto, asedios, victorias y cinemáticas.

### Pilar 9 — Expansión DLC: *Sangre, Honor y Legado de Outremer* *(Specs #12 y #13)*

#### Spec #12 (`dlc-blood-honor-and-legacy`) — 20 Funcionalidades Extras de Alto Valor y Emoción
41. **Épica en el Campo de Batalla y Asedios (`#151–#158`):**
    - `#151` **Guardia Juramentada Personal (*Mesnie* / *Khassakiyya*):** reclutar y bautizar una escolta de élite propia (4–12 veteranos leales hasta la muerte) eligiendo equipamiento, tabardo/heráldica y consigna táctica (*Proteger mi vida* o *Vengarme si caigo*).
    - `#152` **Eventos Heroicos en Vivo ("¡El Rey ha Caído!"):** si un monarca aliado o amigo íntimo cae derribado en batalla, se activa un objetivo urgente de sostener un perímetro defensivo sobre su cuerpo durante 45 segundos; lograrlo evita su captura, gana una deuda de vida (`#36`) y dispara la moral del ejército.
    - `#153` **Traición en Plena Batalla (Cambio de Bando al Cuerno):** si sobornaste o chantajeaste en secreto a un vasallo enemigo descontento antes del choque, al sonar tu cuerno a mitad del combate su contingente baja pendones y carga contra el flanco de su propio rey.
    - `#154` **Grandes Reliquias Sagradas en Campaña (Riesgo estilo Hattin 1187):** la *Verdadera Cruz* o los grandes estandartes califales marchan físicamente al frente otorgando fervor masivo; perderlos en una derrota hunde la moral de todo el reino y dispara una Cruzada o Yihad urgente para recuperarlos.
    - `#155` **Rivalidad Caballeresca (*Enemigo Digno*, estilo Saladino y Ricardo):** reverso luminoso del sistema Némesis (`#92`): combatir limpio y tratar con honor a cautivos de un señor rival honorable forja respeto mutuo (envío de su médico en tregua, corcel de reemplazo si abaten el tuyo y condiciones de paz exclusivas).
    - `#156` **Brulotes Incendiarios (*Fire Ships*) en Bloqueos Navales:** durante cercos costeros (como Acre), lanzar de noche barcazas cargadas de brea y nafta contra una flota bloqueadora superior para quebrar el cerco en medio del caos.
    - `#157` **Guerra Psicológica en Cercos (*Naqqara* y Proclamas):** tambores de guerra ayubíes que desgastan de noche la moral defensora, flechas con salvoconductos en árabe/francés sobre los muros para provocar deserciones, o intimidación implacable a costa del honor.
    - `#158` **Rescate de Aldeas en Tiempo Real:** llegar a una aldea durante un asalto abre una escena dinámica con campesinos y carretas de grano huyendo hacia la torre o mezquita mientras los incursores prenden fuegos; cada familia y carro salvado preserva la prosperidad real del feudo.
42. **Honor, Intriga Personal y Supervivencia en Tierra Santa (`#159–#164`):**
    - `#159` **Juicio por Combate en la *Haute Cour* (*Gage de Bataille*):** ante acusaciones graves de traición, disputas por un feudo o crímenes sin testigos, arrojar el guantelete (o nombrar a un compañero campeón) para decidir el fallo legal a espada limpia frente a la corte.
    - `#160` **Votos Solemnes de Cruzada / *Nadr*:** jurar públicamente en el Santo Sepulcro, el Krak o la Mezquita Omeya una hazaña con límite de tiempo (*"Tomaré Kerak antes del invierno"*, *"Liberaré a mi hermano cautivo"*); cumplirlo atrae voluntarios fervorosos y piedad legendaria, romperlo hunde tu prestigio.
    - `#161` **Ataque Nocturno de los *Fida'i* (*Hashashin*) en tu Tienda:** enemistarse con Masyaf o con un rival implacable expone tu campamento: según tu guardia, despiertas con una daga clavada junto a la almohada y un ultimátum, o luchas por tu vida de madrugada en cota ligera dentro de tu tienda real.
    - `#162` **Infiltración Real Disfrazado en Ciudades Hostiles:** entrar como peregrino o mercader permite sobornar carceleros, sabotear cisternas antes del asedio o citarte con un traidor en el zoco usando Persuasión o idiomas (`#28`) para sortear patrullas antes de desenvainar.
    - `#163` **Heridas Históricas, Epidemias y Medicina del Levante (*Bimaristan* / San Lázaro):** las campañas severas dejan secuelas tratables en los grandes hospitales de Damasco o Jerusalén, desbloqueando incluso la senda heroica de los **Caballeros de San Lázaro** (marcados por la enfermedad pero inmunes al pánico).
    - `#164` **Reparto Tenso del Botín y Motines Pos-Asedio:** al conquistar una gran plaza junto a señores aliados, decidir quién iza su pendón en la ciudadela, cómo se divide el tesoro y si se respeta la ciudad; un reparto egoísta enemista casas aliadas o desata un motín mercenario que deberás sofocar con oro, oratoria o acero.
43. **Legado, Cultura y Gran Final (`#165–#170`):**
    - `#165` **Forja de Armas de Linaje con Nombre Propio:** encargar a maestros armeros de Damasco o Acre una hoja o cota irrepetible pagando lingotes raros y semanas de espera; bautizarla y hacer que acumule renombre e intimidación al abatir caudillos famosos, legándola a tu heredero.
    - `#166` **Fundación de tu Propia Orden Militar o Hermandad *Ribat*:** siendo Rey o gran Barón, otorgar carta fundacional en uno de tus castillos eligiendo regla (*Hospitalaria, Caballería del Desierto, Ingenieros de Asedio*), divisa y armamento para atraer novicios de élite únicos.
    - `#167` **Cacerías Reales de Cetrería y Banquetes de Tregua (*Hudna*):** inspirado en las memorias de Usama ibn Munqidh: organizar cacerías con halcones o banquetes fronterizos durante treguas para forjar amistades transculturales, tantear alianzas o sobrevivir a un "accidente de caza".
    - `#168` **Gran Torneo Internacional de Tregua y Juegos *Furusiya*:** festival bianual en Acre o Damasco que congrega campeones de las 6 facciones en tres disciplinas (**Justa a Lanza**, **Tiro a Caballo *Qabaq*** y **Gran Melé**) frente a reyes espectadores con premios legendarios.
    - `#169` **Sucesión Dinástica Jugable ("El Rey ha Muerto, Viva el Heredero"):** opción para abdicar en la madurez o continuar la campaña encarnando a tu heredero adulto (o sucesor elegido en una Orden) si caes, heredando tierras, arma de linaje, némesis y una **Crisis de Sucesión** inicial.
    - `#170` **Reconstrucción de 5 Maravillas Históricas de Tierra Santa:** megaproyectos de fin de juego en plazas icónicas (*Puerto de la Cadena en Acre*, *Gran Hospital de San Juan en Jerusalén*, *Bimaristan Nur al-Din en Damasco*, *Faro de Alejandría*, *Triple Muralla del Krak*) como sumidero épico de oro con bonos globales de facción.

#### Spec #13 (`dlc-tactical-and-court-ui`) — 20 Mejoras de UI del DLC
44. **UI de Batalla, Despliegue y Asedios (`#171–#177`):**
    - `#171` **Mesa de Arena Pre-Batalla (*Sand Table* de Despliegue):** con reconocimiento previo (`#99`), posicionar divisiones (`0–8`) sobre un croquis topográfico antes de entrar en escena fijando formación y consigna inicial en segundos.
    - `#172` **Mesa Interactiva de Asedio:** croquis cenital de la fortaleza sitiada mostrando integridad de muros, avance de túneles de zapa/contramina, víveres defensores, blancos de fundíbulo y poternas infiltradas antes del asalto.
    - `#173` **Cinta Temporal de Fases en Batalla:** indicador superior discreto en combates largos con cuenta atrás estimada hacia la llegada de columnas de socorro aliadas, el ocaso o el pico de tormenta *khamsin*.
    - `#174` **Arco de Salud de Montura y Termómetro de Fatiga/Calor:** junto al HUD de escudo y munición (`#104`), visualiza la vida/velocidad actual de tu corcel y el desgaste térmico de tu armadura bajo el sol del mediodía (`#69`).
    - `#175` **HUD Cinematográfico de Duelo y Parlamento:** en duelos de campeones (`mt_duel_with_lord`), despeja la pantalla dejando postura, aguante de escudo y una barra viva de reacción moral de ambos ejércitos espectadores ante cada golpe limpio.
    - `#176` **Cámara Táctica Pos-Caída con Avance Rápido (`x2` / `x4`):** al caer inconsciente manteniendo el mando mediante capitanes, ofrece cambio limpio de cámara por división, órdenes activas y aceleración temporal cuando el choque está decidido.
    - `#177` **Selector de *Loadouts* Rápidos del Jugador (3 Perfiles):** tres configuraciones guardables en inventario (*Campal Pesado / Asalto de Muralla / Desierto Ligero*) para alternar equipo en 1 clic antes de luchar bajo calor extremo o en el mar.
45. **UI de Campaña, Guerra y Geopolítica (`#178–#182`):**
    - `#178` **Tarjeta de Pronóstico Táctico Pre-Choque:** modal previo al combate que cruza composición por clase, terreno real de la celda (*wadi*, dunas, vado, llanura), hora solar y bonos de doctrina activos de ambos bandos.
    - `#179` **Carta Náutica y Panel Portuario:** interfaz marítima en puertos con estado de cascos, vientos costeros, tiempos/costos de travesía, bloqueos activos y avistamientos de corsarios.
    - `#180` **Tablero de Sombras (Red de Espionaje e Intriga):** mapa esquemático con agentes infiltrados por corte, semáforo de alerta/contrainteligencia de cada reino, misivas interceptadas y avance de complots o secuestros.
    - `#181` **Árbol Dinástico Interactivo / Tabla del Capítulo:** vista genealógica visual con cónyuge, herederos, tutores y alianzas matrimoniales; en Órdenes Militares conmuta a la **Tabla del Capítulo** con votos de los comendadores hacia el Maestrazgo.
    - `#182` **Cartel de Némesis y Rivales Jurados:** galería en pergamino con retrato 3D (`tableau_mesh`), cicatrices, marcador personal `Victorias / Derrotas`, última ubicación conocida y vista previa de su trofeo único (`#92`/`#155`).
46. **UI de Corte, Economía, Torneos y Progresión (`#183–#190`):**
    - `#183` **Sala Visual de Subastas en Vivo:** presentación con visor 3D del lote o corcel árabe rodeado de retratos de nobles pujadores, indicadores de interés/farol y botones rápidos (`+100d`, `+500d`, *Retirarse*).
    - `#184` **Cuadro de Eliminatorias y Palco de Torneo:** llave visual desde octavos hasta la final, nobles presentes en el palco, cuotas dinámicas y vista previa del premio o título menor en disputa (`#16`/`#168`).
    - `#185` **Tarjetas Ilustradas de Audiencia y Decretos:** pliego visual estilo decreto real/*fatwa* para dilemas de corte (`#37`), indicando qué estamentos respalda cada opción y rangos previstos sobre Tesoro, Piedad, Orden y Lealtad.
    - `#186` **Gestor Unificado de Cautivos, Rescates y Huéspedes *Aman*:** separa prisioneros comunes (entrega por lote a guarnición) de nobles cautivos, mostrando oferta vigente de rescate, peso diplomático en treguas y riesgo semanal de fuga.
    - `#187` **Marco Contextual en Diálogos con Señores:** banda lateral limpia en conversación con personalidad conocida, relación exacta, **favores pendientes (`#36`)**, agravios recientes y lazos familiares sin salir al menú de notas.
    - `#188` **Vitrina 3D de Trofeos, Pendones y Reliquias:** sala interactiva dentro del *Libro de Casa* para examinar en 3D estandartes capturados, armas de némesis y reliquias, eligiendo cuáles exhibir en tienda o capilla por sus bonos pasivos.
    - `#189` **Despacho Semanal Ejecutivo (Pliego Único):** reemplaza la cascada fugaz de mensajes semanales por un resumen plegable de 4 bloques (*Tesoro, Feudos/Obras, Subastas/Rumores, Alertas*) con botones directos de *"Ir allí"* o *"Delegar"*.
    - `#190` **Línea de Tiempo Histórica y Brújula de Victoria:** cronología interactiva de la partida con sellos desbloqueados de los Actos I–IV y medidores claros de avance hacia las **4 Vías de Victoria** y el umbral de la Crisis Final.

---

## 5. Límites Técnicos del Motor Warband 1.174 y Registro Maestro de Slots/Pools

- **IDs posicionales y reserva única de pools (`AGENTS.md`):** Nunca insertar registros dentro de rangos con bucles fijos (`trp_knight_1_1_wife..trp_heroes_end` `373..450` tiene 28 bucles de damas; `p_town_1..p_salt_mine` `25..210` tiene 133 bucles). Todo pool nuevo de V2 **y del DLC** debe añadirse **al final del archivo respectivo en una sola reserva planificada** en `Spec #2` (`src/sof_constants.py`) para que las partidas guardadas de V2 sean compatibles con el DLC sin desplazar IDs:
  - `troops.txt` (después de `trp_companions_discard` `991`): pools preasignados para Consejeros culturales (`12`), Capitanes plebeyos (`8`), Herederos dinásticos (`16`), Caballeros extra de Capítulo (`12`), Némesis/Forajidos con nombre (`24`), Agentes/Infiltrados y *Fida'i* (`16`), Guardia Juramentada personal (`12` plantillas + cofre auxiliar de *loadouts* `3`) y tropas de Orden Militar propia (`12`).
  - `item_kinds1.txt` (al final): plantillas reservadas para Armas/Armaduras de Linaje (`#165`, `16` ranuras personalizables vía *item modifiers*/strings), Grandes Reliquias Sagradas (`#154`, `6`) y Trofeos/Pendones físicos (`#90`/`#188`, `20`).
  - `party_templates.txt` y `scenes.txt` (al final): `pt_relief_column`, flotillas corsarias/auxiliares, brulotes (`#156`), caravanas del *Hajj* y plantillas reutilizables de escenas (puentes/vados, abordaje naval, playa anfibia, muralla con zapa, ciudadelas concéntricas, tienda nocturna *Fida'i* y rescate de aldea).
- **No superar 10 reinos activos:** los slots de facción `120–169` almacenan tratados por pareja indexados al tamaño de reino actual.
- **Registro maestro de slots libres asignados (`src/sof_constants.py`):**
  - **Troop slots (`400–499`, máximo actual `373`):**
    - `400–409`: Escalafón social acumulativo, cargo activo en corte, confianza de comandante y legado personal (`#28`).
    - `410–424`: Compañeros y capitanes plebeyos (confianza, respeto, vínculo, rol de destacamento y reparto).
    - `425–439`: Dinastía, herederos, envejecimiento, tutoría, votos solemnes (`#160`), heridas/medicina (`#163`) y sucesión jugable (`#169`).
    - `440–454`: Sistema Némesis (`#92`), Rivalidad Caballeresca *Enemigo Digno* (`#155`), marcador `V/D`, cicatrices y pacto secreto de traición al cuerno (`#153`).
    - `455–469`: Banca Templaria/*Hawala*, solvencia crediticia (`#34`), préstamos/prendas a señores (`#12`) y favores contables (`#36`).
    - `470–484`: Guardia Juramentada (`#151`), veteranos con apodo (`#93`), Orden propia (`#166`), arma de linaje vinculada (`#165`) e índice de *Loadout* rápido (`#177`).
    - `485–499`: Red de espionaje personal, reputación en gremios (`#25`), epítetos dinámicos (`#27`) y margen libre de seguridad.
  - **Party slots (`600–699`, máximo actual `500`, reservados `555–557`, `900`, `996–999`):**
    - `600–614`: Suministros de campaña (agua/forraje), desgaste climático, doctrinas (`#89`), campamento fortificado (`#73`) y atalayas (`#76`).
    - `615–634`: Economía profunda de aldeas (`#18`), milicias locales, convivencia cultural (`#38`), flujos de refugiados (`#40`) y estado de rescate en vivo (`#158`).
    - `635–654`: Políticas arancelarias (`#9`), *fondacos* (`#3`), almacenes (`#49`), monopolios (`#7`), subastas (`#6`/`#183`) y las 5 Maravillas Históricas (`#170`).
    - `655–674`: Asedios avanzados (progreso de zapa/contramina `#51/#52`, bloqueo/víveres `#56`, poterna `#58`, guerra psicológica `#157`) y datos de la Mesa de Asedio (`#172`).
    - `675–689`: Navegación portuaria, estado de cascos, brulotes (`#156`), corsarios (`#63`) y bloqueos marítimos (`#65`/`#179`).
    - `690–699`: Ubicación física de Grandes Reliquias (`#154`), columnas de socorro activas y margen libre.
  - **Faction slots (`220–299`, máximo actual `206`):**
    - `220–234`: Fatiga de guerra, treguas *hudna*, embargos (`#21`), inflación temporal (`#43`) y embajadas externas (`#41`).
    - `235–249`: Titulares de grandes cargos de corte y votos de comendadores en el Capítulo de Órdenes Militares (`#181`).
    - `250–264`: Nivel de contrainteligencia/alerta de espionaje (`#180`), relación con Masyaf/*Hashashin* (`#19`/`#161`) y estado de Cruzada/Yihad por Grandes Reliquias (`#154`).
    - `265–279`: Carta fundacional y doctrina de Orden Militar/Hermandad *Ribat* propia (`#166`), bonos globales de Maravillas (`#170`) y mecenazgo erudito (`#29`).
    - `280–299`: Estado de los Actos I–IV, contadores de las 4 Vías de Victoria, umbral de la Crisis Final (`Spec #11`/`#190`) y margen libre.
- **Seguridad con partidas (`p_main_party == 0`):** Validar siempre `(gt, ":party_id", 0)` antes de `party_is_active` o `remove_party`.
- **Rendimiento:** Mantener bucles de economía, suministros, agravios y envejecimiento en triggers escalonados (`6h`/`24h`/`168h`), nunca con `try_for_parties` frecuentes, y respetar el límite de agentes simultáneos en batalla al spawnar refuerzos o cambios de bando en vivo.

---

## 6. Secuencia Ordenada de Specs OpenSpec

1. **`module-system-pipeline`** *(Propuesta lista para aplicar)*: Descompilador `.NET 10` + compilador Python 3 + verificación 100 % token a token.
2. **`baseline-stability-fixes`**: Parche de bugs críticos v2.3 (fuertes, demolición y salarios de outposts, *Freelancer*, UI políticas, *Auxiliary/Change Commander*, enlace rápido de rangos, limpieza de triggers) + alta inicial de `src/sof_constants.py` y pools posicionales reservados.
3. **`tactical-battles-and-epic-war`**: Reparación de *spear bracing*/*shield bash*, oleadas simétricas, formaciones *La Boîte*, *Karr wa-Farr*, lluvias de flechas a `0.2s`, retirada con retaguardia/bagaje, refuerzos en vivo, parlamentos/duelos, clima/terreno del Levante (*khamsin*, calor, noche, vados, emboscadas), doctrinas, estandartes, fatiga, némesis, veteranos y crónica militar.
4. **`sieges-naval-and-levant-warfare`**: Asedios avanzados (zapa/contraminas, infiltración nocturna, contrabatería, fuego griego, bloqueo, rendición honrosa, traición, *sorties*, ciudadelas concéntricas), combate naval/costero/anfibio y campamento vivo (empalizadas, herrería móvil, caza limpia, atalayas).
5. **`levant-economy-and-honorable-wealth`**: Enriquecimiento sin saqueo (Banca Templaria, *Hawala*, *fondacos*, ciclos de especias/seda, *commenda*, subastas, monopolios, talleres gremiales, aranceles, *khans*, contratos cívicos, préstamos, cría de caballos, ingeniería, crisis monetarias) y herramientas modernas (órdenes automáticas, corresponsales, alertas de liquidez, viaje en caravana, almacenes, agenda).
6. **`commoner-ascent-villages-tournaments`**: Escalafón acumulativo desde plebeyo, torneos con títulos menores/patrocinio (anti-grindeo), confianza de comandante, agravios por asesinatos, gestión rentable de aldeas, tablones por gremio/forajidos, hitos, epítetos, legados, escoltas de peregrinos/*Hajj* y caravanas, expediciones/reliquias, encargos de Órdenes/cofradías y convoyes.
7. **`household-advisors-and-garrisons`**: Ayudante de campamento, corte cultural con poderes únicos por cargo, consejero proactivo (interno vs. guerra), reclutadores, guarniciones/patrullas con topes sanos, audiencias de corte, convivencia cultural y colonización por refugiados.
8. **`companions-and-captains`**: Lealtad gradual por favores, capitanes plebeyos con hueste propia y ascenso a barón/comendador.
9. **`living-diplomacy-dynasty-intrigue`**: Secuestro de lores/princesas, espionaje económico/militar y sabotaje, herederos y bodas dinásticas (vs. Capítulos de Órdenes Militares), alianzas por interés, traiciones, patronazgo *Waqf*, arbitraje *Sulh*, regalos culturales, *Hashashin*, clero/ulemas, embajadas externas y eventos/oleadas/desastres del Levante.
10. **`ui-and-visual-overhaul`**: Paneles unificados (`1000x750`), HUD táctico moderno (`#101–#110`), filtros y herramientas en mapa portulano (`#111–#120`), comparadores de comercio/equipo (`#121–#130`), gestor visual de tropas/corte (`#131–#140`), Códice del Levante, temas Cruzado/Islámico, tipografía legible y accesibilidad (`#141–#150`).
11. **`campaign-acts-endgame-and-cinematics`**: Progresión en 4 Actos, selector Campaña/Sandbox, 4 vías de victoria con Crisis Final, cinemáticas 3D in-engine y manuscritos iluminados, rumores vivos, música dinámica y capa posterior opcional de voces ElevenLabs (`.ogg`).
12. **`dlc-blood-honor-and-legacy`** *(DLC)*: Las 20 funcionalidades extras de alto impacto emocional (`#151–#170`: Guardia Juramentada, eventos heroicos en vivo, traición al cuerno, Grandes Reliquias físicas, *Enemigo Digno*, brulotes, guerra psicológica, rescate de aldeas, Juicio por Combate, votos solemnes, emboscadas *Fida'i*, infiltración urbana real, medicina/San Lázaro, motines pos-asedio, armas de linaje, Orden propia, cetrería/banquetes, torneo *Furusiya*, sucesión jugable y 5 Maravillas Históricas).
13. **`dlc-tactical-and-court-ui`** *(DLC)*: Las 20 mejoras avanzadas de UI (`#171–#190`: *Sand Table* pre-batalla, Mesa de Asedio, cinta de fases, arco de montura/calor, HUD de duelo, cámara pos-caída `x2/x4`, 3 *loadouts*, pronóstico pre-choque, carta náutica, Tablero de Sombras, árbol dinástico/Capítulo, cartel de Némesis, sala 3D de subastas, llave de torneo, tarjetas de audiencia, gestor de cautivos/*Aman*, marco en diálogos, vitrina 3D de trofeos, despacho ejecutivo semanal y línea de tiempo/brújula de victoria).

---

## 7. Acotes de Diseño, Equilibrio y Cortes Jugables

### Acotes para evitar micromanagement y bloqueos del motor
- **`#9` Aranceles diferenciados:** acotar a **3 políticas simples por ciudad** (*Libre comercio / Equilibrado / Proteccionista*).
- **`#43` Devaluación de divisas:** Warband maneja una sola moneda (denares); implementar como **evento temporal de inflación y precios** en un reino, sin múltiples divisas ni tipo de cambio.
- **`#32` Cría de caballos y `#49` Almacenes:** operar como **mejoras automáticas** de feudo o taller, sin microgestión semanal manual.
- **Escenas 3D costosas (`#51/#52`, `#60`, `#62`, `#64`, `#156`, `#158`, `#161`):** usar **plantillas reutilizables** (1–2 escenas de abordaje/brulotes, 1 playa de desembarco, 1 variante de muralla con brecha de zapa, 1 tienda real nocturna para *Fida'i* y reutilizar escenas de aldea con *entry points* dinámicos para rescates `#158`), aplicando fortificación concéntrica (`#60`) solo a **3 plazas icónicas** (Jerusalén, Krak des Chevaliers y Kerak).
- **Desgaste (`#69` calor, `#91` fatiga, `#163` heridas/epidemias y agua) y `#169` muerte/sucesión:** progresivos, legibles y configurables en `prsnt_mod_option` (sucesión por caída mortal opcional; abdicación voluntaria siempre disponible).
- **`#151` Guardia Juramentada, `#166` Orden propia y `#177` *Loadouts*:** equipar desde inventario de plantillas dedicadas sin crear cientos de ítems dinámicos (Warband tiene catálogo fijo en `item_kinds1.txt`; las armas de linaje `#165` usan un pool reservado de 16 ítems únicos + `str_store_string` para su nombre grabado).
- **Rueda radial (`#101`), *Sand Table* (`#171`) y escala (`#147`):** rueda radial y mesa de arena ejecutadas como **presentaciones modales con pausa táctica nativa** (cámara lenta opcional solo bajo WSE2); todas las presentaciones (`#101–#150` y `#171–#190`) estandarizadas en lienzo `1000x750` con márgenes seguros para 1080p y 1440p.

### Equilibrio económico (sumideros de oro)
- Para compensar las vías rentables sin saqueo, el exceso de riqueza tiene destinos escalonados desde mitad hasta final de campaña: construir y mejorar fortalezas, financiar *waqf*/hospitales, armar capitanes y tu Guardia Juramentada (`#151`), fletar flotas auxiliares, pujar en subastas (`#183`), forjar armas de linaje (`#165`), fundar tu propia Orden Militar (`#166`) y levantar las **5 Maravillas Históricas de Tierra Santa (`#170`)**.

### Plan de desarrollo en 5 Fases jugables
1. **Fase 1 — Cimientos (`Specs #1–#2`):** Pipeline `.NET 10` + Python 3 con round-trip 100 %, reserva maestra de slots/pools en `src/sof_constants.py` y bugs críticos de v2.3 corregidos.
2. **Fase 2 — Bucle base adictivo (`Spec #3`, núcleo `#5` y `#6`):** Batallas tácticas + 4 vías ricas sin saqueo (banca, escoltas, forajidos, aldeas) + Actos I–II y primeras láminas iluminadas.
3. **Fase 3 — Gran campaña y Endgame (`Specs #4`, `#7`, `#8`, `#9`, `#11`):** Asedios/naval, corte, capitanes, diplomacia/intriga, Crisis Final y cinemáticas 3D clave.
4. **Fase 4 — Pulido visual y voces (`Spec #10` + capa de audio `Spec #11`):** UI unificada (prototipando pantallas clave en OpenPencil), HUD portulano, Códice del Levante y mejora posterior de voces con ElevenLabs (`.ogg` en `module/Sounds/` y `sounds.txt`).
5. **Fase 5 — Expansión DLC *Sangre, Honor y Legado de Outremer* (`Specs #12–#13`):** Las 20 mecánicas épicas (`#151–#170`) y las 20 interfaces tácticas/cortesanas avanzadas (`#171–#190`), apoyadas directamente sobre los slots y pools ya preasignados en Fase 1 sin romper partidas guardadas.

---

## 8. Lista de Arranque para Empezar a Codificar

Cuando retomes el proyecto para programar, todo está preparado para arrancar en orden estricto sin retrabajo:

1. **Aplicar `Spec #1` (`module-system-pipeline`):**
   - La spec ya está redactada y lista en [`openspec/changes/module-system-pipeline/`](../openspec/changes/module-system-pipeline/proposal.md) (`proposal.md`, `design.md`, `specs/`, `tasks.md`).
   - Ejecutar `/opsx:apply` en la rama `feature/module-system-pipeline` para construir `tools/decomp_cli/` (`.NET 10`), generar `src/` (Python 3), crear `tools/build.py` y validar 100 % de paridad con `tools/verify_roundtrip.py` manteniendo `git diff main -- module/` vacío.
   - Ejecutar `tools/sync.sh` y verificar arranque limpio en Warband (`rgl_log.txt` sin errores), abrir PR a `dev` y archivar con `/opsx:archive`.
2. **Proponer y aplicar `Spec #2` (`baseline-stability-fixes`):**
   - Crear rama `feature/baseline-stability-fixes` desde `dev` y generar su spec con `/opsx:propose`.
   - Incluir desde el primer commit `src/sof_constants.py` con el **Registro Maestro de Slots y Pools** de la Sección 5 (incluyendo las reservas del DLC `#151–#190`) y corregir los bugs verificados de la Sección 2.
3. **Iterar Fases 2 → 5 spec por spec (`Specs #3–#13`):**
   - Cada bloque sigue el mismo ciclo: `/opsx:propose` → tu aprobación → `/opsx:apply` (con prototipo previo en OpenPencil para las pantallas de `Spec #10` y `Spec #13`) → prueba en juego con `tools/sync.sh` → PR a `dev`.
