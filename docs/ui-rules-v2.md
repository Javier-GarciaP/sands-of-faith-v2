# Sands of Faith V2 — Reglas Oficiales de UI (`docs/ui-rules-v2.md`)

> **Estado:** Aprobado por José Javier (2026-12-04).
> **Uso obligatorio:** Todo agente o colaborador que implemente specs funcionales (**Specs #3–#9, #11, #12**) o visuales (**Specs #10, #13**) debe cumplir estas reglas.

---

## 1. Estándar Visual Único (Estilo *Bannerlord* Oscuro Pulido y Simplificado)

Todas las pantallas y HUD de *Sands of Faith V2* comparten un único sistema visual coherente:

- **Lienzo estándar:** `set_fixed_point_multiplier(1000)` en coordenadas `0..1000` (X) × `0..750` (Y), con márgenes seguros (`x: 40..960`, `y: 35..715`) para 1080p y 1440p.
- **Paleta única:**
  - **Fondo de panel:** carbón mate oscuro `#141312`–`#161513` (opacidad ~85–92 %). **Cero pergaminos recargados y cero filigranas barrocas.**
  - **Bordes y divisores:** línea fina `1px` bronce envejecido `#B5945B` / oro `#C6A15B`.
  - **Tipografía:** principal blanco crema `#EDE6D8`, etiquetas secundarias gris piedra `#9E9689`, títulos/pestaña activa oro `#C9A45C`.
  - **Semántica (solo cifras y estados):** positivo/ganancia `#3FA36C`, negativo/hostil `#C24B4B`, alerta/clima `#D4953A`.
- **Densidad y claridad:**
  - Máximo **1–2 líneas cortas** por tarjeta, fila o recomendación; **cero muros de texto**.
  - Toda cifra económica o de relación lleva signo y color (`+680d`, `-140d`, `+42%`, `82%`).
  - Todas las ventanas modales llevan pestañas superiores limpias con subrayado dorado y un único botón `[Done]` en la esquina inferior derecha.

---

## 2. Arquitectura de las 5 Pantallas Maestras

Toda funcionalidad del mod se organiza dentro de estas 5 pantallas (implementadas visualmente en **Spec #10**, prototipadas previamente en **OpenPencil**):

1. **HUD Táctico de Batalla + Rueda Radial Centrada *(Specs #3, #10)*:**
   - **Arriba-centro:** barra de balance y moral ultra-simplificada (`aliados vs enemigos` + icono de clima/calor + etiqueta breve de fase).
   - **Abajo-izquierda:** tarjetas de divisiones reducidas y compactas (icono monocromático + conteo + línea fina de moral).
   - **Abajo-derecha:** widget reducido de vida/escudo y arco de montura/calor + atajos `[M]` / `[N]`.
   - **Centro de pantalla (modal con pausa táctica):** **Rueda Radial Táctica de 8 segmentos** + núcleo de división (`Todas / 0..8`):
     1. *Formaciones (La Boîte / Cuña / Escudos)*
     2. *Muro de Lanzas*
     3. *Caballería (Karr wa-Farr)*
     4. *Tiradores (Salva / Fuego Alterno)*
     5. *División Rápida (`0..8`)*
     6. *Retaguardia y Retirada*
     7. *Pedir Socorro / Refuerzos*
     8. *Parlamento / Estandarte / Grito*

2. **Mapa de Campaña Despejado *(Specs #3, #4, #10)*:**
   - **Prohibido saturar el mapa** con paneles laterales fijos o cajas grandes.
   - Arriba-centro: píldora mínima (fecha, Acto, clima y pausa/velocidad).
   - Arriba-derecha: 3 filtros circulares pequeños (*Comercio / Suministros / Guerra*).
   - Abajo-centro: barra limpia de 2 filas (5 accesos directos arriba + denares, balance semanal, agua, forraje, moral y rango abajo).

3. **Casa, Corte y Aldeas *(Specs #6, #7, #10)*:**
   - Pestañas: `Resumen | Corte Real | Aldeas y Feudos | Guarniciones | Códice`.
   - Mismo acabado oscuro pulido que Diplomacia/Némesis, conservando todos los elementos sin saturar: lista izquierda de feudos (`26%`), ficha central (`48%`) con 3 barras finas (*Prosperidad / Convivencia / Milicia*) y cuadrícula `2x3` de mejoras con `[Construir]`, y panel derecho (`26%`) del Consejero (*Senescal* / *Wazir*) con máximo 2 recomendaciones y `[Aprobar]` / `[Delegar]`.

4. **Economía y Banca Templaria / *Hawala* *(Specs #5, #10)*:**
   - Pestañas: `Comparador | Banca Templaria / Hawala | Fondacos | Caravanas`.
   - Mismo acabado oscuro pulido sin pergamino: tabla izquierda (`58%`) de comparador comercial por ciudad con márgenes `%` y switch `[Auto-Buy]`; columna derecha (`42%`) con 2 tarjetas apiladas (**Banca Templaria / *Hawala*** y **Flujo Semanal** con barras horizontales y total neto dorado).

5. **Diplomacia, Dinastía y Tablero de Némesis *(Specs #9, #10, #11)*:**
   - Pestañas: `Reinos | Dinastía / Capítulo | Némesis e Intriga | Victoria`.
   - Layout limpio en 2 columnas: izquierda (`38%`) lista de reinos con relación y estado (*Hudna* / *En Guerra*); derecha (`62%`) ficha de **Némesis** (retrato cuadrado, marcador `V/D`, 2 rasgos y `[Parlamento]` / `[Espiar]`) + 4 barras finas de progreso hacia las 4 Vías de Victoria.

---

## 3. Contrato Técnico para Agentes de Jugabilidad (Specs #3–#9, #11, #12)

Para permitir desarrollo **en paralelo sin conflictos** antes de **Spec #10**:

1. **Prohibido crear presentaciones complejas en specs funcionales:** los agentes de Specs #3–#9 y #11 **no** escriben pantallas finales en `src/module_presentations.py`. Solo agregan entradas temporales mínimas y limpias en menús (`mnu_camp`, `mnu_town`, `mnu_village`) o diálogos para probar la lógica en juego.
2. **Módulos auxiliares por dominio:** cada spec coloca su lógica en un módulo Python propio (ej. `src/sof_battles.py`, `src/sof_economy.py`, `src/sof_villages.py`, `src/sof_sieges.py`, `src/sof_court.py`, `src/sof_diplomacy.py`) enlazado con una importación mínima en `module_scripts.py` / `module_triggers.py`, minimizando conflictos de merge.
3. **Respeto estricto a `src/sof_constants.py`:** usar únicamente los rangos de slots y pools `sof_pool_*` asignados al dominio de cada spec. Nunca insertar ni reordenar registros base `0..N-1`.
4. **API limpia para Spec #10:** toda consulta y acción debe exponerse como scripts reutilizables (`script_sof_<dominio>_get_*` y `script_sof_<dominio>_do_*`) devolviendo valores en `reg0..reg10` y textos en `s0..s10`.
5. **Mapeo declarado:** cada `design.md` de una spec funcional debe indicar en qué pantalla y pestaña (de las 5 anteriores) se integrará en **Spec #10**.
