# -*- coding: utf-8 -*-
"""Interfaz Gráfica Unificada y HUD Táctico de Sands of Faith V2 (Spec #10).

Implementa las 5 Pantallas Maestras definidas en `docs/ui-rules-v2.md` sobre
presentaciones reales de Warband (`1000x750`, estilo Bannerlord oscuro pulido):
  1. `prsnt_sof_battle_hud` + `prsnt_sof_tactical_wheel` (HUD táctico + Rueda 8 segmentos)
  2. `prsnt_sof_campaign_hud` (Panel de Campaña despejado con píldora, 3 filtros y barra 2 filas)
  3. `prsnt_sof_house_court` (Casa, Corte y Aldeas — 5 pestañas, layout 26% / 48% / 26%)
  4. `prsnt_sof_economy_bank` (Economía y Banca Templaria / Hawala — 4 pestañas, 58% / 42%)
  5. `prsnt_sof_diplomacy_nemesis` (Diplomacia, Dinastía y Némesis — 4 pestañas, 38% / 62%)

Exports APPEND-ONLY:
  - `SOF_UI_PRESENTATIONS`
  - `SOF_UI_SCRIPTS`
  - `SOF_UI_MISSION_TRIGGERS`
  - `SOF_UI_MENUS`
"""

from header_common import *
from header_operations import *
from header_presentations import *
from header_triggers import *
from header_game_menus import *

from sof_constants import *
from sof_ui_kit import *


# ===========================================================================
# 1. SCRIPTS AUXILIARES DE NAVEGACION UI (`SOF_UI_SCRIPTS`)
# ===========================================================================
SOF_UI_SCRIPTS = [
    # script_sof_ui_init_defaults
    # Garantiza valores iniciales validos para selecciones de las 5 pantallas.
    ("sof_ui_init_defaults", [
        (try_begin),
            (le, "$g_sof_ui_sel_village", 0),
            (assign, "$g_sof_ui_sel_village", "p_village_1"),
        (end_try),
        (try_begin),
            (le, "$g_sof_ui_sel_town", 0),
            (assign, "$g_sof_ui_sel_town", "p_town_1"),
        (end_try),
        (try_begin),
            (le, "$g_sof_ui_sel_kingdom", 0),
            (assign, "$g_sof_ui_sel_kingdom", "fac_kingdom_1"),
        (end_try),
        (try_begin),
            (lt, "$g_sof_ui_wheel_div", 0),
            (assign, "$g_sof_ui_wheel_div", 9),
        (end_try),
        (try_begin),
            (gt, "$g_sof_ui_wheel_div", 9),
            (assign, "$g_sof_ui_wheel_div", 9),
        (end_try),
        (try_begin),
            (lt, "$g_sof_ui_sel_nemesis", 0),
            (assign, "$g_sof_ui_sel_nemesis", 0),
        (end_try),
    ]),

    # script_sof_ui_open_screen
    # Input: param1 = screen_id (1=battle_hud, 2=tactical_wheel, 3=campaign_hud,
    #                            4=house_court, 5=economy_bank, 6=diplomacy_nemesis)
    ("sof_ui_open_screen", [
        (store_script_param, ":screen_id", 1),
        (call_script, "script_sof_ui_init_defaults"),
        (try_begin),
            (eq, ":screen_id", 1),
            (assign, "$g_sof_ui_battle_hud_on", 1),
            (start_presentation, "prsnt_sof_battle_hud"),
        (else_try),
            (eq, ":screen_id", 2),
            (start_presentation, "prsnt_sof_tactical_wheel"),
        (else_try),
            (eq, ":screen_id", 3),
            (start_presentation, "prsnt_sof_campaign_hud"),
        (else_try),
            (eq, ":screen_id", 4),
            (start_presentation, "prsnt_sof_house_court"),
        (else_try),
            (eq, ":screen_id", 5),
            (start_presentation, "prsnt_sof_economy_bank"),
        (else_try),
            (eq, ":screen_id", 6),
            (start_presentation, "prsnt_sof_diplomacy_nemesis"),
        (end_try),
    ]),
]


# ===========================================================================
# 2. GENERADORES INTERNOS DE LAS 5 PANTALLAS MAESTRAS
# ===========================================================================

def _build_battle_hud_presentation():
    """Pantalla 1A: HUD Tactico de Batalla compacto (no bloqueante)."""
    load_ops = [
        (set_fixed_point_multiplier, 1000),
        (presentation_set_duration, 999999),
        (assign, "$g_sof_ui_battle_hud_on", 1),
        (assign, "$g_sof_ui_hud_last_tick", 0),
    ]

    # Arriba-centro: barra compacta de fase tactica, clima y socorro
    load_ops += sof_ui_panel(280, 676, 440, 38, bg_color=SOF_UI_BG_DARK, border_color=SOF_UI_BORDER, alpha=0xD8)
    load_ops += [
        (call_script, "script_sof_battles_get_hud_summary"),
        (str_store_string, s10, "@Fase: {s0}  |  Clima: {s1}  |  Fatiga: {reg3}%"),
    ]
    load_ops += sof_ui_text(500, 687, s10, color=SOF_UI_TEXT_MAIN, size=720, flags=tf_center_justify, dest="$g_sof_ui_hud_top_txt")

    # Abajo-izquierda: tarjetas compactas de divisiones 0, 1, 2
    load_ops += sof_ui_panel(40, 38, 266, 108, bg_color=SOF_UI_BG_DARK, border_color=SOF_UI_BORDER, alpha=0xD8)
    div_specs = [
        (0, "mesh_cb_ui_icon_infantry", "$g_sof_ui_hud_div0_txt", 116),
        (1, "mesh_cb_ui_icon_archer", "$g_sof_ui_hud_div1_txt", 82),
        (2, "mesh_cb_ui_icon_horseman", "$g_sof_ui_hud_div2_txt", 48),
    ]
    for div_idx, icon_mesh, dest_txt, ry in div_specs:
        load_ops += sof_ui_mesh(icon_mesh, 48, ry - 2, scale_x=420, scale_y=420)
        load_ops += [
            (call_script, "script_sof_battles_get_division_status", div_idx),
            (str_store_string, s11, "@{s0}"),
        ]
        load_ops += sof_ui_text(82, ry + 2, s11, color=SOF_UI_TEXT_MAIN, size=670, dest=dest_txt)

    # Abajo-derecha: widget reducido de vida/montura y atajos
    load_ops += sof_ui_panel(716, 38, 244, 76, bg_color=SOF_UI_BG_DARK, border_color=SOF_UI_BORDER, alpha=0xD8)
    load_ops += sof_ui_text(728, 88, "@Vida: --%  |  Montura: --%", color=SOF_UI_GOLD, size=700, dest="$g_sof_ui_hud_hp_txt")
    load_ops += sof_ui_text(728, 66, "@[U] Rueda  [M] Caballo  [N] Grito", color=SOF_UI_TEXT_MUTED, size=650)
    load_ops += sof_ui_text(728, 46, "@[H] Ocultar HUD Tactico", color=SOF_UI_TEXT_MUTED, size=640)

    run_ops = [
        (try_begin),
            (eq, "$g_sof_ui_battle_hud_on", 0),
            (presentation_set_duration, 0),
        (else_try),
            (store_trigger_param_1, ":cur_time"),
            (val_mul, ":cur_time", 2),
            (try_begin),
                (neq, ":cur_time", "$g_sof_ui_hud_last_tick"),
                (assign, "$g_sof_ui_hud_last_tick", ":cur_time"),
                (call_script, "script_sof_battles_get_hud_summary"),
                (str_store_string, s10, "@Fase: {s0}  |  Clima: {s1}  |  Fatiga: {reg3}%"),
                (overlay_set_text, "$g_sof_ui_hud_top_txt", s10),
                (call_script, "script_sof_battles_get_division_status", 0),
                (overlay_set_text, "$g_sof_ui_hud_div0_txt", s0),
                (call_script, "script_sof_battles_get_division_status", 1),
                (overlay_set_text, "$g_sof_ui_hud_div1_txt", s0),
                (call_script, "script_sof_battles_get_division_status", 2),
                (overlay_set_text, "$g_sof_ui_hud_div2_txt", s0),
                (assign, reg20, 0),
                (assign, reg21, 0),
                (get_player_agent_no, ":p_agent"),
                (try_begin),
                    (ge, ":p_agent", 0),
                    (agent_is_alive, ":p_agent"),
                    (store_agent_hit_points, reg20, ":p_agent", 0),
                    (agent_get_horse, ":p_horse", ":p_agent"),
                    (try_begin),
                        (ge, ":p_horse", 0),
                        (agent_is_alive, ":p_horse"),
                        (store_agent_hit_points, reg21, ":p_horse", 0),
                    (end_try),
                (end_try),
                (str_store_string, s12, "@Vida: {reg20}%  |  Montura: {reg21}%"),
                (overlay_set_text, "$g_sof_ui_hud_hp_txt", s12),
            (end_try),
        (end_try),
    ]

    return (
        "sof_battle_hud",
        prsntf_read_only,
        0,
        [
            (ti_on_presentation_load, load_ops),
            (ti_on_presentation_run, run_ops),
        ],
    )


