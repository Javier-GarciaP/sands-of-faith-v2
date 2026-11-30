# Sands of Faith V2 — Mecánicas Históricas y Hoja de Ruta Maestra

> **Propósito:** Plano funcional completo de *Sands of Faith V2*, basado en la historia del Levante en el siglo XII (*Outremer* y reinos zenguíes/ayubíes) y aterrizado sobre el estado real verificado de *Sands of Faith v2.3* (`module/`).
> **Regla:** No tocar los archivos `.txt` directamente hasta que el cambio OpenSpec [`module-system-pipeline`](../openspec/changes/module-system-pipeline/proposal.md) esté implementado y verificado al 100 %. Cada pilar futuro tendrá su propia spec OpenSpec (`proposal`, `specs`, `design`, `tasks`) antes de programarse.

---

## 1. Contexto Histórico (Levante, Siglo XII)

*Sands of Faith v2.3* transcurre en las Cruzadas del siglo XII, entre los Estados Cruzados (*Outremer*) y las potencias musulmanas vecinas:

- **Facciones base (`module/factions.txt`):** `Kingdom of Jerusalem`, `Principality of Antioch`, `Sultanate of Rum`, `Knights Templar`, `Knights Hospitaller`, `Ayyubid Sultanate`, además de la facción del jugador (`Teutonic Knights` como ruta cultural).
- **Movilidad social (*Homines Novi*):** A diferencia de Europa occidental, la escasez de nobles francos en Tierra Santa permitió un ascenso social real: plebeyos, *sargentos* (*servientes*, tropa profesional no noble) y *turcopolos* (caballería ligera y arqueros a caballo locales) podían ganarse un **estipendio monetario (*fief de bourse*)** sobre aduanas o mercados, luego una castellanía y finalmente una baronía por mérito militar (como Barisán de Ibelín).
- **Paralelos islámicos (Zenguíes y Ayubíes):** Capitanes y *mamelucos* ascendían dentro del séquito personal (*askar*) del emir, recibían concesiones fiscales temporales (**iqta**) a cambio de mantener un contingente de caballería, y equilibraban la burocracia civil (*Wazir*, *Qadi*, *Muhtasib*) con regentes militares (*Atabeg*) y chambelanes (*Hajib*).
- **Cargos de Campamento y Corte (*Assises de Jérusalem* vs. *Diwan*):**
  - *Antes de tener tierras (hueste errante / `familia`):* **Intendente** (agua, grano, forraje, pagas y reparto de botín), **Mariscal de Campamento** (orden de marcha, guardias y disciplina), **Capitanes y Escuderos**.
  - *Corte Cruzada:* **Senescal** (finanzas reales, castillos de la corona, preside el *Haute Cour*), **Condestable** (segundo al mando del ejército, mercenarios, justicia militar), **Mariscal** (logística de campaña, monturas, botín), **Chambelán** (servidumbre y juramentos), **Canciller** (sello real y cartas diplomáticas), **Bailío / Vizconde** (regencia regional / *Cour des Bourgeois* para justicia urbana y mercantil).
  - *Corte Islámica:* **Wazir** (finanzas y *Diwan*), **Atabeg** (regente/comandante militar), **Hajib** (chambelán/acceso al sultán), **Qadi** (ley, tratados y moral), **Muhtasib** (inspector de mercados, pesos y disciplina del campamento).
- **Economía rural, aldeas y legitimidad:** La mano de obra agrícola (*villani* / *fallahin*) era el sustento real del reino (entregaban entre un tercio y la mitad de la cosecha). Proteger aldeas y castigar saqueadores (como los tribunales de agravios *Mazalim* de Saladino) aseguraba ingresos constantes y voluntarios; los asesinatos injustos, impuestos abusivos o derrotas suicidas provocaban revueltas, huida del campesinado, deserción o colaboración con el enemigo.
- **Diplomacia viva, torneos e intriga:** Las treguas (*hudna*), alianzas y bodas dinásticas (como Sibila o Isabel en Jerusalén) respondían a intereses cambiantes, facciones internas (moderados como Raimundo III de Trípoli frente a halcones como Reinaldo de Châtillon), secuestros y rescates políticos, y resistencia feudal legal (*Assise sur la ligece*). Al mismo tiempo, justas y torneos servían a caballeros pobres y sargentos para ganar fama y patrocinio de señores sin tener que esperar una guerra total.

