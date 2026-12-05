# Diseño Técnico: `ui-and-visual-overhaul` (Spec #10)

## 1. Arquitectura de Archivos

```
src/
  sof_ui_kit.py          # Helpers Python puros -> listas de tuplas Warband (paneles, bordes, barras, botones, pestañas)
  sof_ui.py              # SOF_UI_PRESENTATIONS (6), SOF_UI_SCRIPTS, SOF_UI_MISSION_TRIGGERS, SOF_UI_MENUS
  module_presentations.py  # + presentations.extend(SOF_UI_PRESENTATIONS)
  module_scripts.py        # + scripts.extend(SOF_UI_SCRIPTS)
  module_mission_templates.py  # + SOF_UI_MISSION_TRIGGERS en lead_charge
  module_game_menus.py     # + camp_sof_ui_hub en mnu_camp + game_menus.extend(SOF_UI_MENUS)
```

## 2. Sistema de Coordenadas y Escalado (`src/sof_ui_kit.py`)

En Warband con `set_fixed_point_multiplier(1000)`:
- Lienzo efectivo: `X ∈ [0, 1000]`, `Y ∈ [0, 750]`.
- Márgenes seguros: `X ∈ [40, 960]` (`ancho = 920`), `Y ∈ [35, 715]` (`alto = 680`).
- `mesh_white_plane` tiene tamaño base de `20` unidades de lienzo (`0.02` en espacio normalizado), por lo que un rectángulo de `(w, h)` unidades de lienzo se escala exactamente con `size_x = w * 50`, `size_y = h * 50`.
- Un borde fino de `1px` usa grosor `1` (`scale = 50`).

### Funciones del Kit
- `sof_ui_rect(x, y, w, h, color, alpha=0xE6)`: dibuja un plano sólido con `mesh_white_plane`.
- `sof_ui_panel(x, y, w, h, bg_color=0x141312, border_color=0xB5945B, alpha=0xE6)`: fondo mate oscuro + 4 bordes finos `1px`.
- `sof_ui_hline(x, y, w, color=0xB5945B, alpha=0xCC)`: divisor horizontal `1px`.
- `sof_ui_bar(x, y, w, h, pct_operand, fill_color, bg_color=0x23201D)`: barra de progreso dinámica (acepta entero literal o variable/registro Warband `0..100`).
- `sof_ui_text(x, y, text, color=0xEDE6D8, size=750, flags=tf_left_align, dest=reg0)`: etiqueta de texto posicionada y escalada.
- `sof_ui_button(dest, x, y, text, color=0xEDE6D8, hilight=0xC9A45C, size=780, flags=tf_left_align)`: botón de texto limpio sin marco recargado.
- `sof_ui_tab_bar(tabs, active_var, y=662)`: fila superior de pestañas con subrayado dorado `2px` en la pestaña activa y línea divisora bronce.
- `sof_ui_done_button(dest, x=885, y=45)`: botón `[Done]` unificado abajo-derecha.

## 3. Presentaciones (`SOF_UI_PRESENTATIONS`)

1. `prsnt_sof_battle_hud`: `prsntf_read_only`, `mesh_load_window` no usada (fondo `0` transparente). Se refresca cada `0.5s` en `ti_on_presentation_run` con `sof_battles_get_hud_summary` y `sof_battles_get_division_status` (divisiones `0, 1, 2`).
2. `prsnt_sof_tactical_wheel`: modal (`0`), pausa táctica nativa. Centro en `(500, 385)` con selector de división (`Todas / 0..8`) y 8 botones radiales alrededor (`r_x ≈ 240, r_y ≈ 155`) conectados a `sof_battles_do_*`, más barra inferior de asedio conectada a `sof_sieges_*`.
3. `prsnt_sof_campaign_hud`: modal ligero de mapa de campaña con píldora superior `(280..720, y=672..712)`, 3 filtros arriba-derecha `(740..955)` y barra inferior de 2 filas `(45..955, y=40..126)`.
4. `prsnt_sof_house_court`: modal completo `920x680` con 5 pestañas (`$g_sof_ui_house_tab`), 3 columnas `26% (234px) | 48% (432px) | 26% (234px)`, selector de aldea (`$g_sof_ui_sel_village`) y acciones en vivo.
5. `prsnt_sof_economy_bank`: modal completo `920x680` con 4 pestañas (`$g_sof_ui_econ_tab`), 2 columnas `58% (522px) | 42% (378px)`, comparador comercial + toggle Auto-Buy (`mesh_checkbox_off`/`on`), tarjeta de Banca Templaria/*Hawala* y barras de flujo semanal.
6. `prsnt_sof_diplomacy_nemesis`: modal completo `920x680` con 4 pestañas (`$g_sof_ui_dip_tab`), 2 columnas `38% (342px) | 62% (558px)`, 6 reinos con escudos `mesh_ui_kingdom_shield_1..6`, ficha de Némesis y 4 barras de Victoria.

## 4. Variables Globales Reservadas (`$g_sof_ui_*`)
- Estado de pestaña activa y selección: `$g_sof_ui_house_tab`, `$g_sof_ui_econ_tab`, `$g_sof_ui_dip_tab`, `$g_sof_ui_camp_filter`, `$g_sof_ui_wheel_div`, `$g_sof_ui_sel_village`, `$g_sof_ui_sel_town`, `$g_sof_ui_sel_kingdom`, `$g_sof_ui_sel_nemesis`, `$g_sof_ui_battle_hud_on`.
- IDs de overlays interactivos: `$g_sof_ui_btn_done`, `$g_sof_ui_tab_0..4`, `$g_sof_ui_act_0..15`, `$g_sof_ui_sel_0..7`.

## 5. Navegación y Compatibilidad
- En `mnu_camp` se añade `camp_sof_ui_hub` ("Paneles de Mando y UI (Sands of Faith V2)") que abre `mnu_sof_ui_hub` con acceso directo a las 5 pantallas (manteniendo intactas las entradas `camp_sof_*` previas por compatibilidad).
- Desde `prsnt_sof_campaign_hud` se puede saltar directamente a cualquiera de las otras pantallas con 1 clic.
- En `lead_charge`, `key_u` abre `prsnt_sof_tactical_wheel` y `key_h` activa/desactiva `prsnt_sof_battle_hud`.