def _build_tactical_wheel_presentation():
    """Pantalla 1B: Rueda Radial Tactica centrada de 8 segmentos + Asedio."""
    load_ops = [
        (set_fixed_point_multiplier, 1000),
        (presentation_set_duration, 999999),
        (call_script, "script_sof_ui_init_defaults"),
    ]

    # Marco modal centrado oscuro pulido
    load_ops += sof_ui_panel(130, 56, 740, 640, bg_color=SOF_UI_BG_DARK, border_color=SOF_UI_BORDER_GOLD, alpha=0xEB)
    load_ops += sof_ui_text(500, 666, "@RUEDA RADIAL TACTICA", color=SOF_UI_GOLD, size=920, flags=tf_center_justify)
    load_ops += sof_ui_hline(154, 654, 692, color=SOF_UI_BORDER)

    # Resumen en vivo de batalla y socorro
    load_ops += [
        (call_script, "script_sof_battles_get_hud_summary"),
        (str_store_string, s14, "@Fase: {s0}  |  Clima: {s1}  |  Fatiga: {reg3}%  |  Calor: {reg4}%"),
        (call_script, "script_sof_battles_get_relief_status"),
        (str_store_string, s15, "@Socorro: {s0}"),
    ]
    load_ops += sof_ui_text(500, 628, s14, color=SOF_UI_TEXT_MAIN, size=720, flags=tf_center_justify)
    load_ops += sof_ui_text(500, 606, s15, color=SOF_UI_TEXT_MUTED, size=680, flags=tf_center_justify)

    # Nucleo central: selector de division (Todas / 0..8)
    load_ops += sof_ui_panel(418, 356, 164, 78, bg_color=SOF_UI_BG_CARD, border_color=SOF_UI_BORDER_GOLD, alpha=0xF0)
    load_ops += sof_ui_text(500, 412, "@DIVISION OBJETIVO", color=SOF_UI_TEXT_MUTED, size=640, flags=tf_center_justify)
    load_ops += [
        (try_begin),
            (eq, "$g_sof_ui_wheel_div", 9),
            (str_store_string, s16, "@Todas (0..8)"),
        (else_try),
            (assign, reg0, "$g_sof_ui_wheel_div"),
            (str_store_string, s16, "@Division {reg0}"),
        (end_try),
    ]
    load_ops += sof_ui_button(
        "$g_sof_ui_act_8",
        500,
        374,
        s16,
        color=SOF_UI_GOLD,
        hilight=SOF_UI_TEXT_MAIN,
        size=780,
        flags=tf_center_justify,
    )

    # 8 Segmentos radiales alrededor de (500, 395)
    wheel_buttons = [
        ("$g_sof_ui_act_0", 404, 526, 192, 36, "@1. Formaciones (La Boite)"),
        ("$g_sof_ui_act_1", 622, 466, 210, 36, "@2. Muro de Lanzas"),
        ("$g_sof_ui_act_2", 640, 376, 206, 36, "@3. Caballeria Karr wa-Farr"),
        ("$g_sof_ui_act_3", 622, 286, 210, 36, "@4. Tiradores (Salva)"),
        ("$g_sof_ui_act_4", 404, 232, 192, 36, "@5. Division Rapida"),
        ("$g_sof_ui_act_5", 168, 286, 210, 36, "@6. Retaguardia / Retirada"),
        ("$g_sof_ui_act_6", 154, 376, 206, 36, "@7. Pedir Socorro"),
        ("$g_sof_ui_act_7", 168, 466, 210, 36, "@8. Grito / Parlamento"),
    ]
    for dest_v, bx, by, bw, bh, lbl in wheel_buttons:
        load_ops += sof_ui_pill_button(dest_v, bx, by, bw, bh, lbl, size=700)

    # Tira inferior: Asedio y Montura
    load_ops += sof_ui_panel(154, 108, 692, 92, bg_color=SOF_UI_BG_CARD, border_color=SOF_UI_BORDER, alpha=0xE8)
    load_ops += [
        (call_script, "script_sof_sieges_get_siege_status", "$g_sof_ui_sel_town"),
        (str_store_string, s17, "@Asedio: {s0}"),
    ]
    load_ops += sof_ui_text(168, 174, s17, color=SOF_UI_TEXT_MUTED, size=670)
    load_ops += sof_ui_pill_button("$g_sof_ui_act_9", 168, 122, 156, 32, "@Llamar Montura", size=690)
    load_ops += sof_ui_pill_button("$g_sof_ui_act_10", 336, 122, 156, 32, "@Zapa / Tunel", size=690)
    load_ops += sof_ui_pill_button("$g_sof_ui_act_11", 504, 122, 156, 32, "@Maquinas Asedio", size=690)
    load_ops += sof_ui_pill_button("$g_sof_ui_act_12", 672, 122, 160, 32, "@Capitulacion", size=690)

    load_ops += sof_ui_done_button("$g_sof_ui_btn_done", x=760, y=66)

    event_ops = [
        (store_trigger_param_1, ":obj"),
        (try_begin),
            (eq, ":obj", "$g_sof_ui_btn_done"),
            (presentation_set_duration, 0),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_8"),
            (val_add, "$g_sof_ui_wheel_div", 1),
            (try_begin),
                (gt, "$g_sof_ui_wheel_div", 9),
                (assign, "$g_sof_ui_wheel_div", 0),
            (end_try),
            (start_presentation, "prsnt_sof_tactical_wheel"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_0"),
            (call_script, "script_sof_battles_do_order_formation", SOF_TACTIC_LA_BOITE, "$g_sof_ui_wheel_div"),
            (presentation_set_duration, 0),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_1"),
            (call_script, "script_sof_battles_do_order_spearwall", 1, "$g_sof_ui_wheel_div"),
            (presentation_set_duration, 0),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_2"),
            (call_script, "script_sof_battles_do_order_karr_wa_farr", 1, "$g_sof_ui_wheel_div"),
            (presentation_set_duration, 0),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_3"),
            (call_script, "script_sof_battles_do_order_volley", SOF_TACTIC_VOLLEY_MASS, "$g_sof_ui_wheel_div"),
            (presentation_set_duration, 0),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_4"),
            (call_script, "script_sof_battles_do_quick_split", 1),
            (presentation_set_duration, 0),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_5"),
            (call_script, "script_sof_battles_do_tactical_retreat", 0),
            (presentation_set_duration, 0),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_6"),
            (call_script, "script_sof_battles_do_request_relief", 1),
            (presentation_set_duration, 0),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_7"),
            (call_script, "script_sof_battles_do_parley_or_rally", 1),
            (presentation_set_duration, 0),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_9"),
            (call_script, "script_sof_battles_do_call_mount"),
            (presentation_set_duration, 0),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_10"),
            (call_script, "script_sof_sieges_do_siege_sap", "$g_sof_ui_sel_town", 1),
            (start_presentation, "prsnt_sof_tactical_wheel"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_11"),
            (call_script, "script_sof_sieges_do_siege_engines", "$g_sof_ui_sel_town", 1),
            (start_presentation, "prsnt_sof_tactical_wheel"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_12"),
            (call_script, "script_sof_sieges_do_siege_capitulation", "$g_sof_ui_sel_town", SOF_CAPITULATION_HONORABLE),
            (start_presentation, "prsnt_sof_tactical_wheel"),
        (end_try),
    ]

    return (
        "sof_tactical_wheel",
        0,
        0,
        [
            (ti_on_presentation_load, load_ops),
            (ti_on_presentation_event_state_change, event_ops),
        ],
    )


def _build_campaign_hud_presentation():
    """Pantalla 2: Panel de Campana despejado (pildora + 3 filtros + barra 2 filas)."""
    load_ops = [
        (set_fixed_point_multiplier, 1000),
        (presentation_set_duration, 999999),
        (call_script, "script_sof_ui_init_defaults"),
    ]

    # Pildora superior centrada: Acto / Dia / Modo / Clima
    load_ops += sof_ui_panel(220, 672, 480, 40, bg_color=SOF_UI_BG_DARK, border_color=SOF_UI_BORDER_GOLD, alpha=0xE8)
    load_ops += [
        (call_script, "script_sof_campaign_get_overview"),
        (str_store_string, s10, "@{s0}  |  Dia {reg5}  |  {s1}"),
        (call_script, "script_sof_battles_get_supplies_status"),
        (str_store_string, s11, "@{s10}  |  Guia: {s1}"),
    ]
    load_ops += sof_ui_text(460, 684, s11, color=SOF_UI_GOLD, size=720, flags=tf_center_justify)

    # 3 Filtros arriba-derecha: Comercio / Suministros / Guerra
    load_ops += sof_ui_pill_button("$g_sof_ui_tab_0", 714, 674, 78, 36, "@Comercio", size=650)
    load_ops += sof_ui_pill_button("$g_sof_ui_tab_1", 798, 674, 82, 36, "@Suminist.", size=650)
    load_ops += sof_ui_pill_button("$g_sof_ui_tab_2", 886, 674, 74, 36, "@Guerra", size=650)

    # Tarjeta compacta de filtro activo (sin saturar el centro del mapa)
    load_ops += sof_ui_panel(610, 548, 350, 114, bg_color=SOF_UI_BG_CARD, border_color=SOF_UI_BORDER, alpha=0xE4)
    load_ops += [
        (try_begin),
            (eq, "$g_sof_ui_camp_filter", 0),
            (call_script, "script_sof_economy_get_weekly_projection_and_alerts"),
            (str_store_string, s12, "@CAPA: COMERCIO Y LIQUIDEZ"),
            (str_store_string, s13, "@{s0}"),
            (str_store_string, s14, "@{s2}"),
        (else_try),
            (eq, "$g_sof_ui_camp_filter", 1),
            (call_script, "script_sof_battles_get_supplies_status"),
            (str_store_string, s13, "@{s0}"),
            (call_script, "script_sof_sieges_get_naval_status"),
            (str_store_string, s12, "@CAPA: SUMINISTROS Y FLOTA"),
            (str_store_string, s14, "@Naval: {s0}"),
        (else_try),
            (call_script, "script_sof_campaign_get_crisis_status"),
            (str_store_string, s13, "@Crisis: {s0}"),
            (call_script, "script_sof_sieges_get_camp_status"),
            (str_store_string, s12, "@CAPA: GUERRA Y CAMPAMENTO"),
            (str_store_string, s14, "@Campamento: {s0}"),
        (end_try),
    ]
    load_ops += sof_ui_text(624, 636, s12, color=SOF_UI_GOLD, size=700)
    load_ops += sof_ui_text(624, 608, s13, color=SOF_UI_TEXT_MAIN, size=670)
    load_ops += sof_ui_text(624, 578, s14, color=SOF_UI_TEXT_MUTED, size=650)

    # Barra inferior de 2 filas (x=40..960, y=38..134)
    load_ops += sof_ui_panel(40, 38, 920, 96, bg_color=SOF_UI_BG_DARK, border_color=SOF_UI_BORDER_GOLD, alpha=0xEA)
    load_ops += sof_ui_hline(52, 86, 896, color=SOF_UI_BORDER, alpha=0x90)

    # Fila superior: 5 accesos directos + Done
    load_ops += sof_ui_pill_button("$g_sof_ui_act_0", 54, 94, 146, 30, "@Casa y Corte", size=690)
    load_ops += sof_ui_pill_button("$g_sof_ui_act_1", 210, 94, 154, 30, "@Economia / Banca", size=690)
    load_ops += sof_ui_pill_button("$g_sof_ui_act_2", 374, 94, 166, 30, "@Diplomacia / Nemesis", size=690)
    load_ops += sof_ui_pill_button("$g_sof_ui_act_3", 550, 94, 138, 30, "@Rueda Tactica", size=690)
    load_ops += sof_ui_pill_button("$g_sof_ui_act_4", 698, 94, 148, 30, "@Reabastecer", size=690)
    load_ops += sof_ui_done_button("$g_sof_ui_btn_done", x=860, y=95, w=86, h=28)

    # Fila inferior: Denares, Balance semanal, Agua, Forraje, Moral y Rango
    load_ops += [
        (store_troop_gold, reg10, "trp_player"),
        (call_script, "script_sof_economy_get_weekly_projection_and_alerts"),
        (assign, reg11, reg0),
        (call_script, "script_sof_battles_get_supplies_status"),
        (assign, reg12, reg0),  # agua
        (assign, reg13, reg1),  # forraje
        (assign, reg14, reg6),  # moral
        (call_script, "script_sof_villages_get_player_status"),
        (assign, reg15, reg0),  # rango 1..6
        (str_store_string, s15, "@Denares: {reg10}d"),
        (try_begin),
            (ge, reg11, 0),
            (str_store_string, s16, "@Balance: +{reg11}d/sem"),
        (else_try),
            (str_store_string, s16, "@Balance: {reg11}d/sem"),
        (end_try),
        (str_store_string, s17, "@Agua: {reg12}%   Forraje: {reg13}%   Moral: {reg14}   Rango {reg15}/6: {s0}"),
    ]
    load_ops += sof_ui_text(58, 54, s15, color=SOF_UI_GOLD, size=720)
    load_ops += sof_ui_text(218, 54, s16, color=SOF_UI_POS, size=720, dest="$g_sof_ui_sel_0")
    load_ops += [
        (try_begin),
            (lt, reg11, 0),
            (overlay_set_color, "$g_sof_ui_sel_0", SOF_UI_NEG),
        (end_try),
    ]
    load_ops += sof_ui_text(406, 54, s17, color=SOF_UI_TEXT_MAIN, size=700)

    event_ops = [
        (store_trigger_param_1, ":obj"),
        (try_begin),
            (eq, ":obj", "$g_sof_ui_btn_done"),
            (presentation_set_duration, 0),
        (else_try),
            (eq, ":obj", "$g_sof_ui_tab_0"),
            (assign, "$g_sof_ui_camp_filter", 0),
            (start_presentation, "prsnt_sof_campaign_hud"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_tab_1"),
            (assign, "$g_sof_ui_camp_filter", 1),
            (start_presentation, "prsnt_sof_campaign_hud"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_tab_2"),
            (assign, "$g_sof_ui_camp_filter", 2),
            (start_presentation, "prsnt_sof_campaign_hud"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_0"),
            (start_presentation, "prsnt_sof_house_court"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_1"),
            (start_presentation, "prsnt_sof_economy_bank"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_2"),
            (start_presentation, "prsnt_sof_diplomacy_nemesis"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_3"),
            (start_presentation, "prsnt_sof_tactical_wheel"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_4"),
            (call_script, "script_sof_battles_do_resupply"),
            (start_presentation, "prsnt_sof_campaign_hud"),
        (end_try),
    ]

    return (
        "sof_campaign_hud",
        0,
        0,
        [
            (ti_on_presentation_load, load_ops),
            (ti_on_presentation_event_state_change, event_ops),
        ],
    )


def _build_house_court_presentation():
    """Pantalla 3: Casa, Corte y Aldeas (5 pestanas, layout 26% / 48% / 26%)."""
    load_ops = [
        (set_fixed_point_multiplier, 1000),
        (presentation_set_duration, 999999),
        (call_script, "script_sof_ui_init_defaults"),
    ]

    # Marco modal 920x680
    load_ops += sof_ui_panel(40, 35, 920, 680, bg_color=SOF_UI_BG_DARK, border_color=SOF_UI_BORDER_GOLD, alpha=0xEC)
    load_ops += sof_ui_text(58, 684, "@CASA, CORTE Y ALDEAS", color=SOF_UI_GOLD, size=860)

    # 5 Pestanas superiores
    tabs = [
        ("$g_sof_ui_tab_0", "@Resumen"),
        ("$g_sof_ui_tab_1", "@Corte Real"),
        ("$g_sof_ui_tab_2", "@Aldeas y Feudos"),
        ("$g_sof_ui_tab_3", "@Guarniciones"),
        ("$g_sof_ui_tab_4", "@Codice"),
    ]
    load_ops += sof_ui_tab_bar(tabs, "$g_sof_ui_house_tab", x_start=56, y=646, tab_width=176, total_w=888)

    # --- COLUMNA IZQUIERDA (26%: x=54, w=230) ---
    load_ops += sof_ui_panel(54, 84, 230, 550, bg_color=SOF_UI_BG_CARD, border_color=SOF_UI_BORDER, alpha=0xE6)
    load_ops += [
        (call_script, "script_sof_villages_get_player_status"),
        (str_store_string, s10, "@Rango {reg0}/6: {s0}"),
        (str_store_string, s11, "@Epiteto: {s1}  |  Conf.: {reg1}%"),
        (call_script, "script_sof_court_get_camp_aide_status"),
        (str_store_string, s12, "@Ayudante: {s0}"),
    ]
    load_ops += sof_ui_text(66, 610, s10, color=SOF_UI_GOLD, size=710)
    load_ops += sof_ui_text(66, 588, s11, color=SOF_UI_TEXT_MUTED, size=640)
    load_ops += sof_ui_text(66, 566, s12, color=SOF_UI_TEXT_MAIN, size=650)
    load_ops += sof_ui_hline(64, 554, 210, color=SOF_UI_BORDER)
    load_ops += sof_ui_text(66, 530, "@FEUDOS Y ALDEAS", color=SOF_UI_GOLD, size=690)

    village_slots = [
        ("$g_sof_ui_sel_0", "p_village_1", 488),
        ("$g_sof_ui_sel_1", "p_village_2", 442),
        ("$g_sof_ui_sel_2", "p_village_3", 396),
        ("$g_sof_ui_sel_3", "p_village_4", 350),
    ]
    for dest_v, vil_id, vy in village_slots:
        load_ops += [
            (call_script, "script_sof_villages_get_village_summary", vil_id),
            (str_store_string, s13, "@{s0}  ({reg5}d/sem)"),
        ]
        load_ops += sof_ui_pill_button(dest_v, 64, vy, 210, 34, s13, size=650)

    load_ops += sof_ui_hline(64, 326, 210, color=SOF_UI_BORDER)
    load_ops += sof_ui_text(66, 300, "@POLITICA FISCAL ALDEA", color=SOF_UI_TEXT_MUTED, size=640)
    load_ops += sof_ui_pill_button("$g_sof_ui_act_12", 64, 258, 98, 30, "@Baja", size=660)
    load_ops += sof_ui_pill_button("$g_sof_ui_act_13", 174, 258, 100, 30, "@Equilibrada", size=660)
    load_ops += sof_ui_pill_button("$g_sof_ui_act_14", 64, 218, 210, 30, "@Entrenar Milicia", size=670)

    # --- COLUMNA CENTRAL (48%: x=294, w=416) ---
    load_ops += sof_ui_panel(294, 84, 416, 550, bg_color=SOF_UI_BG_CARD, border_color=SOF_UI_BORDER, alpha=0xE6)

    # Contenido dinamico segun pestana
    # Tab 0 (Resumen) y Tab 2 (Aldeas y Feudos): 3 barras + cuadricula 2x3 de mejoras
    tab_village_ops = [
        (call_script, "script_sof_villages_get_village_summary", "$g_sof_ui_sel_village"),
        (assign, ":v_prosp", reg1),
        (assign, ":v_coex", reg2),
        (assign, ":v_mil", reg3),
        (str_store_string, s20, "@FEUDO: {s0}   (+{reg5}d/sem)"),
    ]
    tab_village_ops += sof_ui_text(310, 608, s20, color=SOF_UI_GOLD, size=760)
    tab_village_ops += sof_ui_text(310, 578, "@Prosperidad", color=SOF_UI_TEXT_MUTED, size=660)
    tab_village_ops += sof_ui_bar(416, 581, 274, 10, ":v_prosp", fill_color=SOF_UI_POS)
    tab_village_ops += sof_ui_text(310, 554, "@Convivencia", color=SOF_UI_TEXT_MUTED, size=660)
    tab_village_ops += sof_ui_bar(416, 557, 274, 10, ":v_coex", fill_color=SOF_UI_GOLD)
    tab_village_ops += sof_ui_text(310, 530, "@Milicia Local", color=SOF_UI_TEXT_MUTED, size=660)
    tab_village_ops += sof_ui_bar(416, 533, 274, 10, ":v_mil", fill_color=SOF_UI_WARN)
    tab_village_ops += sof_ui_hline(308, 514, 388, color=SOF_UI_BORDER)
    tab_village_ops += sof_ui_text(310, 490, "@MEJORAS PRODUCTIVAS (2x3)", color=SOF_UI_GOLD, size=700)

    upg_grid = [
        (SOF_VILLAGE_UPG_IRRIGATION, "$g_sof_ui_act_0", 308, 396),
        (SOF_VILLAGE_UPG_MILL, "$g_sof_ui_act_1", 506, 396),
        (SOF_VILLAGE_UPG_MARKET, "$g_sof_ui_act_2", 308, 294),
        (SOF_VILLAGE_UPG_SMITHY, "$g_sof_ui_act_3", 506, 294),
        (SOF_VILLAGE_UPG_GRANARY, "$g_sof_ui_act_4", 308, 192),
        (SOF_VILLAGE_UPG_MILITIA_HALL, "$g_sof_ui_act_5", 506, 192),
    ]
    for upg_bit, btn_var, ux, uy in upg_grid:
        tab_village_ops += sof_ui_panel(ux, uy, 188, 86, bg_color=SOF_UI_BG_SUB, border_color=SOF_UI_BORDER, alpha=0xE2)
        tab_village_ops += [
            (call_script, "script_sof_villages_get_village_upgrade_info", "$g_sof_ui_sel_village", upg_bit),
            (str_store_string, s21, "@{s0}"),
            (try_begin),
                (eq, reg0, 1),
                (str_store_string, s22, "@Construido (+{reg2}d)"),
                (str_store_string, s23, "@Activo"),
            (else_try),
                (str_store_string, s22, "@Costo: {reg1}d (+{reg2}d)"),
                (str_store_string, s23, "@Construir"),
            (end_try),
        ]
        tab_village_ops += sof_ui_text(ux + 10, uy + 62, s21, color=SOF_UI_TEXT_MAIN, size=670)
        tab_village_ops += sof_ui_text(ux + 10, uy + 42, s22, color=SOF_UI_TEXT_MUTED, size=610)
        tab_village_ops += sof_ui_pill_button(btn_var, ux + 10, uy + 8, 168, 26, s23, size=640)

    # Tab 1: Corte Real
    tab_court_ops = [
        (call_script, "script_sof_court_get_court_summary"),
        (str_store_string, s20, "@CORTE REAL ({s0})"),
        (str_store_string, s21, "@1. {s1}"),
        (str_store_string, s22, "@2. {s2}"),
        (str_store_string, s23, "@3. {s3}"),
        (str_store_string, s24, "@4. {s4}"),
        (str_store_string, s25, "@5. {s5}"),
        (str_store_string, s26, "@Convivencia: {s6}  |  Audiencias pendientes: {reg8}"),
    ]
    tab_court_ops += sof_ui_text(310, 606, s20, color=SOF_UI_GOLD, size=760)
    tab_court_ops += sof_ui_text(310, 566, s21, color=SOF_UI_TEXT_MAIN, size=700)
    tab_court_ops += sof_ui_text(310, 534, s22, color=SOF_UI_TEXT_MAIN, size=700)
    tab_court_ops += sof_ui_text(310, 502, s23, color=SOF_UI_TEXT_MAIN, size=700)
    tab_court_ops += sof_ui_text(310, 470, s24, color=SOF_UI_TEXT_MAIN, size=700)
    tab_court_ops += sof_ui_text(310, 438, s25, color=SOF_UI_TEXT_MAIN, size=700)
    tab_court_ops += sof_ui_hline(308, 414, 388, color=SOF_UI_BORDER)
    tab_court_ops += sof_ui_text(310, 386, s26, color=SOF_UI_TEXT_MUTED, size=670)
    tab_court_ops += sof_ui_pill_button("$g_sof_ui_act_6", 310, 326, 186, 34, "@Usar Poder Senescal", size=670)
    tab_court_ops += sof_ui_pill_button("$g_sof_ui_act_7", 508, 326, 186, 34, "@Convivencia Tolerante", size=670)

    # Tab 3: Guarniciones y Patrullas
    tab_garrison_ops = [
        (call_script, "script_sof_court_get_garrison_and_patrol_status"),
        (str_store_string, s20, "@GUARNICIONES, PATRULLAS Y CAPITANES"),
        (str_store_string, s21, "@Reclutadores activos: {reg0} / {reg1}"),
        (str_store_string, s22, "@Patrullas activas: {reg2} / {reg3}"),
        (str_store_string, s23, "@Capitanes activos: {reg4} / {reg5}"),
        (str_store_string, s24, "@Coste semanal estimado: -{reg6}d/sem  |  Centros: {reg7}"),
    ]
    tab_garrison_ops += sof_ui_text(310, 606, s20, color=SOF_UI_GOLD, size=740)
    tab_garrison_ops += sof_ui_text(310, 560, s21, color=SOF_UI_TEXT_MAIN, size=710)
    tab_garrison_ops += sof_ui_text(310, 526, s22, color=SOF_UI_TEXT_MAIN, size=710)
    tab_garrison_ops += sof_ui_text(310, 492, s23, color=SOF_UI_TEXT_MAIN, size=710)
    tab_garrison_ops += sof_ui_text(310, 454, s24, color=SOF_UI_WARN, size=690)
    tab_garrison_ops += sof_ui_pill_button("$g_sof_ui_act_8", 310, 384, 186, 34, "@Enviar Reclutador", size=680)
    tab_garrison_ops += sof_ui_pill_button("$g_sof_ui_act_9", 508, 384, 186, 34, "@Desplegar Patrulla", size=680)

    # Tab 4: Codice y Cronica
    tab_codex_ops = [
        (call_script, "script_sof_battles_get_chronicle_summary"),
        (str_store_string, s20, "@CODICE DE CAMPAÑA Y LEGADO"),
        (str_store_string, s21, "@Victorias: {reg0}  |  Duelos: {reg1}  |  Estandartes: {reg2}"),
        (str_store_string, s22, "@Trofeos en tienda: {reg3}  |  Rango Veteranos: {reg4}"),
        (str_store_string, s23, "@{s0}"),
        (call_script, "script_sof_villages_get_scholar_and_legacy_status"),
        (str_store_string, s24, "@Eruditos y Tratados: {s0}"),
    ]
    tab_codex_ops += sof_ui_text(310, 606, s20, color=SOF_UI_GOLD, size=740)
    tab_codex_ops += sof_ui_text(310, 560, s21, color=SOF_UI_TEXT_MAIN, size=700)
    tab_codex_ops += sof_ui_text(310, 528, s22, color=SOF_UI_TEXT_MAIN, size=700)
    tab_codex_ops += sof_ui_text(310, 490, s23, color=SOF_UI_TEXT_MUTED, size=670)
    tab_codex_ops += sof_ui_hline(308, 466, 388, color=SOF_UI_BORDER)
    tab_codex_ops += sof_ui_text(310, 434, s24, color=SOF_UI_GOLD, size=680)

    load_ops += [
        (try_begin),
            (this_or_next|eq, "$g_sof_ui_house_tab", 0),
            (eq, "$g_sof_ui_house_tab", 2),
    ] + tab_village_ops + [
        (else_try),
            (eq, "$g_sof_ui_house_tab", 1),
    ] + tab_court_ops + [
        (else_try),
            (eq, "$g_sof_ui_house_tab", 3),
    ] + tab_garrison_ops + [
        (else_try),
    ] + tab_codex_ops + [
        (end_try),
    ]

    # --- COLUMNA DERECHA (26%: x=720, w=226) — PANEL DEL CONSEJERO ---
    load_ops += sof_ui_panel(720, 84, 226, 550, bg_color=SOF_UI_BG_CARD, border_color=SOF_UI_BORDER, alpha=0xE6)
    load_ops += [
        (call_script, "script_sof_court_get_advisor_recommendations"),
        (str_store_string, s30, "@CONSEJERO: {s0}"),
        (str_store_string, s31, "@1) {s1}"),
        (str_store_string, s32, "@2) {s2}"),
    ]
    load_ops += sof_ui_text(732, 608, s30, color=SOF_UI_GOLD, size=710)
    load_ops += sof_ui_hline(730, 594, 206, color=SOF_UI_BORDER)

    # Recomendacion 1
    load_ops += sof_ui_panel(730, 444, 206, 134, bg_color=SOF_UI_BG_SUB, border_color=SOF_UI_BORDER, alpha=0xE2)
    load_ops += sof_ui_text(740, 550, s31, color=SOF_UI_TEXT_MAIN, size=640)
    load_ops += sof_ui_pill_button("$g_sof_ui_act_10", 740, 456, 88, 28, "@Aprobar", text_color=SOF_UI_POS, size=640)
    load_ops += sof_ui_pill_button("$g_sof_ui_act_11", 836, 456, 90, 28, "@Delegar", text_color=SOF_UI_GOLD, size=640)

    # Recomendacion 2
    load_ops += sof_ui_panel(730, 294, 206, 134, bg_color=SOF_UI_BG_SUB, border_color=SOF_UI_BORDER, alpha=0xE2)
    load_ops += sof_ui_text(740, 400, s32, color=SOF_UI_TEXT_MAIN, size=640)
    load_ops += sof_ui_pill_button("$g_sof_ui_act_15", 740, 306, 186, 28, "@Actualizar Consejo", size=640)

    load_ops += sof_ui_done_button("$g_sof_ui_btn_done", x=860, y=44)

    event_ops = [
        (store_trigger_param_1, ":obj"),
        (try_begin),
            (eq, ":obj", "$g_sof_ui_btn_done"),
            (presentation_set_duration, 0),
        (else_try),
            (eq, ":obj", "$g_sof_ui_tab_0"),
            (assign, "$g_sof_ui_house_tab", 0),
            (start_presentation, "prsnt_sof_house_court"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_tab_1"),
            (assign, "$g_sof_ui_house_tab", 1),
            (start_presentation, "prsnt_sof_house_court"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_tab_2"),
            (assign, "$g_sof_ui_house_tab", 2),
            (start_presentation, "prsnt_sof_house_court"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_tab_3"),
            (assign, "$g_sof_ui_house_tab", 3),
            (start_presentation, "prsnt_sof_house_court"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_tab_4"),
            (assign, "$g_sof_ui_house_tab", 4),
            (start_presentation, "prsnt_sof_house_court"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_sel_0"),
            (assign, "$g_sof_ui_sel_village", "p_village_1"),
            (start_presentation, "prsnt_sof_house_court"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_sel_1"),
            (assign, "$g_sof_ui_sel_village", "p_village_2"),
            (start_presentation, "prsnt_sof_house_court"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_sel_2"),
            (assign, "$g_sof_ui_sel_village", "p_village_3"),
            (start_presentation, "prsnt_sof_house_court"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_sel_3"),
            (assign, "$g_sof_ui_sel_village", "p_village_4"),
            (start_presentation, "prsnt_sof_house_court"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_0"),
            (call_script, "script_sof_villages_do_build_village_upgrade", "$g_sof_ui_sel_village", SOF_VILLAGE_UPG_IRRIGATION),
            (start_presentation, "prsnt_sof_house_court"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_1"),
            (call_script, "script_sof_villages_do_build_village_upgrade", "$g_sof_ui_sel_village", SOF_VILLAGE_UPG_MILL),
            (start_presentation, "prsnt_sof_house_court"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_2"),
            (call_script, "script_sof_villages_do_build_village_upgrade", "$g_sof_ui_sel_village", SOF_VILLAGE_UPG_MARKET),
            (start_presentation, "prsnt_sof_house_court"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_3"),
            (call_script, "script_sof_villages_do_build_village_upgrade", "$g_sof_ui_sel_village", SOF_VILLAGE_UPG_SMITHY),
            (start_presentation, "prsnt_sof_house_court"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_4"),
            (call_script, "script_sof_villages_do_build_village_upgrade", "$g_sof_ui_sel_village", SOF_VILLAGE_UPG_GRANARY),
            (start_presentation, "prsnt_sof_house_court"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_5"),
            (call_script, "script_sof_villages_do_build_village_upgrade", "$g_sof_ui_sel_village", SOF_VILLAGE_UPG_MILITIA_HALL),
            (start_presentation, "prsnt_sof_house_court"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_6"),
            (call_script, "script_sof_court_do_use_office_power", SOF_OFFICE_SENESCHAL_WAZIR),
            (start_presentation, "prsnt_sof_house_court"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_7"),
            (call_script, "script_sof_court_do_set_coexistence_policy", SOF_COEXIST_TOLERANT),
            (start_presentation, "prsnt_sof_house_court"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_8"),
            (call_script, "script_sof_court_do_dispatch_recruiter", "$g_sof_ui_sel_town", 20),
            (start_presentation, "prsnt_sof_house_court"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_9"),
            (call_script, "script_sof_court_do_spawn_patrol", "$g_sof_ui_sel_town", 1),
            (start_presentation, "prsnt_sof_house_court"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_10"),
            (call_script, "script_sof_court_do_execute_advisor_rec", 1, 0),
            (start_presentation, "prsnt_sof_house_court"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_11"),
            (call_script, "script_sof_court_do_execute_advisor_rec", 1, 1),
            (start_presentation, "prsnt_sof_house_court"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_12"),
            (call_script, "script_sof_villages_do_set_village_tax_policy", "$g_sof_ui_sel_village", SOF_VILLAGE_TAX_LOW),
            (start_presentation, "prsnt_sof_house_court"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_13"),
            (call_script, "script_sof_villages_do_set_village_tax_policy", "$g_sof_ui_sel_village", SOF_VILLAGE_TAX_BALANCED),
            (start_presentation, "prsnt_sof_house_court"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_14"),
            (call_script, "script_sof_villages_do_train_village_militia", "$g_sof_ui_sel_village"),
            (start_presentation, "prsnt_sof_house_court"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_15"),
            (call_script, "script_sof_court_do_refresh_advisor"),
            (start_presentation, "prsnt_sof_house_court"),
        (end_try),
    ]

    return (
        "sof_house_court",
        0,
        0,
        [
            (ti_on_presentation_load, load_ops),
            (ti_on_presentation_event_state_change, event_ops),
        ],
    )


def _build_economy_bank_presentation():
    """Pantalla 4: Economia y Banca Templaria / Hawala (4 pestanas, 58% / 42%)."""
    load_ops = [
        (set_fixed_point_multiplier, 1000),
        (presentation_set_duration, 999999),
        (call_script, "script_sof_ui_init_defaults"),
    ]

    # Marco modal 920x680
    load_ops += sof_ui_panel(40, 35, 920, 680, bg_color=SOF_UI_BG_DARK, border_color=SOF_UI_BORDER_GOLD, alpha=0xEC)
    load_ops += sof_ui_text(58, 684, "@ECONOMIA Y BANCA TEMPLARIA / HAWALA", color=SOF_UI_GOLD, size=860)

    tabs = [
        ("$g_sof_ui_tab_0", "@Comparador"),
        ("$g_sof_ui_tab_1", "@Banca / Hawala"),
        ("$g_sof_ui_tab_2", "@Fondacos"),
        ("$g_sof_ui_tab_3", "@Caravanas"),
    ]
    load_ops += sof_ui_tab_bar(tabs, "$g_sof_ui_econ_tab", x_start=56, y=646, tab_width=220, total_w=888)

    # --- COLUMNA IZQUIERDA (58%: x=54, w=512) ---
    load_ops += sof_ui_panel(54, 84, 512, 550, bg_color=SOF_UI_BG_CARD, border_color=SOF_UI_BORDER, alpha=0xE6)

    # Selector compacto de ciudad base
    load_ops += [
        (str_store_party_name, s10, "$g_sof_ui_sel_town"),
        (str_store_string, s11, "@PLAZA BASE: {s10}"),
    ]
    load_ops += sof_ui_text(68, 608, s11, color=SOF_UI_GOLD, size=740)
    load_ops += sof_ui_pill_button("$g_sof_ui_sel_0", 290, 600, 64, 26, "@Plaza 1", size=620)
    load_ops += sof_ui_pill_button("$g_sof_ui_sel_1", 360, 600, 64, 26, "@Plaza 2", size=620)
    load_ops += sof_ui_pill_button("$g_sof_ui_sel_2", 430, 600, 64, 26, "@Plaza 3", size=620)
    load_ops += sof_ui_pill_button("$g_sof_ui_sel_3", 500, 600, 56, 26, "@Pl. 6", size=620)
    load_ops += sof_ui_hline(66, 590, 488, color=SOF_UI_BORDER)

    # Vista Comparador (Tabs 0 y 1)
    comp_ops = sof_ui_text(68, 566, "@Bien  |  Destino  |  Compra / Venta  |  Margen  |  Auto-Buy", color=SOF_UI_TEXT_MUTED, size=640)
    trade_rows = [
        ("itm_spice", "p_town_2", "$g_sof_ui_act_0", 514),
        ("itm_raw_silk", "p_town_3", "$g_sof_ui_act_1", 440),
        ("itm_velvet", "p_town_4", "$g_sof_ui_act_2", 366),
        ("itm_salt", "p_town_6", "$g_sof_ui_act_3", 292),
    ]
    for itm_id, dest_town, chk_var, ry in trade_rows:
        comp_ops += sof_ui_panel(66, ry, 488, 60, bg_color=SOF_UI_BG_SUB, border_color=SOF_UI_BORDER, alpha=0xE0)
        comp_ops += [
            (call_script, "script_sof_economy_get_price_comparison", "$g_sof_ui_sel_town", dest_town, itm_id),
            (assign, ":margin_pct", reg2),
            (assign, ":auto_on", reg5),
            (str_store_string, s12, "@{s0} -> {s1}  |  {reg0}d / {reg1}d  ({s2})"),
        ]
        comp_ops += sof_ui_text(78, ry + 34, s12, color=SOF_UI_TEXT_MAIN, size=660, dest=reg22)
        comp_ops += [
            (try_begin),
                (gt, ":margin_pct", 0),
                (overlay_set_color, reg22, SOF_UI_POS),
            (else_try),
                (lt, ":margin_pct", 0),
                (overlay_set_color, reg22, SOF_UI_NEG),
            (end_try),
        ]
        comp_ops += sof_ui_checkbox_toggle(chk_var, 78, ry + 10, ":auto_on", "@Auto-Buy en esta plaza", size=640)

    # Vista Fondacos (Tab 2)
    fondaco_ops = [
        (call_script, "script_sof_economy_get_fondaco_status", "$g_sof_ui_sel_town"),
        (str_store_string, s12, "@CONCESION DE FONDACO: {s0}"),
        (str_store_string, s13, "@Aranceles: +{reg2}d/sem  |  Bono Lujo: +{reg3}%  |  Obras: {s1}"),
    ]
    fondaco_ops += sof_ui_text(68, 558, s12, color=SOF_UI_GOLD, size=740)
    fondaco_ops += sof_ui_text(68, 526, s13, color=SOF_UI_TEXT_MAIN, size=670)
    fondaco_ops += sof_ui_pill_button("$g_sof_ui_act_4", 68, 462, 146, 34, "@Fondaco Venecia", size=670)
    fondaco_ops += sof_ui_pill_button("$g_sof_ui_act_5", 224, 462, 146, 34, "@Fondaco Genova", size=670)
    fondaco_ops += sof_ui_pill_button("$g_sof_ui_act_6", 380, 462, 146, 34, "@Fondaco Pisa", size=670)

    # Vista Caravanas / Commenda (Tab 3)
    caravan_ops = sof_ui_text(68, 562, "@CONTRATOS COMMENDA Y CARAVANAS", color=SOF_UI_GOLD, size=740)
    for slot_i, cy in [(0, 504), (1, 434), (2, 364)]:
        caravan_ops += sof_ui_panel(66, cy, 488, 56, bg_color=SOF_UI_BG_SUB, border_color=SOF_UI_BORDER, alpha=0xE0)
        caravan_ops += [
            (call_script, "script_sof_economy_get_commenda_status", slot_i),
            (str_store_string, s14, "@Ruta {s0}  |  {s1}  |  Dividendo est.: +{reg6}d"),
        ]
        caravan_ops += sof_ui_text(78, cy + 20, s14, color=SOF_UI_TEXT_MAIN, size=660)
    caravan_ops += sof_ui_pill_button("$g_sof_ui_act_7", 68, 304, 240, 34, "@Invertir Commenda (1000d)", size=680)

    load_ops += [
        (try_begin),
            (this_or_next|eq, "$g_sof_ui_econ_tab", 0),
            (eq, "$g_sof_ui_econ_tab", 1),
    ] + comp_ops + [
        (else_try),
            (eq, "$g_sof_ui_econ_tab", 2),
    ] + fondaco_ops + [
        (else_try),
    ] + caravan_ops + [
        (end_try),
    ]

    # --- COLUMNA DERECHA (42%: x=578, w=368) — 2 TARJETAS APILADAS ---
    # Tarjeta Superior: Banca Templaria / Hawala
    load_ops += sof_ui_panel(578, 368, 368, 266, bg_color=SOF_UI_BG_CARD, border_color=SOF_UI_BORDER_GOLD, alpha=0xE8)
    load_ops += [
        (call_script, "script_sof_economy_get_bank_status", "$g_sof_ui_sel_town"),
        (str_store_string, s20, "@BANCA TEMPLARIA / HAWALA"),
        (str_store_string, s21, "@Deposito Templario: +{reg0}d  |  Deuda: -{reg1}d"),
        (str_store_string, s22, "@Saldo Hawala: +{reg2}d  |  Solvencia: {reg3}/100"),
        (str_store_string, s23, "@Red: {s0}  |  Sello: {s1}"),
    ]
    load_ops += sof_ui_text(592, 608, s20, color=SOF_UI_GOLD, size=740)
    load_ops += sof_ui_hline(590, 594, 342, color=SOF_UI_BORDER)
    load_ops += sof_ui_text(592, 562, s21, color=SOF_UI_TEXT_MAIN, size=670)
    load_ops += sof_ui_text(592, 534, s22, color=SOF_UI_POS, size=670)
    load_ops += sof_ui_text(592, 504, s23, color=SOF_UI_TEXT_MUTED, size=650)
    load_ops += sof_ui_pill_button("$g_sof_ui_act_8", 592, 434, 162, 32, "@Depositar +500d", text_color=SOF_UI_POS, size=660)
    load_ops += sof_ui_pill_button("$g_sof_ui_act_9", 764, 434, 162, 32, "@Retirar -500d", text_color=SOF_UI_GOLD, size=660)
    load_ops += sof_ui_pill_button("$g_sof_ui_act_10", 592, 390, 334, 32, "@Transferir +500d a Hawala", size=660)

    # Tarjeta Inferior: Flujo Semanal con barras horizontales y total neto dorado
    load_ops += sof_ui_panel(578, 84, 368, 272, bg_color=SOF_UI_BG_CARD, border_color=SOF_UI_BORDER, alpha=0xE8)
    load_ops += [
        (call_script, "script_sof_economy_get_weekly_projection_and_alerts"),
        (assign, ":net_w", reg0),
        (assign, ":inc_w", reg1),
        (assign, ":exp_w", reg2),
        (assign, ":ent_w", reg3),
        (store_div, ":inc_pct", ":inc_w", 30),
        (store_div, ":exp_pct", ":exp_w", 30),
        (store_div, ":ent_pct", ":ent_w", 20),
        (str_store_string, s24, "@Ingresos brutos: +{reg1}d"),
        (str_store_string, s25, "@Gastos y salarios: -{reg2}d"),
        (str_store_string, s26, "@Talleres y comercio: +{reg3}d"),
        (try_begin),
            (ge, ":net_w", 0),
            (str_store_string, s27, "@TOTAL NETO: +{reg0}d/sem"),
        (else_try),
            (str_store_string, s27, "@TOTAL NETO: {reg0}d/sem"),
        (end_try),
        (str_store_string, s28, "@{s0}"),
    ]
    load_ops += sof_ui_text(592, 330, "@FLUJO SEMANAL", color=SOF_UI_GOLD, size=740)
    load_ops += sof_ui_hline(590, 316, 342, color=SOF_UI_BORDER)
    load_ops += sof_ui_text(592, 288, s24, color=SOF_UI_TEXT_MAIN, size=650)
    load_ops += sof_ui_bar(592, 272, 336, 9, ":inc_pct", fill_color=SOF_UI_POS)
    load_ops += sof_ui_text(592, 244, s25, color=SOF_UI_TEXT_MAIN, size=650)
    load_ops += sof_ui_bar(592, 228, 336, 9, ":exp_pct", fill_color=SOF_UI_NEG)
    load_ops += sof_ui_text(592, 200, s26, color=SOF_UI_TEXT_MAIN, size=650)
    load_ops += sof_ui_bar(592, 184, 336, 9, ":ent_pct", fill_color=SOF_UI_GOLD)
    load_ops += sof_ui_hline(590, 162, 342, color=SOF_UI_BORDER)
    load_ops += sof_ui_text(592, 134, s27, color=SOF_UI_GOLD, size=760)
    load_ops += sof_ui_text(592, 104, s28, color=SOF_UI_WARN, size=640)

    load_ops += sof_ui_done_button("$g_sof_ui_btn_done", x=860, y=44)

    event_ops = [
        (store_trigger_param_1, ":obj"),
        (try_begin),
            (eq, ":obj", "$g_sof_ui_btn_done"),
            (presentation_set_duration, 0),
        (else_try),
            (eq, ":obj", "$g_sof_ui_tab_0"),
            (assign, "$g_sof_ui_econ_tab", 0),
            (start_presentation, "prsnt_sof_economy_bank"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_tab_1"),
            (assign, "$g_sof_ui_econ_tab", 1),
            (start_presentation, "prsnt_sof_economy_bank"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_tab_2"),
            (assign, "$g_sof_ui_econ_tab", 2),
            (start_presentation, "prsnt_sof_economy_bank"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_tab_3"),
            (assign, "$g_sof_ui_econ_tab", 3),
            (start_presentation, "prsnt_sof_economy_bank"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_sel_0"),
            (assign, "$g_sof_ui_sel_town", "p_town_1"),
            (start_presentation, "prsnt_sof_economy_bank"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_sel_1"),
            (assign, "$g_sof_ui_sel_town", "p_town_2"),
            (start_presentation, "prsnt_sof_economy_bank"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_sel_2"),
            (assign, "$g_sof_ui_sel_town", "p_town_3"),
            (start_presentation, "prsnt_sof_economy_bank"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_sel_3"),
            (assign, "$g_sof_ui_sel_town", "p_town_6"),
            (start_presentation, "prsnt_sof_economy_bank"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_0"),
            (call_script, "script_sof_economy_get_auto_order", "$g_sof_ui_sel_town", "itm_spice"),
            (store_sub, ":new_en", 1, reg0),
            (call_script, "script_sof_economy_do_set_auto_order", "$g_sof_ui_sel_town", "itm_spice", ":new_en", 85, 115),
            (start_presentation, "prsnt_sof_economy_bank"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_1"),
            (call_script, "script_sof_economy_get_auto_order", "$g_sof_ui_sel_town", "itm_raw_silk"),
            (store_sub, ":new_en", 1, reg0),
            (call_script, "script_sof_economy_do_set_auto_order", "$g_sof_ui_sel_town", "itm_raw_silk", ":new_en", 85, 115),
            (start_presentation, "prsnt_sof_economy_bank"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_2"),
            (call_script, "script_sof_economy_get_auto_order", "$g_sof_ui_sel_town", "itm_velvet"),
            (store_sub, ":new_en", 1, reg0),
            (call_script, "script_sof_economy_do_set_auto_order", "$g_sof_ui_sel_town", "itm_velvet", ":new_en", 85, 115),
            (start_presentation, "prsnt_sof_economy_bank"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_3"),
            (call_script, "script_sof_economy_get_auto_order", "$g_sof_ui_sel_town", "itm_salt"),
            (store_sub, ":new_en", 1, reg0),
            (call_script, "script_sof_economy_do_set_auto_order", "$g_sof_ui_sel_town", "itm_salt", ":new_en", 85, 115),
            (start_presentation, "prsnt_sof_economy_bank"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_4"),
            (call_script, "script_sof_economy_do_grant_fondaco", "$g_sof_ui_sel_town", SOF_REPUBLIC_VENICE),
            (start_presentation, "prsnt_sof_economy_bank"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_5"),
            (call_script, "script_sof_economy_do_grant_fondaco", "$g_sof_ui_sel_town", SOF_REPUBLIC_GENOA),
            (start_presentation, "prsnt_sof_economy_bank"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_6"),
            (call_script, "script_sof_economy_do_grant_fondaco", "$g_sof_ui_sel_town", SOF_REPUBLIC_PISA),
            (start_presentation, "prsnt_sof_economy_bank"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_7"),
            (call_script, "script_sof_economy_do_invest_commenda", "$g_sof_ui_sel_town", "p_town_6", 1000, 1),
            (start_presentation, "prsnt_sof_economy_bank"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_8"),
            (call_script, "script_sof_economy_do_bank_operation", "$g_sof_ui_sel_town", 0, 1, 500),
            (start_presentation, "prsnt_sof_economy_bank"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_9"),
            (call_script, "script_sof_economy_do_bank_operation", "$g_sof_ui_sel_town", 0, 2, 500),
            (start_presentation, "prsnt_sof_economy_bank"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_10"),
            (call_script, "script_sof_economy_do_bank_operation", "$g_sof_ui_sel_town", 1, 1, 500),
            (start_presentation, "prsnt_sof_economy_bank"),
        (end_try),
    ]

    return (
        "sof_economy_bank",
        0,
        0,
        [
            (ti_on_presentation_load, load_ops),
            (ti_on_presentation_event_state_change, event_ops),
        ],
    )


def _build_diplomacy_nemesis_presentation():
    """Pantalla 5: Diplomacia, Dinastia y Tablero de Nemesis (4 pestanas, 38% / 62%)."""
    load_ops = [
        (set_fixed_point_multiplier, 1000),
        (presentation_set_duration, 999999),
        (call_script, "script_sof_ui_init_defaults"),
    ]

    # Marco modal 920x680
    load_ops += sof_ui_panel(40, 35, 920, 680, bg_color=SOF_UI_BG_DARK, border_color=SOF_UI_BORDER_GOLD, alpha=0xEC)
    load_ops += sof_ui_text(58, 684, "@DIPLOMACIA, DINASTIA Y TABLERO DE NEMESIS", color=SOF_UI_GOLD, size=840)

    tabs = [
        ("$g_sof_ui_tab_0", "@Reinos"),
        ("$g_sof_ui_tab_1", "@Dinastia / Capitulo"),
        ("$g_sof_ui_tab_2", "@Nemesis e Intriga"),
        ("$g_sof_ui_tab_3", "@Victoria"),
    ]
    load_ops += sof_ui_tab_bar(tabs, "$g_sof_ui_dip_tab", x_start=56, y=646, tab_width=220, total_w=888)

    # --- COLUMNA IZQUIERDA (38%: x=54, w=336) — 6 REINOS DEL LEVANTE ---
    load_ops += sof_ui_panel(54, 84, 336, 550, bg_color=SOF_UI_BG_CARD, border_color=SOF_UI_BORDER, alpha=0xE6)
    load_ops += sof_ui_text(68, 608, "@REINOS Y ORDENES DEL LEVANTE", color=SOF_UI_GOLD, size=710)
    load_ops += sof_ui_hline(66, 594, 312, color=SOF_UI_BORDER)

    kingdom_rows = [
        ("fac_kingdom_1", "mesh_ui_kingdom_shield_1", "$g_sof_ui_sel_0", 528),
        ("fac_kingdom_2", "mesh_ui_kingdom_shield_2", "$g_sof_ui_sel_1", 458),
        ("fac_kingdom_3", "mesh_ui_kingdom_shield_3", "$g_sof_ui_sel_2", 388),
        ("fac_kingdom_4", "mesh_ui_kingdom_shield_4", "$g_sof_ui_sel_3", 318),
        ("fac_kingdom_5", "mesh_ui_kingdom_shield_5", "$g_sof_ui_sel_4", 248),
        ("fac_kingdom_6", "mesh_ui_kingdom_shield_6", "$g_sof_ui_sel_5", 178),
    ]
    for fac_id, shield_mesh, sel_var, ky in kingdom_rows:
        load_ops += sof_ui_panel(66, ky, 312, 58, bg_color=SOF_UI_BG_SUB, border_color=SOF_UI_BORDER, alpha=0xE0)
        load_ops += sof_ui_mesh(shield_mesh, 72, ky + 6, scale_x=420, scale_y=420)
        load_ops += [
            (call_script, "script_sof_diplomacy_get_kingdom_status", fac_id),
            (str_store_string, s10, "@{s0}"),
            (str_store_string, s11, "@Rel: {reg0}  |  {s1}"),
        ]
        load_ops += sof_ui_button(sel_var, 118, ky + 32, s10, color=SOF_UI_TEXT_MAIN, hilight=SOF_UI_GOLD, size=690)
        load_ops += sof_ui_text(118, ky + 10, s11, color=SOF_UI_TEXT_MUTED, size=630)

    load_ops += sof_ui_pill_button("$g_sof_ui_act_0", 66, 102, 312, 34, "@Proponer Tregua Hudna (30d)", text_color=SOF_UI_GOLD, size=680)

    # --- COLUMNA DERECHA (62%: x=402, w=544) ---
    # Tarjeta Superior (y=342, h=292): Nemesis / Dinastia / Acto segun pestana
    load_ops += sof_ui_panel(402, 342, 544, 292, bg_color=SOF_UI_BG_CARD, border_color=SOF_UI_BORDER_GOLD, alpha=0xE8)

    # Vista Nemesis e Intriga (Tabs 0 y 2)
    nem_ops = [
        (call_script, "script_sof_battles_get_nemesis_info", "$g_sof_ui_sel_nemesis"),
        (str_store_string, s20, "@NEMESIS ACTIVO: {s0} ({s1})"),
        (str_store_string, s21, "@Marcador V/D: {reg2} / {reg1}  |  Cicatrices: {reg3}  |  Honor rival: {reg5}"),
        (call_script, "script_sof_diplomacy_get_intrigue_overview", "$g_sof_ui_sel_kingdom"),
        (str_store_string, s22, "@Intriga: {s0}"),
        (str_store_string, s23, "@Masyaf / Hashashin: {s1}"),
    ]
    nem_ops += sof_ui_text(418, 606, s20, color=SOF_UI_GOLD, size=740)
    nem_ops += sof_ui_hline(416, 592, 514, color=SOF_UI_BORDER)
    nem_ops += sof_ui_text(418, 558, s21, color=SOF_UI_TEXT_MAIN, size=680)
    nem_ops += sof_ui_text(418, 524, s22, color=SOF_UI_TEXT_MUTED, size=660)
    nem_ops += sof_ui_text(418, 492, s23, color=SOF_UI_WARN, size=660)
    nem_ops += sof_ui_pill_button("$g_sof_ui_act_1", 418, 376, 160, 34, "@Siguiente Nemesis", size=660)
    nem_ops += sof_ui_pill_button("$g_sof_ui_act_2", 590, 376, 160, 34, "@Desplegar Espia", size=660)
    nem_ops += sof_ui_pill_button("$g_sof_ui_act_3", 762, 376, 168, 34, "@Inteligencia Masyaf", size=660)

    # Vista Dinastia / Capitulo (Tab 1)
    dyn_ops = [
        (call_script, "script_sof_diplomacy_get_dynasty_or_chapter_status", "$g_sof_ui_sel_kingdom"),
        (str_store_string, s20, "@REGIMEN: {s0}"),
        (str_store_string, s21, "@{s1}"),
        (str_store_string, s22, "@Herederos / Votos: {reg1}  |  Generacion: {reg7}"),
    ]
    dyn_ops += sof_ui_text(418, 606, s20, color=SOF_UI_GOLD, size=740)
    dyn_ops += sof_ui_hline(416, 592, 514, color=SOF_UI_BORDER)
    dyn_ops += sof_ui_text(418, 554, s21, color=SOF_UI_TEXT_MAIN, size=680)
    dyn_ops += sof_ui_text(418, 520, s22, color=SOF_UI_TEXT_MUTED, size=670)
    dyn_ops += sof_ui_pill_button("$g_sof_ui_act_4", 418, 376, 244, 34, "@Registrar Heredero", size=680)
    dyn_ops += sof_ui_pill_button("$g_sof_ui_act_5", 676, 376, 254, 34, "@Campana de Capitulo", size=680)

    # Vista Victoria / Acto / Crisis (Tab 3)
    vic_ops = [
        (call_script, "script_sof_campaign_get_overview"),
        (str_store_string, s20, "@ACTO {reg0}: {s0}  ({s1})"),
        (call_script, "script_sof_campaign_get_crisis_status"),
        (str_store_string, s21, "@Crisis Final: {s0}"),
        (str_store_string, s22, "@{s1}"),
    ]
    vic_ops += sof_ui_text(418, 606, s20, color=SOF_UI_GOLD, size=740)
    vic_ops += sof_ui_hline(416, 592, 514, color=SOF_UI_BORDER)
    vic_ops += sof_ui_text(418, 554, s21, color=SOF_UI_WARN, size=700)
    vic_ops += sof_ui_text(418, 520, s22, color=SOF_UI_TEXT_MAIN, size=660)
    vic_ops += sof_ui_pill_button("$g_sof_ui_act_6", 418, 376, 244, 34, "@Recalcular Puntajes", size=680)
    vic_ops += sof_ui_pill_button("$g_sof_ui_act_7", 676, 376, 254, 34, "@Reclamar Victoria", text_color=SOF_UI_GOLD, size=680)

    load_ops += [
        (try_begin),
            (this_or_next|eq, "$g_sof_ui_dip_tab", 0),
            (eq, "$g_sof_ui_dip_tab", 2),
    ] + nem_ops + [
        (else_try),
            (eq, "$g_sof_ui_dip_tab", 1),
    ] + dyn_ops + [
        (else_try),
    ] + vic_ops + [
        (end_try),
    ]

    # Tarjeta Inferior (y=84, h=246): 4 Barras de Progreso de las 4 Vias de Victoria
    load_ops += sof_ui_panel(402, 84, 544, 246, bg_color=SOF_UI_BG_CARD, border_color=SOF_UI_BORDER, alpha=0xE8)
    load_ops += [
        (call_script, "script_sof_campaign_get_victory_scores"),
        (assign, ":v_mil", reg0),
        (assign, ":v_eco", reg1),
        (assign, ":v_dip", reg2),
        (assign, ":v_leg", reg3),
        (str_store_string, s30, "@Militar: {reg0}%"),
        (str_store_string, s31, "@Economica: {reg1}%"),
        (str_store_string, s32, "@Diplomatica: {reg2}%"),
        (str_store_string, s33, "@Legado: {reg3}%"),
    ]
    load_ops += sof_ui_text(418, 304, "@PROGRESO HACIA LAS 4 VIAS DE VICTORIA", color=SOF_UI_GOLD, size=720)
    load_ops += sof_ui_hline(416, 290, 514, color=SOF_UI_BORDER)

    load_ops += sof_ui_text(418, 260, s30, color=SOF_UI_TEXT_MAIN, size=660)
    load_ops += sof_ui_bar(556, 264, 372, 10, ":v_mil", fill_color=SOF_UI_NEG)

    load_ops += sof_ui_text(418, 218, s31, color=SOF_UI_TEXT_MAIN, size=660)
    load_ops += sof_ui_bar(556, 222, 372, 10, ":v_eco", fill_color=SOF_UI_POS)

    load_ops += sof_ui_text(418, 176, s32, color=SOF_UI_TEXT_MAIN, size=660)
    load_ops += sof_ui_bar(556, 180, 372, 10, ":v_dip", fill_color=SOF_UI_GOLD)

    load_ops += sof_ui_text(418, 134, s33, color=SOF_UI_TEXT_MAIN, size=660)
    load_ops += sof_ui_bar(556, 138, 372, 10, ":v_leg", fill_color=SOF_UI_WARN)

    load_ops += sof_ui_done_button("$g_sof_ui_btn_done", x=860, y=44)

    event_ops = [
        (store_trigger_param_1, ":obj"),
        (try_begin),
            (eq, ":obj", "$g_sof_ui_btn_done"),
            (presentation_set_duration, 0),
        (else_try),
            (eq, ":obj", "$g_sof_ui_tab_0"),
            (assign, "$g_sof_ui_dip_tab", 0),
            (start_presentation, "prsnt_sof_diplomacy_nemesis"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_tab_1"),
            (assign, "$g_sof_ui_dip_tab", 1),
            (start_presentation, "prsnt_sof_diplomacy_nemesis"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_tab_2"),
            (assign, "$g_sof_ui_dip_tab", 2),
            (start_presentation, "prsnt_sof_diplomacy_nemesis"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_tab_3"),
            (assign, "$g_sof_ui_dip_tab", 3),
            (start_presentation, "prsnt_sof_diplomacy_nemesis"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_sel_0"),
            (assign, "$g_sof_ui_sel_kingdom", "fac_kingdom_1"),
            (start_presentation, "prsnt_sof_diplomacy_nemesis"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_sel_1"),
            (assign, "$g_sof_ui_sel_kingdom", "fac_kingdom_2"),
            (start_presentation, "prsnt_sof_diplomacy_nemesis"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_sel_2"),
            (assign, "$g_sof_ui_sel_kingdom", "fac_kingdom_3"),
            (start_presentation, "prsnt_sof_diplomacy_nemesis"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_sel_3"),
            (assign, "$g_sof_ui_sel_kingdom", "fac_kingdom_4"),
            (start_presentation, "prsnt_sof_diplomacy_nemesis"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_sel_4"),
            (assign, "$g_sof_ui_sel_kingdom", "fac_kingdom_5"),
            (start_presentation, "prsnt_sof_diplomacy_nemesis"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_sel_5"),
            (assign, "$g_sof_ui_sel_kingdom", "fac_kingdom_6"),
            (start_presentation, "prsnt_sof_diplomacy_nemesis"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_0"),
            (call_script, "script_sof_diplomacy_do_propose_hudna", "$g_sof_ui_sel_kingdom", 30),
            (start_presentation, "prsnt_sof_diplomacy_nemesis"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_1"),
            (val_add, "$g_sof_ui_sel_nemesis", 1),
            (try_begin),
                (ge, "$g_sof_ui_sel_nemesis", 8),
                (assign, "$g_sof_ui_sel_nemesis", 0),
            (end_try),
            (start_presentation, "prsnt_sof_diplomacy_nemesis"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_2"),
            (call_script, "script_sof_diplomacy_do_deploy_agent", "$g_sof_ui_sel_kingdom", SOF_AGENT_ROLE_MILITARY),
            (start_presentation, "prsnt_sof_diplomacy_nemesis"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_3"),
            (call_script, "script_sof_diplomacy_do_masyaf_deal", "$g_sof_ui_sel_kingdom", SOF_MASYAF_INTEL),
            (start_presentation, "prsnt_sof_diplomacy_nemesis"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_4"),
            (call_script, "script_sof_diplomacy_do_spawn_heir", "trp_player"),
            (start_presentation, "prsnt_sof_diplomacy_nemesis"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_5"),
            (call_script, "script_sof_diplomacy_do_chapter_vote_campaign", "$g_sof_ui_sel_kingdom", "trp_player"),
            (start_presentation, "prsnt_sof_diplomacy_nemesis"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_6"),
            (call_script, "script_sof_campaign_do_recalculate_scores"),
            (start_presentation, "prsnt_sof_diplomacy_nemesis"),
        (else_try),
            (eq, ":obj", "$g_sof_ui_act_7"),
            (call_script, "script_sof_campaign_get_victory_scores"),
            (call_script, "script_sof_campaign_do_claim_victory", reg4),
            (start_presentation, "prsnt_sof_diplomacy_nemesis"),
        (end_try),
    ]

    return (
        "sof_diplomacy_nemesis",
        0,
        0,
        [
            (ti_on_presentation_load, load_ops),
            (ti_on_presentation_event_state_change, event_ops),
        ],
    )


# ===========================================================================
# 3. PRESENTACIONES EXPORTADAS (`SOF_UI_PRESENTATIONS`)
# ===========================================================================
SOF_UI_PRESENTATIONS = [
    _build_battle_hud_presentation(),
    _build_tactical_wheel_presentation(),
    _build_campaign_hud_presentation(),
    _build_house_court_presentation(),
    _build_economy_bank_presentation(),
    _build_diplomacy_nemesis_presentation(),
]


# ===========================================================================
# 4. TRIGGERS DE MISION PARA `lead_charge` (`SOF_UI_MISSION_TRIGGERS`)
# ===========================================================================
# Tecla U: abre Rueda Radial Tactica (sin colisionar con V/M/N/I).
# Tecla H: alterna HUD tactico compacto en batalla.
SOF_UI_MISSION_TRIGGERS = [
    (0, 0, 0, [
        (key_clicked, key_u),
        (neg|is_presentation_active, "prsnt_sof_tactical_wheel"),
    ], [
        (call_script, "script_sof_ui_init_defaults"),
        (start_presentation, "prsnt_sof_tactical_wheel"),
    ]),

    (0, 0, 0, [
        (key_clicked, key_h),
    ], [
        (try_begin),
            (is_presentation_active, "prsnt_sof_battle_hud"),
            (assign, "$g_sof_ui_battle_hud_on", 0),
        (else_try),
            (assign, "$g_sof_ui_battle_hud_on", 1),
            (start_presentation, "prsnt_sof_battle_hud"),
        (end_try),
    ]),
]


# ===========================================================================
# 5. MENU UNIFICADO DE ACCESO UI (`SOF_UI_MENUS`)
# ===========================================================================
SOF_UI_MENUS = [
    ("sof_ui_hub", 0,
     "Paneles de Mando Unificados de Sands of Faith V2. Elige la pantalla que deseas abrir:",
     "none",
     [
         (call_script, "script_sof_ui_init_defaults"),
     ],
     [
         ("sof_ui_open_campaign", [], "1. Panel de Campana Despejado (Mapa / Suministros / Acto)", [
             (start_presentation, "prsnt_sof_campaign_hud"),
         ]),
         ("sof_ui_open_house", [], "2. Casa, Corte Real y Aldeas (5 pestanas + Consejero)", [
             (start_presentation, "prsnt_sof_house_court"),
         ]),
         ("sof_ui_open_economy", [], "3. Economia y Banca Templaria / Hawala (4 pestanas)", [
             (start_presentation, "prsnt_sof_economy_bank"),
         ]),
         ("sof_ui_open_diplomacy", [], "4. Diplomacia, Dinastia y Tablero de Nemesis (4 pestanas)", [
             (start_presentation, "prsnt_sof_diplomacy_nemesis"),
         ]),
         ("sof_ui_open_wheel", [], "5. Rueda Radial Tactica (Vista previa / Asedio)", [
             (start_presentation, "prsnt_sof_tactical_wheel"),
         ]),
         ("sof_ui_back_camp", [], "Volver al campamento.", [
             (jump_to_menu, "mnu_camp"),
         ]),
     ]),
]


# ===========================================================================
# 6. ATAJOS DIRECTOS EN MAPA DE CAMPANA (`SOF_UI_SIMPLE_TRIGGERS`)
# ===========================================================================
SOF_UI_SIMPLE_TRIGGERS = [
    # Tecla K en el mapa de campana: abrir Panel de Campana V2 directamente
    (0, [
        (map_free),
        (key_clicked, key_k),
        (start_presentation, "prsnt_sof_campaign_hud"),
    ]),
    # Tecla J en el mapa de campana: abrir Hub de UI Táctica y Cortesana DLC
    (0, [
        (map_free),
        (key_clicked, key_j),
        (jump_to_menu, "mnu_sof_dlc_ui_hub"),
    ]),
]
