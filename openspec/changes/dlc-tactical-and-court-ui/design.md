# Diseño Técnico — Spec #13 (`dlc-tactical-and-court-ui`)

## Arquitectura Autocontenida (`src/sof_dlc_ui.py`)
Para evitar cualquier conflicto con el desarrollo paralelo de **Spec #10**, `src/sof_dlc_ui.py` no importa ningún archivo nuevo de UI y encapsula:
1. **Constantes visuales** (`SOF_DLC_COL_*`) alineadas 1:1 con `docs/ui-rules-v2.md`.
2. **Helpers de renderizado `1000x750`** en `SOF_DLC_UI_SCRIPTS`:
   - `sof_dlc_ui_draw_rect(x, y, w, h, color, alpha)`: usa `mesh_white_plane` con escala Warband (`w * 50`, `h * 50`).
   - `sof_dlc_ui_draw_frame(x, y, w, h, fill_col, alpha, border_col)`: dibuja panel oscuro mate + marco fino `1px` bronce en los 4 bordes.
   - `sof_dlc_ui_draw_bar(x, y, w, h, pct, fill_col)`: dibuja pista oscura + relleno proporcional `0..100%` + borde fino.
   - `sof_dlc_ui_draw_chrome(active_tab)`: dibuja fondo completo `1000x750`, cabecera superior con 6 pestañas clicables (`$g_sof_dlc_ui_tab_0..5`) con subrayado dorado en la pestaña activa y botón `[Done]` (`$g_sof_dlc_ui_btn_done`) en `(830, 40)`.
   - `sof_dlc_ui_handle_chrome_click(obj_id)`: gestiona el cambio instantáneo entre las 6 presentaciones (`start_presentation`) y el cierre (`presentation_set_duration, 0`), devolviendo `reg0 = 1` si consumió el evento.
3. **Estado de UI en variables globales dedicadas (`$g_sof_dlc_ui_*`)** sin usar nuevos slots ni tocar `src/sof_constants.py`:
   - Botones de navegación de pestañas (`$g_sof_dlc_ui_tab_0..5`), botón `[Done]` (`$g_sof_dlc_ui_btn_done`) y botones de acción (`$g_sof_dlc_ui_act_0..15`), reutilizados de forma limpia por la presentación activa.
   - Selectores locales (p. ej. `$g_sof_dlc_ui_cam_speed` para `x1/x2/x4` en `#176`, `$g_sof_dlc_ui_center` para fortaleza/ciudad inspeccionada, `$g_sof_dlc_ui_faction` para reino/orden en intriga y diplomacia).
4. **6 Presentaciones (`SOF_DLC_UI_PRESENTATIONS`)**:
   - Cada presentación recarga en vivo sus datos al abrirse y al pulsar cualquier acción (`start_presentation, "prsnt_sof_dlc_..."`), reflejando de inmediato cambios de oro, moral, progreso de zapa, marcos de subasta, reliquias o maravillas.
5. **Menú de acceso (`SOF_DLC_UI_MENUS` + gancho en `mnu_camp`)**:
   - Entrada `camp_sof_dlc_ui_hub` en `mnu_camp` abriendo `mnu_sof_dlc_ui_hub` con acceso directo a las 6 presentaciones modales.

## Enlaces Append-Only (Cero desplazamiento de índices base)
- `src/module_presentations.py`: `from sof_dlc_ui import SOF_DLC_UI_PRESENTATIONS; presentations.extend(SOF_DLC_UI_PRESENTATIONS)` al final.
- `src/module_scripts.py`: `from sof_dlc_ui import SOF_DLC_UI_SCRIPTS; scripts.extend(SOF_DLC_UI_SCRIPTS)` al final.
- `src/module_game_menus.py`: opción `camp_sof_dlc_ui_hub` junto a `camp_sof_dlc` en `mnu_camp` y `game_menus.extend(SOF_DLC_UI_MENUS)` al final.