---

## 2. Inventario Verificado del Mod Base (`module/`)

*Sands of Faith v2.3* ya integra **Diplomacy 4.3**, **Freelancer**, **Custom Commander**, **Auxiliary Player**, **PBOD**, **Tournament Play Enhancement** y **Outposts/Forts** en 1.022 scripts, 379 menús, 104 presentaciones, 3.704 diálogos y 992 tropas:

| Área | Ya existe en la base v2.3 | Límites actuales y bugs verificados |
| :--- | :--- | :--- |
| **Corte y Cargos** | *Chamberlain* (`trp_dplmc_chamberlain`), *Constable* (`trp_dplmc_constable`), *Chancellor* (`trp_dplmc_chancellor`), *Minister* (`$g_player_minister`). | Bloqueados hasta tener aldea/castillo/ciudad; títulos genéricos; sin servidumbre de campamento siendo plebeyo; bug en `prsnt_dplmc_policy_management` (lee el slot `204` dos veces en lugar del `206` para Mercantilismo). |
| **Aldeas, Reclutamiento y Patrullas** | Voluntarios en aldeas, nobles en ciudades (`recruit_nobles`), tropas especiales en capitales, `dplmc_send_recruiter` y `dplmc_send_patrol`. | Plebeyos bloqueados para caballeros, reclutadores y patrullas; las aldeas dan ingresos mínimos, casi no tienen gestión productiva ni memoria de liderazgo o crueldad. |
| **Torneos** | *Tournament Play Enhancement* integrado en `module/`. | Dan dinero de apuestas y poco renombre puntual; ganar varios torneos **no** desbloquea títulos menores, patrocinios ni ofertas de *fief de bourse*. |
| **Vida de Plebeyo (Freelancer)** | Alistamiento en ejércitos de señores (`$freelancer_state`), ascensos, revuelta y deserción. | **Bug verificado:** al ser capturado y liberado (`$freelancer_state == 3`), `conversation.txt` no tiene la rama de diálogo para reincorporarse; hay que retirarse y volver a alistarse. |
| **Puestos Avanzados y Fuertes** | `p_outpost_1`, `p_outpost_2`, `p_fort`, patrullas de vigilancia y guarnición. | **Crash #1:** `outpost_demolish` llama a `remove_party(0)` (borra `p_main_party`) si no hay patrulla activa (`slot 20 == 0`). **Crash #2:** `fort_inspect` ejecuta ops de escena antes de `change_screen_mission`, `setup_fort_scene` omite `jump_to_scene` y `mt_fort_visit` tiene flags inválidos. |
| **Compañeros y Mando** | 19 compañeros (`trp_npc1..19`), ascenso directo a Lord, `prsnt_change_commander`, `$use_player_auxiliary`. | Amistad/lealtad instantánea al pagar en taberna; no existe rango intermedio de capitán plebeyo con tropa propia; **Conflicto:** *Auxiliary Player* sobreescribe `set_player_troop` y rompe *Change Commander*. |
| **Diplomacia, Familia e Intriga** | Pactos (alianza, defensa, comercio, no agresión), familia afiliada para vasallos, revueltas básicas por impuestos. | Tratados demasiado automáticos; **no existen hijos/herederos**, ni espionaje/secuestros por orden del jugador, ni traiciones políticas complejas; las revueltas ignoran asesinatos injustos. |
| **UI y Gráficos** | 104 presentaciones (`prsnt_reports`, `jrider`, `kmt`, `LCO`), UI Cruzada/Musulmana (`user_interface_b.dds`), ENB opcional. | Fuente ilegible ya revertida a la base; menús de texto dispersos sin panel unificado de casa/corte/diplomacia; pulido visual aún verde. |

---

## 3. Escalafón de Rangos y Cargos (Funcionalidades Únicas y Acumulativas)

