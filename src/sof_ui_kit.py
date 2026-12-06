# -*- coding: utf-8 -*-
"""Kit de componentes UI reutilizables de Sands of Faith V2 (Spec #10).

Generadores Python puros de tuplas Warband sobre el lienzo estandar 1000x750
(`set_fixed_point_multiplier(1000)`), siguiendo `docs/ui-rules-v2.md`:
  - Margenes seguros: x in [40..960], y in [35..715]
  - Paleta Bannerlord oscuro pulido y simplificado (cero pergaminos)
  - Mallas 100% verificadas en `src/ID_meshes.py` (`mesh_white_plane`,
    `mesh_checkbox_off`, `mesh_checkbox_on`, `mesh_ui_kingdom_shield_1..6`,
    `mesh_cb_ui_icon_infantry/archer/horseman`).
"""

from header_common import *
from header_operations import *
from header_presentations import *


# ---------------------------------------------------------------------------
# Paleta oficial (docs/ui-rules-v2.md)
# ---------------------------------------------------------------------------
SOF_UI_BG_DARK = 0x141312
SOF_UI_BG_CARD = 0x161513
SOF_UI_BG_SUB = 0x1D1B18
SOF_UI_BG_BAR = 0x262320

SOF_UI_BORDER = 0xB5945B
SOF_UI_BORDER_GOLD = 0xC6A15B

SOF_UI_TEXT_MAIN = 0xEDE6D8
SOF_UI_TEXT_MUTED = 0x9E9689
SOF_UI_GOLD = 0xC9A45C

SOF_UI_POS = 0x3FA36C
SOF_UI_NEG = 0xC24B4B
SOF_UI_WARN = 0xD4953A

# Lienzo seguro 1000x750
SOF_UI_MIN_X = 40
SOF_UI_MAX_X = 960
SOF_UI_MIN_Y = 35
SOF_UI_MAX_Y = 715

# Factor de escala nativo de mesh_white_plane en fixed_point_multiplier(1000):
# 50 unidades de escala equivalen exactamente a 1 unidad del lienzo 1000x750.
SOF_UI_PLANE_SCALE = 50


def sof_ui_rect(x, y, w, h, color=SOF_UI_BG_DARK, alpha=0xE6, dest=reg0):
    """Dibuja un rectangulo solido usando `mesh_white_plane`."""
    return [
        (create_mesh_overlay, dest, "mesh_white_plane"),
        (overlay_set_color, dest, color),
        (overlay_set_alpha, dest, alpha),
        (position_set_x, pos1, x),
        (position_set_y, pos1, y),
        (overlay_set_position, dest, pos1),
        (position_set_x, pos1, w * SOF_UI_PLANE_SCALE),
        (position_set_y, pos1, h * SOF_UI_PLANE_SCALE),
        (overlay_set_size, dest, pos1),
    ]


def sof_ui_hline(x, y, w, color=SOF_UI_BORDER, alpha=0xCC, thickness=1):
    """Dibuja una linea divisora horizontal fina."""
    return sof_ui_rect(x, y, w, thickness, color=color, alpha=alpha)


def sof_ui_vline(x, y, h, color=SOF_UI_BORDER, alpha=0xCC, thickness=1):
    """Dibuja una linea divisora vertical fina."""
    return sof_ui_rect(x, y, thickness, h, color=color, alpha=alpha)


def sof_ui_panel(
    x,
    y,
    w,
    h,
    bg_color=SOF_UI_BG_DARK,
    border_color=SOF_UI_BORDER,
    alpha=0xE8,
    border_alpha=0xD8,
):
    """Panel oscuro mate con borde bronce fino de 1px."""
    ops = []
    ops += sof_ui_rect(x, y, w, h, color=bg_color, alpha=alpha)
    ops += sof_ui_hline(x, y, w, color=border_color, alpha=border_alpha)
    ops += sof_ui_hline(x, y + h, w, color=border_color, alpha=border_alpha)
    ops += sof_ui_vline(x, y, h, color=border_color, alpha=border_alpha)
    ops += sof_ui_vline(x + w, y, h, color=border_color, alpha=border_alpha)
    return ops


def sof_ui_bar(
    x,
    y,
    w,
    h,
    pct_operand,
    fill_color=SOF_UI_GOLD,
    bg_color=SOF_UI_BG_BAR,
    alpha=0xEE,
):
    """Barra de progreso horizontal. `pct_operand` puede ser int (0..100) o var/reg."""
    ops = []
    ops += sof_ui_rect(x, y, w, h, color=bg_color, alpha=0xDC)
    if isinstance(pct_operand, int):
        clamped = max(0, min(100, pct_operand))
        fill_w = (w * clamped) // 100
        if fill_w > 0:
            ops += sof_ui_rect(x, y, fill_w, h, color=fill_color, alpha=alpha)
    else:
        ops += [
            (assign, ":sof_bar_pct", pct_operand),
            (val_clamp, ":sof_bar_pct", 0, 101),
            (store_mul, ":sof_bar_w", ":sof_bar_pct", w),
            (val_div, ":sof_bar_w", 100),
            (try_begin),
                (gt, ":sof_bar_w", 0),
                (create_mesh_overlay, reg0, "mesh_white_plane"),
                (overlay_set_color, reg0, fill_color),
                (overlay_set_alpha, reg0, alpha),
                (position_set_x, pos1, x),
                (position_set_y, pos1, y),
                (overlay_set_position, reg0, pos1),
                (store_mul, ":sof_bar_sx", ":sof_bar_w", SOF_UI_PLANE_SCALE),
                (position_set_x, pos1, ":sof_bar_sx"),
                (position_set_y, pos1, h * SOF_UI_PLANE_SCALE),
                (overlay_set_size, reg0, pos1),
            (end_try),
        ]
    return ops


