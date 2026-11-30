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
| **2. Sargento / Campeón de Torneo** | Mérito en *Freelancer*, victorias limpias con baja mortalidad o racha de torneos en dificultad real. | **Títulos menores y patrocinio** (*Campeón de la Ciudad*, *Justador Real*); enviar un **reclutador pequeño** a aldeas amigas; entrenar milicias locales; aceptar encargos encubiertos básicos (rastreo, sobornos menores). *(El reclutador/espionaje menor se activa al llegar a las Specs #4/#6).* | Conserva prestigio en torneos, voluntarios veteranos y operaciones de campo. |
| **3. Titular de *Fief de Bourse* / *Iqta* (o Bailío)** | Alta relación + renombre/torneos ante un Rey o Emir (exige servirle activamente; máx. 1 estipendio activo ampliable). | **Renta semanal garantizada** ligada a aduanas/mercados de una ciudad leal (a cambio de acudir a la leva cuando el Mariscal llame); derecho a reclutar **caballeros locales**; construir **Outpost** propio (`Rank >= 3`) y patrullas de camino; acceso al **Intendente/Chambelán formal** y espionaje menor. | Conserva la renta mientras sirva con lealtad y la ciudad siga en manos del reino; conserva red de informantes. |
| **4. Barón / Señor de Aldea o Castillo** | Concesión de aldea/castillo (o conquista propia, sujeta a legitimidad ante el *Haute Cour*). | **Gestión económica profunda y rentable de aldeas**; **guarniciones** con manutención real en aldeas fortificadas/castillos/fuertes; **Condestable/Mariscal** propio; nombrar **Capitanes plebeyos** con partida propia; pedir columnas de socorro a tus fortalezas; juicios locales (*Cour des Bourgeois* / *Mazalim*). | Conserva toda la gestión directa de aldeas, patrullas, guarniciones y capitanes aunque luego reciba una corona. |
| **5. Gran Oficial Real de Corte** *(Cargo dentro de un reino)* | Nombrado por el Rey/Sultán o elegido en corte (1 silla por rol; incompatible con deserción): | **Poder único por silla:**<br>• **Senescal / Wazir:** políticas fiscales/aduaneras, castillos reales, consejo en ausencia del rey.<br>• **Condestable / Atabeg:** convocar la **leva real y Consejo de Guerra**, dirigir ejércitos aliados y juzgar deserciones.<br>• **Canciller / Qadi:** enviar **emisarios propios**, canje/rescate formal de prisioneros, pactos comerciales y proponer bodas. | Si luego es coronado, conserva maestría de corte (menores costos y mejores bonos) o delega cada silla en un compañero/barón. |
| **6. Rey / Sultán (o Gran Maestre)** | Independencia, sucesión o inicio rápido `$jugador_rey > 0` (arranca ya en Rango 6). | Elevar **Barones/Comendadores** (incluidos amigos plebeyos); asignar cargos de Corte y *fiefs de bourse* a vasallos; **diplomacia total** (alianzas, treguas *hudna*, bodas reales de hijos/herederos, o elecciones de Capítulo en Órdenes); **intriga mayor** (secuestrar lores o princesas, fomentar revueltas/traiciones); resolver crisis internas del reino. | Mantiene intactas todas las facultades de campamento, aldeas, batallas e intriga, o las delega en su consejo. |

---

## 4. Catálogo Completo de Funcionalidades (V2)

### Pilar 1 — Herramientas y Estabilidad Base *(Prerrequisitos)*
1. **Pipeline Descompilador + Module System Python 3 (`module-system-pipeline` — Spec #1):**
   - CLI `.NET 10` (`tools/decomp_cli/`) + compilador Python 3 (`src/`, `tools/build.py`) + verificación 100 % token a token (`tools/verify_roundtrip.py`).
2. **Parche de Estabilidad Crítica Base v2.3 (Spec #2):**
   - Arreglar `outpost_demolish` (guardia `party_id > 0`, cobrar 500d, limpiar `slot 7`, `leave_encounter`) y añadir cobro de salarios (50 % guarnición / 100 % patrulla con `slot 300`) en `prsnt_budget_report` para cerrar el lavado de tropas gratis.
   - Arreglar el crash de `fort_inspect` / `setup_fort_scene` / `mt_fort_visit` e incluir `p_outpost_1..2` y `p_fort` en `player_join_faction` / `player_leave_faction`.
   - Arreglar diálogo de retorno tras captura en *Freelancer* (`$freelancer_state == 3`) y bloquear outposts/capitanes mientras estés alistado.
   - Arreglar conflicto *Auxiliary Player* vs. *Change Commander* y el bug de `slot 206` en `prsnt_dplmc_policy_management`.
   - Inicializar rangos correctamente en los inicios rápidos `$jugador_rey = 1..7`.

### Pilar 2 — Batallas Tácticas Avanzadas y Guerras Épicas (Spec #3)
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

### Pilar 3 — Ascenso desde la Plebe, Torneos, Confianza y Aldeas Rentables (Spec #4)
9. **Torneos Relevantes con Títulos Menores y Patrocinio:**
   - Corregir `tpe_noble_reaction_to_win` (`slot 52`), exigir dificultad real mínima y cooldown de 30 días por ciudad (anti-grindeo); encadenar victorias frente a una corte dispara **títulos menores honoríficos**, patrocinios nobles y ofertas de un *fief de bourse* sin depender solo de la guerra.
10. **Liderazgo Inteligente, Confianza Popular y Consecuencias Morales:**
    - Recompensar victorias limpias con bajas controladas (sube **Confianza de Comandante** y atrae voluntarios de aldeas/suburbios) y penalizar batallas suicidas ("mataderos") o **asesinatos injustos / saqueos gratuitos** (dispara revueltas, rechazo a reclutar aunque haya relación neutra y deserciones).
11. **Gestión Profunda y Rentable de Aldeas:**
    - Sustituir las minas ahistoricas (`slots 128/129`) por mejoras productivas medievales reales (**irrigación, molino, mercado local, herrería/taller, granero**), balanceando ingresos netos semanales reales (topados en rango sano `500–1.300d/sem` tras descontar mantenimiento), impuestos vs. descontento, **milicia defensiva propia** y suministro de víveres/reclutas hacia tu castillo/ciudad (con pausa de 7–14 días si la aldea es saqueada).

### Pilar 4 — Servidumbre, Consejeros Proactivos, Guarniciones y Patrullas (Spec #5)
12. **Ayudante de Campamento y Corte Cultural Evolutiva:**
    - Ayudante/Intendente disponible desde el campamento siendo plebeyo; al tener feudos/reino, los consejeros toman nombres y facultades culturales reales (*Senescal, Condestable, Mariscal, Chambelán, Canciller, Bailío* vs. *Wazir, Atabeg, Hajib, Qadi, Muhtasib*) según la Sección 3.
13. **Consejero Proactivo (Interno vs. Guerra), Reclutadores, Guarniciones y Patrullas:**
    - Informe del Consejo que evalúa finanzas, descontento, guarniciones y amenazas antes de recomendar guerra o estabilidad interna.
    - Envío de reclutadores por el mapa, guarniciones escalables y patrullas con límites por rango/feudo (evitando spam en el mapa mundial y respetando costos reales de mantenimiento).

### Pilar 5 — Compañeros, Lealtad Ganada y Capitanes No Nobles (Spec #6)
14. **Confianza Gradual y Favores Personales:**
    - Los compañeros ganan **Confianza, Respeto y Vínculo** con el tiempo mediante favores, victorias limpias y trato justo (no por pagarles en una taberna).
15. **Capitanes Plebeyos y Ascenso a Barón:**
    - Amigos de alta confianza pueden dirigir partidas independientes (capitanes con límite total sano de 3–5 partidas activas) o ser elevados por un Rey a **Barón / Comendador** (arreglando el bug actual que permite dar feudos siendo mero vasallo o duplica estandartes), generando fricción manejable en la nobleza tradicional.

### Pilar 6 — Diplomacia Viva, Dinastía, Intriga y Secuestros (Spec #7)
16. **Intriga Encubierta y Secuestros ("Como en la Vida Real"):**
    - Planificar desde tu red de espías/compañeros el **secuestro de un lord o de una princesa** (costo en oro, preparación, alerta de vigilancia creciente por reino y cooldown de 30–60 días para evitar abuso): rescates altos, chantaje de tregua/neutralidad o presión matrimonial (con duro costo de honor, odio de su casa y riesgo de captura/ejecución de tus agentes si falla).
    - Sobornos, sabotaje de suministros de campaña, intercepción de mensajeros reales en el mapa e intentos de incapacitar rivales.
17. **Familia, Herederos y Bodas Dinásticas:**
    - Pool preasignado de **Herederos** en `troops.txt` ligado al cónyuge (`slot 30`), envejecimiento en campaña, tutoría y bodas negociadas por emisarios (para reinos seculares; las Órdenes Militares usan Capítulos y Encomiendas).
18. **Alianzas No Automatizadas, Traiciones y Asuntos Internos:**
    - Tratados evaluados por personalidad (`slot 52`), agravios, honor y fatiga de guerra (con treguas mínimas de 30–40 días e inmunidad post-defección para evitar colapsos en cadena); reyes y vasallos que pueden ayudar de verdad o **traicionar** en plena crisis.

### Pilar 7 — UI Legible, Tableros de Mando y Pulido Gráfico (Spec #8)
19. **Presentaciones Unificadas (`1000x750`) y Atmósfera Visual:**
    - Paneles claros (prototipables en OpenPencil si lo apruebas antes): **Libro de Casa y Hueste**, **Panel de Aldeas y Suministros**, **Mesa de Diplomacia, Dinastía e Intriga** y **Consejo Táctico de Batalla**, junto con tipografía nítida, skins Cruzada/Musulmana y pulido visual/ENB compatible con Wine/Linux.

---

## 5. Límites Técnicos del Motor Warband 1.174

- **IDs posicionales y pools preasignados (`AGENTS.md`):** Nunca insertar registros dentro de rangos con bucles fijos (`trp_knight_1_1_wife..trp_heroes_end` `373..450` tiene 28 bucles de damas; `p_town_1..p_salt_mine` `25..210` tiene 133 bucles). Todo pool nuevo (consejeros, capitanes, agentes, herederos, caballeros extra de Órdenes) debe añadirse **al final de `troops.txt` después de `trp_companions_discard` (`991`)** en una sola reserva planificada antes de empezar partida larga, ya que mover `troops.txt` rompe partidas guardadas previas.
- **No superar 10 reinos activos:** los slots de facción `120–169` almacenan tratados por pareja indexados al tamaño de reino actual.
- **Mapa verificado de slots libres:**
  - *Troop slots:* **`400–499`** (máximo actual `373`).
  - *Party slots:* **`600–699`** (máximo actual `500`, `555–557`, `900`, `996–999`).
  - *Faction slots:* **`220–299`** (máximo actual `206`).
- **Seguridad con partidas (`p_main_party == 0`):** Validar siempre `(gt, ":party_id", 0)` antes de `party_is_active` o `remove_party`.
- **Rendimiento:** Mantener bucles de economía, suministros, agravios y envejecimiento en triggers escalonados (`6h`/`24h`/`168h`), nunca con `try_for_parties` frecuentes, y respetar el límite de agentes simultáneos en batalla al spawnar refuerzos en vivo.

---

## 6. Secuencia Ordenada de Specs OpenSpec

1. **`module-system-pipeline`** *(Propuesta lista para revisión)*: Descompilador `.NET 10` + compilador Python 3 + verificación 100 % token a token.
2. **`baseline-stability-fixes`**: Parche de bugs críticos v2.3 (fuertes, demolición y salarios de outposts, *Freelancer*, UI políticas, *Auxiliary/Change Commander*, enlace rápido de rangos y limpieza de triggers).
3. **`tactical-battles-and-epic-war`**: Reparación de *spear bracing*/*shield bash*, oleadas simétricas, formaciones *La Boîte*, *Karr wa-Farr*, lluvias de flechas a `0.2s`, retirada con retaguardia/bagaje, refuerzos en vivo desde castillos/lores, parlamentos/duelos y desgaste por agua/fatiga de guerra.
4. **`commoner-ascent-villages-tournaments`**: Escalafón acumulativo desde plebeyo, torneos con títulos menores/patrocinio (anti-grindeo), confianza de comandante, agravios por asesinatos y **gestión económica rentable y estratégica de aldeas**.
5. **`household-advisors-and-garrisons`**: Ayudante de campamento, corte cultural con poderes únicos por cargo, consejero proactivo (interno vs. guerra), reclutadores, guarniciones y patrullas con topes sanos.
6. **`companions-and-captains`**: Lealtad gradual por favores, capitanes plebeyos con hueste propia y ascenso a barón/comendador.
7. **`living-diplomacy-dynasty-intrigue`**: Secuestro de lores/princesas, espionaje/sabotaje, herederos y bodas dinásticas (vs. Capítulos de Órdenes Militares), alianzas por interés, traiciones y asuntos internos.
8. **`ui-and-visual-overhaul`**: Paneles unificados (`presentations.txt`), tipografía legible y mejora gráfica/atmosférica.