Principio clave del diseño: **cada rango o cargo abre mecánicas exclusivas propias de su autoridad**, y al ascender **conservas todas las capacidades útiles de los escalones anteriores** (pudiendo además delegarlas en tus ayudantes o vasallos cuando tu reino crece).

| Rango / Cargo | Cómo se alcanza | Funcionalidades ÚNICAS que desbloquea | Qué conserva al seguir ascendiendo |
| :--- | :--- | :--- | :--- |
| **1. Plebeyo / Aventurero** *(Base)* | Inicio de campaña o soldado en *Freelancer*. | Ganarse confianza local ayudando aldeas/caravanas; contratar un **Ayudante de Campamento** (cofre móvil, forrajeo); partidas de exploración pequeñas; ganar reputación de comandante cuidadoso (sin enviar gente al matadero); competir en torneos por fama. | Se conservan la reputación personal, la lealtad de amigos y las opciones de campamento rápido. |
| **2. Sargento / Campeón de Torneo** | Mérito en *Freelancer*, victorias limpias con baja mortalidad o ganar múltiples torneos regionales. | **Patrocinio y títulos honoríficos menores** (ej. *Campeón de Acre / Sargento de Mesnada*); envío de un **reclutador pequeño** a aldeas amigas; entrenar milicias locales; aceptar encargos encubiertos básicos (escolta, rastreo, sobornos menores). | Conserva el prestigio en torneos, acceso directo a voluntarios veteranos y operaciones de campo. |
| **3. Titular de *Fief de Bourse* / *Iqta* (o Alguacil / Bailío)** | Alta relación + renombre/torneos ante un rey o emir (sin necesitar tierras aún). | **Renta semanal garantizada** ligada a aduanas/mercados de una ciudad; derecho a reclutar **caballeros/nobles locales**; **puesto avanzado (Outpost)** y patrullas de camino propias; acceso al **Chambelán/Intendente formal** y primeras operaciones de espionaje/secuestro menor. | Conserva las rentas activas mientras sirva al reino y la red de contactos/espías. |
| **4. Barón / Señor de Aldea o Castillo** | Concesión de aldea/castillo (o conquista propia). | **Gestión económica profunda de aldeas** (irrigación, molino, mercado, talleres, impuestos vs. descontento); **guarniciones** en castillos y aldeas; **Condestable/Mariscal** propio; nombrar **Capitanes plebeyos de confianza** con su propia partida/patrulla; celebrar consejos locales y juicios (*Cour des Bourgeois* / *Mazalim*). | Conserva toda la gestión de aldeas, patrullas, guarniciones y capitanes aunque luego reciba una ciudad o corona. |
| **5. Gran Oficial Real de Corte** *(Cargo dentro de un reino)* | Nombrado por el rey/sultán o elegido en corte por méritos/alianzas (uno por rol): | **Poder exclusivo según el cargo:**<br>• **Senescal / Wazir:** fijar políticas fiscales/aduaneras, administrar castillos reales y presidir el consejo cuando el rey está ausente.<br>• **Condestable / Atabeg:** mandar la leva real en campaña, movilizar guarniciones aliadas y juzgar deserciones.<br>• **Canciller / Qadi:** enviar **emisarios propios**, redactar pactos comerciales, negociar intercambios de prisioneros y proponer enlaces matrimoniales. | Si llega a rey, conserva el dominio experto de la corte (mejores bonificaciones y menos costo de órdenes) o delega cada silla en un compañero/barón. |
| **6. Rey / Sultán** | Independencia o sucesión dinástica. | Crear/nombrar **Barones y Señores** (incluidos amigos plebeyos con fricción nobiliaria); asignar cargos de Corte y *fiefs de bourse* a vasallos; **diplomacia total** (alianzas militares, bodas reales de hijos/herederos, treguas *hudna*); **órdenes secretas de alto nivel** (secuestrar lores o princesas de otros reinos, fomentar revueltas o traiciones); gestionar disputas internas del reino. | Mantiene intactas todas las capacidades personales de campamento, gestión directa de sus aldeas, patrullas, torneos e intriga, o las delega en su consejo. |

---

## 4. Catálogo Completo de Funcionalidades (V2)