def sof_ui_text(
    x,
    y,
    text,
    color=SOF_UI_TEXT_MAIN,
    size=750,
    flags=tf_left_align,
    dest=reg0,
    alpha=0xFF,
):
    """Etiqueta de texto posicionada y escalada con paleta oficial."""
    ops = [
        (create_text_overlay, dest, text, flags),
        (overlay_set_color, dest, color),
        (overlay_set_alpha, dest, alpha),
        (position_set_x, pos1, x),
        (position_set_y, pos1, y),
        (overlay_set_position, dest, pos1),
        (position_set_x, pos1, size),
        (position_set_y, pos1, size),
        (overlay_set_size, dest, pos1),
    ]
    return ops


def sof_ui_button(
    dest,
    x,
    y,
    text,
    color=SOF_UI_TEXT_MAIN,
    hilight=SOF_UI_GOLD,
    size=760,
    flags=tf_left_align,
):
    """Boton de texto limpio con resaltado dorado."""
    return [
        (create_button_overlay, dest, text, flags),
        (overlay_set_color, dest, color),
        (overlay_set_hilight_color, dest, hilight),
        (position_set_x, pos1, x),
        (position_set_y, pos1, y),
        (overlay_set_position, dest, pos1),
        (position_set_x, pos1, size),
        (position_set_y, pos1, size),
        (overlay_set_size, dest, pos1),
    ]


def sof_ui_pill_button(
    dest,
    x,
    y,
    w,
    h,
    text,
    bg_color=SOF_UI_BG_SUB,
    border_color=SOF_UI_BORDER,
    text_color=SOF_UI_TEXT_MAIN,
    hilight=SOF_UI_GOLD,
    size=720,
):
    """Boton compacto con fondo oscuro mate, borde bronce 1px y texto centrado."""
    ops = []
    ops += sof_ui_panel(x, y, w, h, bg_color=bg_color, border_color=border_color, alpha=0xE4)
    ops += sof_ui_button(
        dest,
        x + (w // 2),
        y + max(3, (h - 18) // 2),
        text,
        color=text_color,
        hilight=hilight,
        size=size,
        flags=tf_center_justify,
    )
    return ops


def sof_ui_mesh(mesh_id, x, y, scale_x=1000, scale_y=1000, dest=reg0, color=None, alpha=None):
    """Inserta una malla verificada en coordenadas del lienzo 1000x750."""
    ops = [
        (create_mesh_overlay, dest, mesh_id),
        (position_set_x, pos1, x),
        (position_set_y, pos1, y),
        (overlay_set_position, dest, pos1),
        (position_set_x, pos1, scale_x),
        (position_set_y, pos1, scale_y),
        (overlay_set_size, dest, pos1),
    ]
    if color is not None:
        ops.append((overlay_set_color, dest, color))
    if alpha is not None:
        ops.append((overlay_set_alpha, dest, alpha))
    return ops


def sof_ui_checkbox_toggle(dest, x, y, checked_operand, label, size=720):
    """Checkbox visual usando `mesh_checkbox_off`/`mesh_checkbox_on` + boton de texto."""
    ops = [
        (try_begin),
            (gt, checked_operand, 0),
            (create_mesh_overlay, reg0, "mesh_checkbox_on"),
        (else_try),
            (create_mesh_overlay, reg0, "mesh_checkbox_off"),
        (end_try),
        (position_set_x, pos1, x),
        (position_set_y, pos1, y),
        (overlay_set_position, reg0, pos1),
        (position_set_x, pos1, 700),
        (position_set_y, pos1, 700),
        (overlay_set_size, reg0, pos1),
    ]
    ops += sof_ui_button(dest, x + 22, y - 1, label, color=SOF_UI_TEXT_MAIN, hilight=SOF_UI_GOLD, size=size)
    return ops


def sof_ui_tab_bar(tabs, active_var, x_start=56, y=656, tab_width=172, total_w=888):
    """Barra superior de pestanas con subrayado dorado en la pestana activa.

    `tabs`: lista de tuplas `(dest_global_var, "@Etiqueta")`.
    """
    ops = []
    for idx, (dest_var, label) in enumerate(tabs):
        tx = x_start + idx * tab_width
        ops += sof_ui_button(
            dest_var,
            tx + (tab_width // 2),
            y + 8,
            label,
            color=SOF_UI_TEXT_MUTED,
            hilight=SOF_UI_GOLD,
            size=760,
            flags=tf_center_justify,
        )
        ops += [
            (try_begin),
                (eq, active_var, idx),
                (overlay_set_color, dest_var, SOF_UI_GOLD),
        ] + sof_ui_hline(tx + 8, y, tab_width - 16, color=SOF_UI_BORDER_GOLD, alpha=0xFF, thickness=2) + [
            (end_try),
        ]
    ops += sof_ui_hline(x_start, y - 2, total_w, color=SOF_UI_BORDER, alpha=0xB8)
    return ops


def sof_ui_done_button(dest, x=862, y=44, w=86, h=28):
    """Boton unificado `[Done]` en la esquina inferior derecha de toda ventana modal."""
    return sof_ui_pill_button(
        dest,
        x,
        y,
        w,
        h,
        "@Done",
        bg_color=SOF_UI_BG_SUB,
        border_color=SOF_UI_BORDER_GOLD,
        text_color=SOF_UI_GOLD,
        hilight=SOF_UI_TEXT_MAIN,
        size=760,
    )