### Pilar 1 — Herramientas y Estabilidad Base *(Prerrequisitos)*
1. **Pipeline Descompilador + Module System Python 3 (`module-system-pipeline` — Spec #1):**
   - CLI multiplataforma en `.NET 10` (`tools/decomp_cli/`) + compilador Python 3 (`src/`, `tools/build.py`) + verificador automático token a token (`tools/verify_roundtrip.py`) con paridad del 100 % respecto a `module/` original.
2. **Corrección de Bugs Críticos de la Base v2.3 (Spec #2):**
   - Arreglar `outpost_demolish` (validar `(gt, ":patrol", 0)` antes de borrar la partida, descontar 500 denares, limpiar el slot `7` y salir del encuentro).
   - Arreglar el crash al entrar en fuertes (`fort_inspect`, `setup_fort_scene`, `mt_fort_visit`).
   - Arreglar el diálogo de regreso tras captura en *Freelancer* (`$freelancer_state == 3`).
   - Corregir lectura de Mercantilismo (`slot 206` en lugar de `204`) en `prsnt_dplmc_policy_management`.
   - Resolver el conflicto entre *Auxiliary Player* y *Change Commander* (`prsnt_change_commander`).

### Pilar 2 — Ascenso desde la Plebe, Torneos, Confianza Popular y Aldeas Rentables (Spec #3)
3. **Progresión Social Realista sin Atajos:**
   - Tracking explícito del rango del jugador (`troop` slot `400`+) y de los requisitos para escalar desde plebeyo hasta señor con tierras.
4. **Torneos Relevantes con Progresión y Pequeños Títulos:**
   - Ampliar *Tournament Play Enhancement*: ganar torneos otorga renombre sustancial, mejora relación con los señores y damas presentes en la ciudad, y tras encadenar victorias o destacar frente a un rey/emir dispara **ofertas reales**: títulos honoríficos menores (*Campeón de la Ciudad*, *Justador Real*), patrocinio económico de un noble o acceso a un *fief de bourse* sin depender solo de masacres en batalla.
5. **Liderazgo Inteligente y Confianza del Pueblo:**
   - Medir la tasa de supervivencia y victorias limpias frente a combates suicidas ("ir al matadero"). Ganar cuidando a tu gente aumenta la **Confianza de Comandante**, baja deserciones y atrae voluntarios de aldeas y suburbios incluso antes de ser noble.
6. **Consecuencias por Abusos y Asesinatos Injustos:**
   - Registrar agravios en aldeas, ciudades y facciones (saqueos gratuitos, ejecuciones o asesinatos injustos, extorsión, abandonar aldeas sin defensa).
   - **Alta confianza:** voluntarios orgánicos, milicias leales, víveres más baratos, rumores útiles.
   - **Alto agravio:** revueltas activas, negativa a darte reclutas incluso con relación neutra, deserciones en grupo y mala fama contagiosa entre asentamientos vecinos.
7. **Gestión Profunda y Rentable de Aldeas:**
   - Convertir las aldeas en el motor económico real del jugador y de sus vasallos:
     - **Ingresos reales:** balance claro de renta semanal por producción agrícola, comercio local y peajes.
     - **Obras productivas y mejoras:** irrigación, molino de grano, mercado semanal, herrería/taller local y almacén de víveres (cada mejora sube prosperidad e ingresos reales semanales, no solo un +5 % simbólico).
     - **Control social y defensa:** equilibrar tasa de impuestos vs. felicidad, armar **milicia defensiva** y destacar patrullas que frenen saqueos enemigos mientras estás en campaña.
     - **Cadena de suministro:** excedentes de la aldea abastecen de comida y reclutas a tu castillo o ciudad vinculada.

### Pilar 3 — Servidumbre, Consejeros Proactivos, Guarniciones y Patrullas (Spec #4)
8. **Ayudante e Intendente de Campamento (Etapa Plebeyo):**
   - Desde `mnu_camp`, incluso sin castillo ni aldea, contar con un ayudante de confianza o intendente para gestionar pagas, raciones, misiones pequeñas de reclutamiento y escoltas.
9. **Corte Cultural Evolutiva:**
   - Renombrar y especializar dinámicamente los consejeros según cultura: Cruzada (*Senescal, Condestable, Mariscal, Chambelán, Canciller, Bailío/Vizconde*) o Musulmana (*Wazir, Atabeg, Hajib, Qadi, Muhtasib*), con mecánicas diferenciadas por cargo (ver tabla de la Sección 3).
10. **Consejero Proactivo (Asuntos Internos vs. Guerra):**
    - Panel y diálogo de **Informe del Consejo**: el consejero analiza el estado real (aldeas descontentas, riesgo de revuelta, semanas de tesorería restante, guarniciones débiles, amenazas en frontera) y aconseja concretamente si conviene marchar a la guerra o quedarse resolviendo crisis internas.
11. **Reclutadores Delegados, Guarniciones y Patrullas:**
    - Enviar agentes a reclutar tropas específicas según cultura y regresar por el mapa (con tiempo de viaje y riesgo de emboscada).
    - Permitir guarniciones escalables (en aldeas fortificadas, puestos avanzados seguros, castillos y ciudades) y patrullas configurables para proteger aldeanos y caravanas.

### Pilar 4 — Compañeros, Lealtad Ganada y Capitanes No Nobles (Spec #5)
12. **Vínculo y Confianza Gradual (Sin Amistad Automática):**
    - Un compañero contratado empieza como subordinado profesional. Los slots de **Confianza**, **Respeto** y **Favores Cumplidos** suben compartiendo campañas difíciles, cumpliendo favores personales y evitando muertes innecesarias; bajan por avaricia, crueldad o abandono.
13. **Capitanes Plebeyos con Hueste Propia:**
    - Un amigo de alta confianza puede recibir mando de **Capitán** (usando un pool preasignado de partidas/héroes): recluta su propio grupo pequeño, patrulla rutas asignadas, escolta o te refuerza en batalla **sin necesidad de ser noble**.
14. **Ascenso a Barón y Tensión Aristocrática:**
    - Al ser rey, puedes elevar a tus amigos plebeyos a **Barón / Señor** con título personalizado, enfrentando o negociando el recelo realista de la nobleza tradicional del *Haute Cour* / *Diwan*.

### Pilar 5 — Diplomacia Viva, Dinastía, Intriga y Secuestros (Spec #6)
15. **Decisiones Abiertas e Intriga Encubierta ("Como en la Vida Real"):**
    - **Mandar a secuestrar a un lord o a una princesa:** planificar una operación encubierta desde tu red de espías/emisarios o mediante compañeros de confianza (costo en oro, preparación, probabilidad de éxito según vigilancia de la corte o ruta de viaje).
      - *Si tiene éxito:* el objetivo pasa a cautiverio secreto/formal; abre **rescates altísimos**, **chantaje diplomático** (forzar una tregua o neutralidad), **intercambio por aliados** o **presión para un matrimonio político**, a costa de pérdida de honor y odio profundo de su casa.
      - *Si falla o se descubre:* los agentes son capturados/ejecutados, cae tu honor, se dispara una vendetta familiar o una declaración de guerra inmediata.
    - **Acciones abiertas adicionales:** sobornos a alcaides/comandantes, sabotaje de suministros, pactos secretos con vasallos descontentos y asesinatos políticos (con consecuencias morales y diplomáticas duras).
16. **Familia, Hijos/Herederos y Bodas Dinásticas:**
    - Pool preasignado de **Herederos** en `troops.txt` ligado al cónyuge (`slot 30`), con envejecimiento por días de campaña, tutoría y negociación de bodas entre tus hijos/familiares y príncipes o princesas de otros reinos mediante emisarios.
17. **Alianzas No Automatizadas y Traiciones Reales:**
    - Los reyes e IA evalúan tratados y llamadas a la guerra según personalidad (`slot 52`), agravios previos, honor, desgaste bélico y amenazas reales.
    - Un rey aliado puede ayudarte en campaña o **traicionarte** (romper la alianza, pactar tregua por separado con tu enemigo o apoyar a un rival); igualmente, vasallos maltratados pueden invocar resistencia feudal o cambiar de bando.
18. **Asuntos Internos de Facción:**
    - Resolver disputas entre tus propios barones, juicios públicos, quejas de burgos/aldeas, incidentes fronterizos que amenazan treguas y crisis de sucesión.

### Pilar 6 — UI Legible, Tableros de Mando y Pulido Gráfico (Spec #7)
19. **Pantallas Unificadas en `presentations.txt` (`1000x750`):**
    - Diseño claro (prototipable en OpenPencil si lo apruebas antes):
      - **Libro de Casa y Hueste:** rango actual y desbloqueos, consejeros, reclutadores/patrullas activas, confianza y destacamentos de compañeros.
      - **Panel de Aldeas y Reino:** ingresos reales por aldea, mejoras construidas, nivel de felicidad/agravios, guarniciones y alertas del consejero.
      - **Mesa de Diplomacia, Dinastía e Intriga:** árboles familiares/herederos, tratados (*hudna*, alianzas), riesgo de traición y operaciones encubiertas (espías, secuestros, sobornos).
20. **Legibilidad, Tema Cultural y Atmósfera Visual:**
    - Mantener tipografía nítida (evitando la fuente dañada anterior), pulir pieles visuales Cruzada/Musulmana (`user_interface_b.dds`) y ajustar iluminación/shaders/ENB (`module/Sands of Faith -ENB/`, `postfx.txt`) manteniendo estabilidad en Wine/Linux.

---

## 5. Límites Técnicos del Motor Warband 1.174

- **IDs posicionales (`AGENTS.md`):** Nunca insertar ni reordenar registros dentro de rangos fijos (`trp_heroes_end`, `p_salt_mine`, `fac_kingdoms_end`, etc.). Cualquier pool nuevo de tropas (herederos, agentes, capitanes extra) debe agregarse en un bloque limpio planificado antes de empezar partida larga, porque mover índices en `troops.txt` rompe partidas guardadas previas.
- **Rangos de slots libres verificados en la base:**
  - *Troop slots:* `400`–`499` (máximo actual observado: `373`).
  - *Party slots:* `600`–`699` (máximo actual observado: `500`, `555–557`, `900`, `996–1000`).
  - *Faction slots:* `220`–`299` (máximo actual observado: `206`).
- **Seguridad con partidas dinámicas:** Validar siempre `(gt, ":party_id", 0)` antes de `party_is_active` o `remove_party` (`0` es la partida del jugador `p_main_party`).
- **Rendimiento:** Repartir las comprobaciones de economía de aldeas, envejecimiento de herederos, intrigas y agravios en disparadores escalonados (`24h` / `168h` o turnos rotativos) en lugar de bucles `O(N^2)` cada hora.

---

## 6. Secuencia Ordenada de Specs OpenSpec

1. **`module-system-pipeline`** *(Propuesta lista para revisión)*: Descompilador `.NET 10` + compilador Python 3 + verificación 100 % token a token.
2. **`baseline-stability-fixes`**: Corrección de los 5 bugs críticos heredados (fuertes, demolición de puestos, *Freelancer*, UI de políticas y conflicto *Auxiliary/Change Commander*).
3. **`commoner-ascent-villages-tournaments`**: Rangos acumulados desde plebeyo, torneos con títulos menores, confianza popular/liderazgo limpio, agravios y **gestión económica rentable de aldeas**.
4. **`household-advisors-and-garrisons`**: Ayudante de campamento, corte cultural con funciones únicas por cargo, consejero proactivo (interno vs. guerra), reclutadores, guarniciones y patrullas.
5. **`companions-and-captains`**: Lealtad gradual por favores, capitanes plebeyos con partida propia y ascenso a barón con reacción nobiliaria.
6. **`living-diplomacy-dynasty-intrigue`**: Herederos/bodas dinásticas, diplomacia realista, traiciones, asuntos internos e **intriga encubierta (espionaje, sobornos y secuestros de lores/princesas)**.
7. **`ui-and-visual-overhaul`**: Paneles integrados de casa/aldeas/diplomacia/intriga en `presentations.txt`, tipografía legible y mejora gráfica/atmosférica.
