# -*- coding: utf-8 -*-
"""Módulo de Asedios Avanzados, Guerra Naval y Campamento Vivo (Spec #4).

Contiene la lógica desacoplada de UI para:
  - Asedios avanzados (#51-#60): zapa y minas (scn_sof_pool_siege_breach),
    contraminas y escucha defensiva, asalto nocturno con infiltración al portón,
    contrabatería y despliegue de máquinas (almenas vs. graneros), fuego griego /
    naffatun, bloqueo total contra contrabandistas, capitulaciones y rendición
    honrosa bajo bandera blanca, soborno de poterna, salidas defensivas (sorties)
    y fortificación concéntrica (scn_sof_pool_concentric_citadel, acotada a las
    3 plazas icónicas: Jerusalén, Krak des Chevaliers y Kerak).
  - Guerra naval, costera y anfibia (#61-#67): navegación entre puertos históricos
    y mantenimiento de cascos, combate naval de abordaje (scn_sof_pool_naval_boarding),
    caza de corsarios (pt_sof_pool_corsair_fleet), desembarcos anfibios
    (scn_sof_pool_amphibious_beach), bloqueos portuarios y apoyo naval en asedios
    costeros, flotas auxiliares (pt_sof_pool_aux_fleet) y rescate de náufragos.
  - Campamento vivo (#73-#76): empalizadas modulares, herrería móvil, caza limpia
    y atalayas temporales.

Prohibido tocar src/module_presentations.py. Toda consulta y acción se expone
mediante script_sof_sieges_get_* y script_sof_sieges_do_* (reg0..reg10, s0..s10)
para su conexión en Spec #10.
"""

from header_common import *
from header_operations import *
from header_items import *
from header_parties import *
from header_skills import *
from header_game_menus import *
from header_dialogs import *
from module_constants import *
from sof_constants import *


# ===========================================================================
# SCRIPTS DE ASEDIOS, GUERRA NAVAL Y CAMPAMENTO VIVO (SOF_SIEGES_SCRIPTS)
# ===========================================================================
SOF_SIEGES_SCRIPTS = [

  # -------------------------------------------------------------------------
  # 1. INICIALIZACIÓN DEL MUNDO
  # -------------------------------------------------------------------------

  # script_sof_sieges_do_init_world
  # Inicializa slots de asedio, puertos históricos, flota y campamento vivo.
  ("sof_sieges_do_init_world",
  [
    # Estado naval y de campamento del jugador (p_main_party)
    (party_set_slot, "p_main_party", slot_sof_naval_hull_integrity, 100),
    (party_set_slot, "p_main_party", slot_sof_naval_fire_ships, 0),
    (party_set_slot, "p_main_party", slot_sof_naval_corsair_flag, 0),
    (party_set_slot, "p_main_party", slot_sof_naval_player_ships, 0),
    (party_set_slot, "p_main_party", slot_sof_naval_aux_fleet_party, 0),
    (party_set_slot, "p_main_party", slot_sof_naval_aux_fleet_until, 0),
    (party_set_slot, "p_main_party", slot_sof_naval_corsair_bounties, 0),
    (party_set_slot, "p_main_party", slot_sof_naval_amphib_ready_port, 0),
    (party_set_slot, "p_main_party", slot_sof_siege_camp_palisade_lvl, 0),
    (party_set_slot, "p_main_party", slot_sof_siege_camp_smithy_lvl, 0),
    (party_set_slot, "p_main_party", slot_sof_siege_camp_hunt_cd_day, -1),
    (party_set_slot, "p_main_party", slot_sof_siege_camp_watchtower_cd, 0),
    (party_set_slot, "p_main_party", slot_sof_siege_camp_watch_center, 0),

    # Inicializar todos los centros amurallados (ciudades y castillos)
    (try_for_range, ":center_no", "p_town_1", "p_village_1"),
      (party_set_slot, ":center_no", slot_sof_siege_sap_progress, 0),
      (party_set_slot, ":center_no", slot_sof_siege_countermine_level, 0),
      (party_set_slot, ":center_no", slot_sof_siege_blockade_provisions, 100),
      (party_set_slot, ":center_no", slot_sof_siege_postern_known, 0),
      (party_set_slot, ":center_no", slot_sof_siege_psywar_morale, 75),
      (party_set_slot, ":center_no", slot_sof_siege_engine_target, SOF_SIEGE_TARGET_NONE),
      (party_set_slot, ":center_no", slot_sof_siege_engine_count, 0),
      (party_set_slot, ":center_no", slot_sof_siege_naffatun_stock, 0),
      (party_set_slot, ":center_no", slot_sof_siege_night_infil_ready, 0),
      (party_set_slot, ":center_no", slot_sof_siege_sortie_cd_day, -1),
      (party_set_slot, ":center_no", slot_sof_siege_concentric_phase, 0),
      (party_set_slot, ":center_no", slot_sof_siege_blockade_active, 0),
      (party_set_slot, ":center_no", slot_sof_siege_capitulation_terms, SOF_CAPITULATION_NONE),
      (party_set_slot, ":center_no", slot_sof_naval_blockade_faction, 0),
      (party_set_slot, ":center_no", slot_sof_naval_blockade_party, 0),
      (party_set_slot, ":center_no", slot_sof_naval_wreck_available, 0),
      (party_set_slot, ":center_no", slot_sof_naval_coastal_support, 0),
      (party_set_slot, ":center_no", slot_sof_port_fleet_capacity, SOF_PORT_NONE),
    (end_try),

    # Puertos mayores históricos (#61): Acre, Tiro, Jaffa, Trípoli, San Simeón, Alejandría
    (party_set_slot, "p_town_4", slot_sof_port_fleet_capacity, SOF_PORT_MAJOR),    # Acre
    (party_set_slot, "p_town_7", slot_sof_port_fleet_capacity, SOF_PORT_MAJOR),    # Tyre
    (party_set_slot, "p_town_16", slot_sof_port_fleet_capacity, SOF_PORT_MAJOR),   # Jaffa
    (party_set_slot, "p_town_1", slot_sof_port_fleet_capacity, SOF_PORT_MAJOR),    # Tripoli
    (party_set_slot, "p_castle_4", slot_sof_port_fleet_capacity, SOF_PORT_MAJOR),  # Saint Simeon
    (party_set_slot, "p_town_18", slot_sof_port_fleet_capacity, SOF_PORT_MAJOR),   # Alexandria

    # Puertos menores costeros
    (party_set_slot, "p_town_11", slot_sof_port_fleet_capacity, SOF_PORT_MINOR),   # Laodicea
    (party_set_slot, "p_town_12", slot_sof_port_fleet_capacity, SOF_PORT_MINOR),   # Tortosa
    (party_set_slot, "p_town_15", slot_sof_port_fleet_capacity, SOF_PORT_MINOR),   # Seleucia
    (party_set_slot, "p_town_17", slot_sof_port_fleet_capacity, SOF_PORT_MINOR),   # Tanis
    (party_set_slot, "p_castle_26", slot_sof_port_fleet_capacity, SOF_PORT_MINOR), # Ascalon
    (party_set_slot, "p_castle_27", slot_sof_port_fleet_capacity, SOF_PORT_MINOR), # Sidon
    (party_set_slot, "p_castle_30", slot_sof_port_fleet_capacity, SOF_PORT_MINOR), # Damietta
    (party_set_slot, "p_castle_34", slot_sof_port_fleet_capacity, SOF_PORT_MINOR), # Beirut

    # Fondeaderos costeros
    (party_set_slot, "p_castle_15", slot_sof_port_fleet_capacity, SOF_PORT_ANCHORAGE), # Alexandretta
    (party_set_slot, "p_castle_25", slot_sof_port_fleet_capacity, SOF_PORT_ANCHORAGE), # Gaza
    (party_set_slot, "p_castle_31", slot_sof_port_fleet_capacity, SOF_PORT_ANCHORAGE), # Arsuf
    (party_set_slot, "p_castle_35", slot_sof_port_fleet_capacity, SOF_PORT_ANCHORAGE), # Caesarea
    (party_set_slot, "p_castle_36", slot_sof_port_fleet_capacity, SOF_PORT_ANCHORAGE), # Batroun
  ]),

  # -------------------------------------------------------------------------
  # 2. CONSULTAS API (script_sof_sieges_get_*)
  # -------------------------------------------------------------------------

  # script_sof_sieges_get_siege_status
  # Input: param1 = center_no
  # Output: reg0=sap, reg1=countermine, reg2=provisions, reg3=postern,
  #         reg4=morale, reg5=engine_target, reg6=engine_count, reg7=naffatun,
  #         reg8=concentric_status (0=no, 1=exterior, 2=ciudadela),
  #         reg9=blockade_active, reg10=coastal_support, s0=resumen
  ("sof_sieges_get_siege_status",
  [
    (store_script_param, ":center_no", 1),
    (party_get_slot, reg0, ":center_no", slot_sof_siege_sap_progress),
    (party_get_slot, reg1, ":center_no", slot_sof_siege_countermine_level),
    (party_get_slot, reg2, ":center_no", slot_sof_siege_blockade_provisions),
    (party_get_slot, reg3, ":center_no", slot_sof_siege_postern_known),
    (party_get_slot, reg4, ":center_no", slot_sof_siege_psywar_morale),
    (party_get_slot, reg5, ":center_no", slot_sof_siege_engine_target),
    (party_get_slot, reg6, ":center_no", slot_sof_siege_engine_count),
    (party_get_slot, reg7, ":center_no", slot_sof_siege_naffatun_stock),
    (party_get_slot, reg9, ":center_no", slot_sof_siege_blockade_active),
    (party_get_slot, reg10, ":center_no", slot_sof_naval_coastal_support),

    # Fortificación concéntrica acotada exclusivamente a las 3 plazas icónicas (#60)
    (assign, reg8, 0),
    (try_begin),
      (this_or_next|eq, ":center_no", "p_town_6"),     # Jerusalén
      (this_or_next|eq, ":center_no", "p_castle_11"),  # Krak des Chevaliers
      (eq, ":center_no", "p_castle_23"),               # Kerak
      (party_get_slot, ":conc_phase", ":center_no", slot_sof_siege_concentric_phase),
      (try_begin),
        (ge, ":conc_phase", 1),
        (assign, reg8, 2),
      (else_try),
        (assign, reg8, 1),
      (end_try),
    (end_try),

    (str_store_party_name, s1, ":center_no"),
    (str_store_string, s0, "@{s1}: Zapa {reg0}% | Contramina Nv.{reg1} | Víveres {reg2}% | Moral {reg4}% | Máq. {reg6} | Nafta {reg7}"),
  ]),

  # script_sof_sieges_get_capitulation_odds
  # Input: param1 = center_no, param2 = terms_type (1=honrosa, 2=clemente, 3=estricta)
  # Output: reg0=probabilidad(0..100), reg1=prosperidad, reg2=guarnicion, s0=resumen
  ("sof_sieges_get_capitulation_odds",
  [
    (store_script_param, ":center_no", 1),
    (store_script_param, ":terms", 2),
    (party_get_slot, ":prov", ":center_no", slot_sof_siege_blockade_provisions),
    (party_get_slot, ":morale", ":center_no", slot_sof_siege_psywar_morale),
    (party_get_slot, ":sap", ":center_no", slot_sof_siege_sap_progress),
    (party_get_slot, ":naval_sup", ":center_no", slot_sof_naval_coastal_support),
    (party_get_slot, reg1, ":center_no", 50), # prosperidad base del centro
    (party_get_num_companions, reg2, ":center_no"),
    (party_get_num_companions, ":player_size", "p_main_party"),

    # Base: hambre + baja moral
    (store_sub, ":hunger_factor", 100, ":prov"),
    (val_div, ":hunger_factor", 2),
    (store_sub, ":morale_factor", 100, ":morale"),
    (val_div, ":morale_factor", 2),
    (store_add, ":odds", ":hunger_factor", ":morale_factor"),

    # Superioridad numérica
    (try_begin),
      (gt, ":player_size", reg2),
      (val_add, ":odds", 12),
    (else_try),
      (store_mul, ":twice_player", ":player_size", 2),
      (lt, ":twice_player", reg2),
      (val_sub, ":odds", 20),
    (end_try),

    # Presión por brecha abierta o apoyo naval
    (try_begin),
      (ge, ":sap", 100),
      (val_add, ":odds", 15),
    (end_try),
    (try_begin),
      (eq, ":naval_sup", 1),
      (val_add, ":odds", 10),
    (end_try),

    # Palabra / honor del jugador y términos ofrecidos
    (try_begin),
      (ge, "$player_honor", 10),
      (val_add, ":odds", 10),
    (else_try),
      (lt, "$player_honor", -5),
      (val_sub, ":odds", 15),
    (end_try),

    (try_begin),
      (eq, ":terms", SOF_CAPITULATION_HONORABLE),
      (val_add, ":odds", 22),
      (str_store_string, s1, "@Rendición honrosa (paso seguro con armas y respeto a civiles)"),
    (else_try),
      (eq, ":terms", SOF_CAPITULATION_LENIENT),
      (val_add, ":odds", 10),
      (str_store_string, s1, "@Capitulación clemente (respeto a civiles y rescate reducido)"),
    (else_try),
      (val_sub, ":odds", 15),
      (str_store_string, s1, "@Rendición estricta (entrega de armas sin garantías)"),
    (end_try),

    (val_clamp, ":odds", 0, 100),
    (assign, reg0, ":odds"),
    (str_store_string, s0, "@{s1} — Probabilidad estimada: {reg0}%"),
  ]),

  # script_sof_sieges_get_port_info
  # Input: param1 = center_no
  # Output: reg0=port_capacity(0..3), reg1=blockade_faction, reg2=wreck_available,
  #         reg3=coastal_support, reg4=travel_fee, s0=resumen
  ("sof_sieges_get_port_info",
  [
    (store_script_param, ":center_no", 1),
    (party_get_slot, reg0, ":center_no", slot_sof_port_fleet_capacity),
    (party_get_slot, reg1, ":center_no", slot_sof_naval_blockade_faction),
    (party_get_slot, reg2, ":center_no", slot_sof_naval_wreck_available),
    (party_get_slot, reg3, ":center_no", slot_sof_naval_coastal_support),
    (party_get_slot, ":ships", "p_main_party", slot_sof_naval_player_ships),
    (try_begin),
      (ge, ":ships", 1),
      (assign, reg4, 150),
    (else_try),
      (assign, reg4, 450),
    (end_try),
    (str_store_party_name, s1, ":center_no"),
    (try_begin),
      (eq, reg0, SOF_PORT_MAJOR),
      (str_store_string, s2, "@Puerto Mayor Histórico"),
    (else_try),
      (eq, reg0, SOF_PORT_MINOR),
      (str_store_string, s2, "@Puerto Menor"),
    (else_try),
      (eq, reg0, SOF_PORT_ANCHORAGE),
      (str_store_string, s2, "@Fondeadero Costero"),
    (else_try),
      (str_store_string, s2, "@Sin salida al mar"),
    (end_try),
    (str_store_string, s0, "@{s1} ({s2}) | Tarifa travesía: {reg4}d | Pecios: {reg2}"),
  ]),

  # script_sof_sieges_get_naval_status
  # Output: reg0=player_ships, reg1=hull_integrity, reg2=corsair_flag,
  #         reg3=aux_fleet_active, reg4=aux_days_left, reg5=corsair_bounties,
  #         reg6=amphib_ready_port, s0=resumen
  ("sof_sieges_get_naval_status",
  [
    (party_get_slot, reg0, "p_main_party", slot_sof_naval_player_ships),
    (party_get_slot, reg1, "p_main_party", slot_sof_naval_hull_integrity),
    (party_get_slot, reg2, "p_main_party", slot_sof_naval_corsair_flag),
    (party_get_slot, ":aux_party", "p_main_party", slot_sof_naval_aux_fleet_party),
    (party_get_slot, ":aux_until", "p_main_party", slot_sof_naval_aux_fleet_until),
    (party_get_slot, reg5, "p_main_party", slot_sof_naval_corsair_bounties),
    (party_get_slot, reg6, "p_main_party", slot_sof_naval_amphib_ready_port),
    (store_current_day, ":today"),
    (assign, reg3, 0),
    (assign, reg4, 0),
    (try_begin),
      (gt, ":aux_party", 0),
      (party_is_active, ":aux_party"),
      (gt, ":aux_until", ":today"),
      (assign, reg3, 1),
      (store_sub, reg4, ":aux_until", ":today"),
    (end_try),
    (str_store_string, s0, "@Naves: {reg0}/5 | Casco: {reg1}% | Patente Corso: {reg2} | Flota Aux.: {reg3} ({reg4}d) | Corsarios: {reg5}"),
  ]),

  # script_sof_sieges_get_camp_status
  # Output: reg0=palisade_lvl, reg1=smithy_lvl, reg2=hunt_ready,
  #         reg3=watchtower_days_left, reg4=watch_center, s0=resumen
  ("sof_sieges_get_camp_status",
  [
    (party_get_slot, reg0, "p_main_party", slot_sof_siege_camp_palisade_lvl),
    (party_get_slot, reg1, "p_main_party", slot_sof_siege_camp_smithy_lvl),
    (party_get_slot, ":hunt_cd", "p_main_party", slot_sof_siege_camp_hunt_cd_day),
    (party_get_slot, ":watch_until", "p_main_party", slot_sof_siege_camp_watchtower_cd),
    (party_get_slot, reg4, "p_main_party", slot_sof_siege_camp_watch_center),
    (store_current_day, ":today"),
    (try_begin),
      (gt, ":today", ":hunt_cd"),
      (assign, reg2, 1),
    (else_try),
      (assign, reg2, 0),
    (end_try),
    (try_begin),
      (gt, ":watch_until", ":today"),
      (store_sub, reg3, ":watch_until", ":today"),
    (else_try),
      (assign, reg3, 0),
    (end_try),
    (str_store_string, s0, "@Empalizada Nv.{reg0}/3 | Herrería Nv.{reg1}/2 | Caza lista: {reg2} | Atalaya: {reg3}d"),
  ]),

  # -------------------------------------------------------------------------
  # 3. ACCIONES DE ASEDIOS AVANZADOS (#51-#60)
  # -------------------------------------------------------------------------

  # script_sof_sieges_do_siege_sap (#51)
  # Input: param1 = center_no, param2 = action (0=cavar zapa, 1=asalto por brecha)
  # Output: reg0=exito(1/0), reg1=sap_progress, s0=mensaje
  ("sof_sieges_do_siege_sap",
  [
    (store_script_param, ":center_no", 1),
    (store_script_param, ":action", 2),
    (assign, reg0, 0),
    (party_get_slot, ":sap", ":center_no", slot_sof_siege_sap_progress),

    (try_begin),
      (eq, ":action", 0),
      (store_troop_gold, ":gold", "trp_player"),
      (try_begin),
        (ge, ":sap", 100),
        (str_store_string, s0, "@La galería de zapa ya ha abierto una brecha en la muralla."),
      (else_try),
        (lt, ":gold", 400),
        (str_store_string, s0, "@Necesitas 400 denares para contratar zapadores y entibar la galería."),
      (else_try),
        (troop_remove_gold, "trp_player", 400),
        (store_skill_level, ":eng", "skl_engineer", "trp_player"),
        (party_get_slot, ":cmine", ":center_no", slot_sof_siege_countermine_level),
        (store_mul, ":eng_bonus", ":eng", 4),
        (store_mul, ":cmine_pen", ":cmine", 8),
        (store_add, ":gain", 25, ":eng_bonus"),
        (val_sub, ":gain", ":cmine_pen"),
        (val_max, ":gain", 8),
        (val_add, ":sap", ":gain"),
        (val_min, ":sap", 100),
        (party_set_slot, ":center_no", slot_sof_siege_sap_progress, ":sap"),
        (assign, reg0, 1),
        (assign, reg1, ":sap"),
        (try_begin),
          (ge, ":sap", 100),
          (party_get_slot, ":morale", ":center_no", slot_sof_siege_psywar_morale),
          (val_sub, ":morale", 15),
          (val_max, ":morale", 0),
          (party_set_slot, ":center_no", slot_sof_siege_psywar_morale, ":morale"),
          (str_store_string, s0, "@¡La mina ha colapsado la torre! Brecha abierta (100%). Moral defensora hundida."),
        (else_try),
          (str_store_string, s0, "@Los zapadores avanzan bajo los cimientos. Progreso de zapa: {reg1}%."),
        (end_try),
      (end_try),
    (else_try),
      # action == 1: preparar / lanzar asalto por la brecha (scn_sof_pool_siege_breach)
      (try_begin),
        (lt, ":sap", 100),
        (str_store_string, s0, "@La zapa aún no ha abierto brecha (requiere 100%)."),
      (else_try),
        (assign, reg0, 1),
        (assign, reg1, ":sap"),
        (party_get_slot, ":morale", ":center_no", slot_sof_siege_psywar_morale),
        (val_sub, ":morale", 10),
        (val_max, ":morale", 0),
        (party_set_slot, ":center_no", slot_sof_siege_psywar_morale, ":morale"),
        (str_store_string, s0, "@Asalto por la brecha lanzado sobre la muralla derruida."),
        (set_jump_mission, "mt_castle_attack_walls_ladder"),
        (jump_to_scene, "scn_sof_pool_siege_breach"),
        (change_screen_mission),
      (end_try),
    (end_try),
    (assign, reg1, ":sap"),
    (display_message, s0),
  ]),

  # script_sof_sieges_do_siege_countermine (#52)
  # Input: param1 = center_no, param2 = action (0=elevar escucha, 1=colapsar túnel enemigo)
  # Output: reg0=exito(1/0), reg1=countermine_level, reg2=sap_restante, s0=mensaje
  ("sof_sieges_do_siege_countermine",
  [
    (store_script_param, ":center_no", 1),
    (store_script_param, ":action", 2),
    (assign, reg0, 0),
    (party_get_slot, ":cmine", ":center_no", slot_sof_siege_countermine_level),
    (party_get_slot, ":sap", ":center_no", slot_sof_siege_sap_progress),

    (try_begin),
      (eq, ":action", 0),
      (store_troop_gold, ":gold", "trp_player"),
      (try_begin),
        (ge, ":cmine", 3),
        (str_store_string, s0, "@Las galerías de escucha y contramina ya están al nivel máximo (3)."),
      (else_try),
        (lt, ":gold", 300),
        (str_store_string, s0, "@Necesitas 300 denares para desplegar cuadrillas de escucha subterránea."),
      (else_try),
        (troop_remove_gold, "trp_player", 300),
        (val_add, ":cmine", 1),
        (party_set_slot, ":center_no", slot_sof_siege_countermine_level, ":cmine"),
        (assign, reg0, 1),
        (assign, reg1, ":cmine"),
        (str_store_string, s0, "@Contraminas reforzadas a nivel {reg1}/3. Zapa enemiga ralentizada."),
      (end_try),
    (else_try),
      # Incursión subterránea defensiva para hundir túnel sitiador
      (try_begin),
        (le, ":sap", 0),
        (str_store_string, s0, "@Los escuchas no detectan túneles de zapa activos bajo la muralla."),
      (else_try),
        (store_mul, ":bonus", ":cmine", 10),
        (store_add, ":drop", 45, ":bonus"),
        (val_sub, ":sap", ":drop"),
        (val_max, ":sap", 0),
        (party_set_slot, ":center_no", slot_sof_siege_sap_progress, ":sap"),
        (party_get_slot, ":morale", ":center_no", slot_sof_siege_psywar_morale),
        (val_add, ":morale", 10),
        (val_min, ":morale", 100),
        (party_set_slot, ":center_no", slot_sof_siege_psywar_morale, ":morale"),
        (assign, reg0, 1),
        (assign, reg2, ":sap"),
        (str_store_string, s0, "@¡Incursión subterránea exitosa! Túnel enemigo hundido (zapa reducida a {reg2}%)."),
      (end_try),
    (end_try),
    (assign, reg1, ":cmine"),
    (assign, reg2, ":sap"),
    (display_message, s0),
  ]),

  # script_sof_sieges_do_siege_night_infiltration (#53)
  # Input: param1 = center_no, param2 = execute_now (0=preparar, 1=infiltrar portón)
  # Output: reg0=exito(1/0), reg1=ready_flag, s0=mensaje
  ("sof_sieges_do_siege_night_infiltration",
  [
    (store_script_param, ":center_no", 1),
    (store_script_param, ":exec", 2),
    (assign, reg0, 0),
    (party_get_slot, ":ready", ":center_no", slot_sof_siege_night_infil_ready),

    (try_begin),
      (eq, ":exec", 0),
      (store_troop_gold, ":gold", "trp_player"),
      (try_begin),
        (eq, ":ready", 1),
        (str_store_string, s0, "@El destacamento nocturno ya está equipado con garfios y listo para el anochecer."),
      (else_try),
        (lt, ":gold", 350),
        (str_store_string, s0, "@Necesitas 350 denares para preparar escalas silenciosas y equipo nocturno."),
      (else_try),
        (troop_remove_gold, "trp_player", 350),
        (party_set_slot, ":center_no", slot_sof_siege_night_infil_ready, 1),
        (assign, ":ready", 1),
        (assign, reg0, 1),
        (str_store_string, s0, "@Destacamento de infiltración nocturna listo. Ejecútalo al caer la noche."),
      (end_try),
    (else_try),
      (try_begin),
        (eq, ":ready", 0),
        (str_store_string, s0, "@Debes preparar primero el destacamento de infiltración nocturna."),
      (else_try),
        (neg|is_currently_night),
        (str_store_string, s0, "@La infiltración al portón solo puede lanzarse al amparo de la noche."),
      (else_try),
        (party_set_slot, ":center_no", slot_sof_siege_night_infil_ready, 0),
        (assign, ":ready", 0),
        (party_get_slot, ":morale", ":center_no", slot_sof_siege_psywar_morale),
        (val_sub, ":morale", 18),
        (val_max, ":morale", 0),
        (party_set_slot, ":center_no", slot_sof_siege_psywar_morale, ":morale"),
        (party_get_num_companions, ":garr", ":center_no"),
        (try_begin),
          (gt, ":garr", 10),
          (call_script, "script_inflict_casualties_to_party", ":center_no", 8),
        (end_try),
        (assign, reg0, 1),
        (str_store_string, s0, "@¡Portón tomado en silencio! La guardia nocturna cae y la moral defensora se desploma (-18)."),
      (end_try),
    (end_try),
    (assign, reg1, ":ready"),
    (display_message, s0),
  ]),

  # script_sof_sieges_do_siege_engines (#54)
  # Input: param1 = center_no, param2 = action (0=construir máquina, 1=almenas, 2=graneros)
  # Output: reg0=exito(1/0), reg1=engine_count, reg2=engine_target, s0=mensaje
  ("sof_sieges_do_siege_engines",
  [
    (store_script_param, ":center_no", 1),
    (store_script_param, ":action", 2),
    (assign, reg0, 0),
    (party_get_slot, ":cnt", ":center_no", slot_sof_siege_engine_count),
    (party_get_slot, ":tgt", ":center_no", slot_sof_siege_engine_target),

    (try_begin),
      (eq, ":action", 0),
      (store_troop_gold, ":gold", "trp_player"),
      (try_begin),
        (ge, ":cnt", 4),
        (str_store_string, s0, "@Ya tienes el máximo de 4 máquinas de asedio desplegadas en batería."),
      (else_try),
        (lt, ":gold", 500),
        (str_store_string, s0, "@Necesitas 500 denares para ensamblar un mangonel/fundíbulo."),
      (else_try),
        (troop_remove_gold, "trp_player", 500),
        (val_add, ":cnt", 1),
        (party_set_slot, ":center_no", slot_sof_siege_engine_count, ":cnt"),
        (try_begin),
          (eq, ":tgt", SOF_SIEGE_TARGET_NONE),
          (assign, ":tgt", SOF_SIEGE_TARGET_WALLS),
          (party_set_slot, ":center_no", slot_sof_siege_engine_target, ":tgt"),
        (end_try),
        (assign, reg0, 1),
        (assign, reg1, ":cnt"),
        (str_store_string, s0, "@Máquina de asedio desplegada ({reg1}/4 en batería)."),
      (end_try),
    (else_try),
      (eq, ":action", 1),
      (party_set_slot, ":center_no", slot_sof_siege_engine_target, SOF_SIEGE_TARGET_WALLS),
      (assign, ":tgt", SOF_SIEGE_TARGET_WALLS),
      (assign, reg0, 1),
      (str_store_string, s0, "@Contrabatería fijada sobre ALMENAS: diezmará tiradores y parapetos cada 6h."),
    (else_try),
      (eq, ":action", 2),
      (party_set_slot, ":center_no", slot_sof_siege_engine_target, SOF_SIEGE_TARGET_GRANARIES),
      (assign, ":tgt", SOF_SIEGE_TARGET_GRANARIES),
      (assign, reg0, 1),
      (str_store_string, s0, "@Contrabatería fijada sobre GRANEROS: destruirá víveres y acelerará la rendición cada 6h."),
    (end_try),
    (assign, reg1, ":cnt"),
    (assign, reg2, ":tgt"),
    (display_message, s0),
  ]),

  # script_sof_sieges_do_siege_naffatun (#55)
  # Input: param1 = center_no, param2 = action (0=adquirir cargas, 1=lanzar fuego griego)
  # Output: reg0=exito(1/0), reg1=stock_restante, reg2=accidente(0/1), s0=mensaje
  ("sof_sieges_do_siege_naffatun",
  [
    (store_script_param, ":center_no", 1),
    (store_script_param, ":action", 2),
    (assign, reg0, 0),
    (assign, reg2, 0),
    (party_get_slot, ":stock", ":center_no", slot_sof_siege_naffatun_stock),

    (try_begin),
      (eq, ":action", 0),
      (store_troop_gold, ":gold", "trp_player"),
      (try_begin),
        (ge, ":stock", 6),
        (str_store_string, s0, "@Polvorín de nafta lleno (6/6 cargas)."),
      (else_try),
        (lt, ":gold", 450),
        (str_store_string, s0, "@Necesitas 450 denares para contratar lanzadores naffatun y vasijas de nafta."),
      (else_try),
        (troop_remove_gold, "trp_player", 450),
        (val_add, ":stock", 2),
        (val_min, ":stock", 6),
        (party_set_slot, ":center_no", slot_sof_siege_naffatun_stock, ":stock"),
        (assign, reg0, 1),
        (assign, reg1, ":stock"),
        (str_store_string, s0, "@Cargas de fuego griego / naffatun listas ({reg1}/6)."),
      (end_try),
    (else_try),
      (try_begin),
        (le, ":stock", 0),
        (str_store_string, s0, "@No dispones de cargas de fuego griego / naffatun."),
      (else_try),
        (val_sub, ":stock", 1),
        (party_set_slot, ":center_no", slot_sof_siege_naffatun_stock, ":stock"),
        (party_get_slot, ":morale", ":center_no", slot_sof_siege_psywar_morale),
        (val_sub, ":morale", 12),
        (val_max, ":morale", 0),
        (party_set_slot, ":center_no", slot_sof_siege_psywar_morale, ":morale"),
        (party_get_num_companions, ":garr", ":center_no"),
        (try_begin),
          (gt, ":garr", 8),
          (call_script, "script_inflict_casualties_to_party", ":center_no", 10),
        (end_try),
        # Riesgo de detonación bajo fuego enemigo (15%)
        (store_random_in_range, ":roll", 0, 100),
        (try_begin),
          (lt, ":roll", 15),
          (assign, reg2, 1),
          (party_get_num_companions, ":psize", "p_main_party"),
          (try_begin),
            (gt, ":psize", 5),
            (call_script, "script_inflict_casualties_to_party", "p_main_party", 3),
          (end_try),
          (str_store_string, s0, "@¡Fuego griego lanzado! Arrasó defensas enemigas, pero una vasija detonó cerca de tus hombres."),
        (else_try),
          (str_store_string, s0, "@¡Fuego griego / naffatun desatado! Defensores y parapetos envueltos en llamas (-12 moral)."),
        (end_try),
        (assign, reg0, 1),
      (end_try),
    (end_try),
    (assign, reg1, ":stock"),
    (display_message, s0),
  ]),

  # script_sof_sieges_do_siege_blockade (#56)
  # Input: param1 = center_no, param2 = enable (1=activar, 0=levantar)
  # Output: reg0=exito(1), reg1=blockade_active, s0=mensaje
  ("sof_sieges_do_siege_blockade",
  [
    (store_script_param, ":center_no", 1),
    (store_script_param, ":enable", 2),
    (party_set_slot, ":center_no", slot_sof_siege_blockade_active, ":enable"),
    (assign, reg0, 1),
    (assign, reg1, ":enable"),
    (try_begin),
      (eq, ":enable", 1),
      (str_store_string, s0, "@Bloqueo total desplegado: patrullas nocturnas interceptan contrabandistas y agotan víveres."),
    (else_try),
      (str_store_string, s0, "@Bloqueo total relajado."),
    (end_try),
    (display_message, s0),
  ]),

  # script_sof_sieges_do_siege_capitulation (#18/#57)
  # Input: param1 = center_no, param2 = terms_type (1=honrosa, 2=clemente, 3=estricta)
  # Output: reg0=aceptada(1/0), reg1=probabilidad, s0=mensaje
  ("sof_sieges_do_siege_capitulation",
  [
    (store_script_param, ":center_no", 1),
    (store_script_param, ":terms", 2),
    (party_set_slot, ":center_no", slot_sof_siege_capitulation_terms, ":terms"),
    (call_script, "script_sof_sieges_get_capitulation_odds", ":center_no", ":terms"),
    (assign, ":odds", reg0),
    (assign, ":orig_prosperity", reg1),
    (store_random_in_range, ":roll", 0, 100),
    (assign, reg1, ":odds"),

    (try_begin),
      (this_or_next|ge, ":odds", 75),
      (lt, ":roll", ":odds"),
      # Rendición aceptada: transferir plaza preservando prosperidad intacta
      (store_faction_of_party, ":player_fac", "p_main_party"),
      (try_begin),
        (eq, ":player_fac", "fac_player_faction"),
        (assign, ":player_fac", "fac_player_supporters_faction"),
      (end_try),
      (call_script, "script_give_center_to_faction_aux", ":center_no", ":player_fac"),
      (party_set_slot, ":center_no", 50, ":orig_prosperity"),
      (party_set_slot, ":center_no", 54, -1), # limpiar sitiador base
      (party_set_slot, ":center_no", slot_sof_siege_sap_progress, 0),
      (party_set_slot, ":center_no", slot_sof_siege_blockade_active, 0),
      (party_set_slot, ":center_no", slot_sof_siege_concentric_phase, 0),
      (try_begin),
        (eq, ":terms", SOF_CAPITULATION_HONORABLE),
        (val_add, "$player_honor", 3),
        (str_store_string, s0, "@¡La guarnición capitula bajo bandera blanca! Prosperidad intacta (+3 Honor)."),
      (else_try),
        (eq, ":terms", SOF_CAPITULATION_LENIENT),
        (val_add, "$player_honor", 1),
        (str_store_string, s0, "@¡La plaza se rinde bajo términos clementes! Prosperidad preservada (+1 Honor)."),
      (else_try),
        (val_sub, "$player_honor", 2),
        (str_store_string, s0, "@La guarnición entrega la plaza bajo condiciones estrictas (-2 Honor)."),
      (end_try),
      (assign, reg0, 1),
    (else_try),
      (assign, reg0, 0),
      (str_store_string, s0, "@El comandante rechaza la bandera blanca (probabilidad era {reg1}%). Debilita más la plaza."),
    (end_try),
    (display_message, s0),
  ]),

  # script_sof_sieges_do_siege_postern_bribe (#58)
  # Input: param1 = center_no
  # Output: reg0=exito(1/0), reg1=costo, s0=mensaje
  ("sof_sieges_do_siege_postern_bribe",
  [
    (store_script_param, ":center_no", 1),
    (assign, reg0, 0),
    (party_get_slot, ":known", ":center_no", slot_sof_siege_postern_known),
    (store_skill_level, ":pers", "skl_persuasion", "trp_player"),
    (store_mul, ":disc", ":pers", 40),
    (store_sub, ":cost", 800, ":disc"),
    (val_max, ":cost", 350),
    (assign, reg1, ":cost"),

    (try_begin),
      (eq, ":known", 1),
      (str_store_string, s0, "@Ya tienes un guardia sobornado en la poterna trasera de esta plaza."),
    (else_try),
      (store_troop_gold, ":gold", "trp_player"),
      (lt, ":gold", ":cost"),
      (str_store_string, s0, "@Necesitas {reg1} denares para sobornar al centinela de la poterna."),
    (else_try),
      (troop_remove_gold, "trp_player", ":cost"),
      (party_set_slot, ":center_no", slot_sof_siege_postern_known, 1),
      (party_get_slot, ":morale", ":center_no", slot_sof_siege_psywar_morale),
      (val_sub, ":morale", 15),
      (val_max, ":morale", 0),
      (party_set_slot, ":center_no", slot_sof_siege_psywar_morale, ":morale"),
      (party_get_num_companions, ":garr", ":center_no"),
      (try_begin),
        (gt, ":garr", 10),
        (call_script, "script_inflict_casualties_to_party", ":center_no", 6),
      (end_try),
      (assign, reg0, 1),
      (str_store_string, s0, "@¡Traición sellada! La poterna trasera se abrirá al iniciar el asalto (-15 moral defensora)."),
    (end_try),
    (display_message, s0),
  ]),

  # script_sof_sieges_do_siege_sortie (#59)
  # Input: param1 = center_no
  # Output: reg0=exito(1/0), reg1=maquinas_destruidas, s0=mensaje
  ("sof_sieges_do_siege_sortie",
  [
    (store_script_param, ":center_no", 1),
    (assign, reg0, 0),
    (assign, reg1, 0),
    (store_current_day, ":today"),
    (party_get_slot, ":last_day", ":center_no", slot_sof_siege_sortie_cd_day),

    (try_begin),
      (le, ":today", ":last_day"),
      (str_store_string, s0, "@La guarnición ya ejecutó una salida defensiva hoy. Espera al día siguiente."),
    (else_try),
      (party_set_slot, ":center_no", slot_sof_siege_sortie_cd_day, ":today"),
      (party_get_slot, ":eng", ":center_no", slot_sof_siege_engine_count),
      (try_begin),
        (gt, ":eng", 0),
        (val_sub, ":eng", 1),
        (party_set_slot, ":center_no", slot_sof_siege_engine_count, ":eng"),
        (assign, reg1, 1),
      (end_try),
      (party_get_slot, ":sap", ":center_no", slot_sof_siege_sap_progress),
      (val_sub, ":sap", 20),
      (val_max, ":sap", 0),
      (party_set_slot, ":center_no", slot_sof_siege_sap_progress, ":sap"),
      (party_get_slot, ":morale", ":center_no", slot_sof_siege_psywar_morale),
      (val_add, ":morale", 12),
      (val_min, ":morale", 100),
      (party_set_slot, ":center_no", slot_sof_siege_psywar_morale, ":morale"),
      (assign, reg0, 1),
      (str_store_string, s0, "@¡Salida (sortie) ejecutada! Máquinas quemadas: {reg1}, zapa retrasada y moral +12."),
    (end_try),
    (display_message, s0),
  ]),

  # script_sof_sieges_do_siege_concentric_phase (#60)
  # Acotado estrictamente a las 3 plazas icónicas: Jerusalén (p_town_6),
  # Krak des Chevaliers (p_castle_11) y Kerak (p_castle_23).
  # Input: param1 = center_no, param2 = action (0=activar fase ciudadela, 1=entrar a escena)
  # Output: reg0=exito(1/0), reg1=concentric_phase, s0=mensaje
  ("sof_sieges_do_siege_concentric_phase",
  [
    (store_script_param, ":center_no", 1),
    (store_script_param, ":action", 2),
    (assign, reg0, 0),
    (assign, reg1, 0),

    (try_begin),
      (neq, ":center_no", "p_town_6"),
      (neq, ":center_no", "p_castle_11"),
      (neq, ":center_no", "p_castle_23"),
      (str_store_string, s0, "@Esta plaza no posee fortificación concéntrica de ciudadela interior."),
    (else_try),
      (party_set_slot, ":center_no", slot_sof_siege_concentric_phase, 1),
      (assign, reg0, 1),
      (assign, reg1, 1),
      (try_begin),
        (eq, ":action", 0),
        (str_store_string, s0, "@Muralla exterior superada: la defensa se repliega a la Ciudadela Concéntrica interior."),
      (else_try),
        (str_store_string, s0, "@Iniciando combate decisivo en la Ciudadela Concéntrica interior."),
        (set_jump_mission, "mt_besiege_inner_battle_castle"),
        (jump_to_scene, "scn_sof_pool_concentric_citadel"),
        (change_screen_mission),
      (end_try),
    (end_try),
    (display_message, s0),
  ]),

  # -------------------------------------------------------------------------
  # 4. ACCIONES NAVALES, COSTERAS Y ANFIBIAS (#61-#67)
  # -------------------------------------------------------------------------

  # script_sof_sieges_do_port_travel (#61)
  # Input: param1 = from_port, param2 = dest_port
  # Output: reg0=exito(1/0), reg1=hull_integrity, s0=mensaje
  ("sof_sieges_do_port_travel",
  [
    (store_script_param, ":from_port", 1),
    (store_script_param, ":dest_port", 2),
    (assign, reg0, 0),
    (party_get_slot, ":cap_from", ":from_port", slot_sof_port_fleet_capacity),
    (party_get_slot, ":cap_dest", ":dest_port", slot_sof_port_fleet_capacity),
    (party_get_slot, ":ships", "p_main_party", slot_sof_naval_player_ships),
    (party_get_slot, ":hull", "p_main_party", slot_sof_naval_hull_integrity),

    (try_begin),
      (this_or_next|le, ":cap_from", 0),
      (le, ":cap_dest", 0),
      (str_store_string, s0, "@Ambos destinos deben ser puertos habilitados para la navegación."),
    (else_try),
      (eq, ":from_port", ":dest_port"),
      (str_store_string, s0, "@Ya te encuentras fondeado en este puerto."),
    (else_try),
      (ge, ":ships", 1),
      (lt, ":hull", 20),
      (str_store_string, s0, "@Tu casco está demasiado dañado ({reg1}%). Repara en el astillero antes de zarpar."),
    (else_try),
      (try_begin),
        (ge, ":ships", 1),
        (assign, ":fee", 150),
      (else_try),
        (assign, ":fee", 450),
      (end_try),
      (store_troop_gold, ":gold", "trp_player"),
      (assign, reg2, ":fee"),
      (try_begin),
        (lt, ":gold", ":fee"),
        (str_store_string, s0, "@Necesitas {reg2} denares para fletar o aprovisionar la travesía."),
      (else_try),
        (troop_remove_gold, "trp_player", ":fee"),
        (try_begin),
          (ge, ":ships", 1),
          (val_sub, ":hull", 8),
          (val_max, ":hull", 10),
          (party_set_slot, "p_main_party", slot_sof_naval_hull_integrity, ":hull"),
        (end_try),
        (party_relocate_near_party, "p_main_party", ":dest_port", 2),
        (assign, reg0, 1),
        (str_store_party_name, s1, ":dest_port"),
        (str_store_string, s0, "@Travesía completada con éxito hasta el puerto de {s1}."),
      (end_try),
    (end_try),
    (assign, reg1, ":hull"),
    (display_message, s0),
  ]),

  # script_sof_sieges_do_naval_maintenance (#61)
  # Input: param1 = action (0=reparar casco, 1=comprar nave)
  # Output: reg0=exito(1/0), reg1=ships, reg2=hull_integrity, s0=mensaje
  ("sof_sieges_do_naval_maintenance",
  [
    (store_script_param, ":action", 1),
    (assign, reg0, 0),
    (party_get_slot, ":ships", "p_main_party", slot_sof_naval_player_ships),
    (party_get_slot, ":hull", "p_main_party", slot_sof_naval_hull_integrity),
    (store_troop_gold, ":gold", "trp_player"),

    (try_begin),
      (eq, ":action", 0),
      (try_begin),
        (ge, ":hull", 100),
        (str_store_string, s0, "@Los cascos de tu flotilla están en perfecto estado (100%)."),
      (else_try),
        (store_sub, ":dmg", 100, ":hull"),
        (store_mul, ":cost", ":dmg", 6),
        (assign, reg3, ":cost"),
        (try_begin),
          (lt, ":gold", ":cost"),
          (str_store_string, s0, "@Necesitas {reg3} denares para calafatear y reparar los cascos."),
        (else_try),
          (troop_remove_gold, "trp_player", ":cost"),
          (assign, ":hull", 100),
          (party_set_slot, "p_main_party", slot_sof_naval_hull_integrity, 100),
          (assign, reg0, 1),
          (str_store_string, s0, "@Cascos reparados y calafateados al 100% ({reg3}d)."),
        (end_try),
      (end_try),
    (else_try),
      (try_begin),
        (ge, ":ships", 5),
        (str_store_string, s0, "@Ya comandas la flotilla máxima de 5 naves propias."),
      (else_try),
        (lt, ":gold", 1800),
        (str_store_string, s0, "@Necesitas 1800 denares para adquirir una galera/nave de transporte."),
      (else_try),
        (troop_remove_gold, "trp_player", 1800),
        (val_add, ":ships", 1),
        (party_set_slot, "p_main_party", slot_sof_naval_player_ships, ":ships"),
        (party_set_slot, "p_main_party", slot_sof_naval_hull_integrity, 100),
        (assign, ":hull", 100),
        (assign, reg0, 1),
        (assign, reg1, ":ships"),
        (str_store_string, s0, "@Nave incorporada a tu flotilla ({reg1}/5)."),
      (end_try),
    (end_try),
    (assign, reg1, ":ships"),
    (assign, reg2, ":hull"),
    (display_message, s0),
  ]),

  # script_sof_sieges_do_hire_aux_fleet (#66)
  # Input: param1 = port_no, param2 = origin (1=Génova, 2=Venecia, 3=Pisa, 4=Egipto)
  # Output: reg0=exito(1/0), reg1=aux_party_id, s0=mensaje
  ("sof_sieges_do_hire_aux_fleet",
  [
    (store_script_param, ":port_no", 1),
    (store_script_param, ":origin", 2),
    (assign, reg0, 0),
    (assign, reg1, 0),
    (store_troop_gold, ":gold", "trp_player"),

    (try_begin),
      (lt, ":gold", 1200),
      (str_store_string, s0, "@Necesitas 1200 denares para contratar una flota auxiliar por 14 días."),
    (else_try),
      # Limpiar flota auxiliar previa de forma segura (p_main_party == 0 protegido)
      (party_get_slot, ":old_party", "p_main_party", slot_sof_naval_aux_fleet_party),
      (try_begin),
        (gt, ":old_party", 0),
        (party_is_active, ":old_party"),
        (remove_party, ":old_party"),
      (end_try),

      (troop_remove_gold, "trp_player", 1200),
      (set_spawn_radius, 3),
      (spawn_around_party, ":port_no", "pt_sof_pool_aux_fleet"),
      (assign, ":fleet_id", reg0),
      (try_begin),
        (gt, ":fleet_id", 0),
        (party_is_active, ":fleet_id"),
        (store_faction_of_party, ":pfac", "p_main_party"),
        (party_set_faction, ":fleet_id", ":pfac"),
        (party_add_members, ":fleet_id", "trp_mercenary_swordsman", 18),
        (party_add_members, ":fleet_id", "trp_mercenary_crossbowman", 14),
        (party_set_ai_behavior, ":fleet_id", ai_bhvr_escort_party),
        (party_set_ai_object, ":fleet_id", "p_main_party"),
        (try_begin),
          (eq, ":origin", SOF_AUX_FLEET_GENOA),
          (party_set_name, ":fleet_id", "@Escuadra Auxiliar Genovesa"),
        (else_try),
          (eq, ":origin", SOF_AUX_FLEET_VENICE),
          (party_set_name, ":fleet_id", "@Escuadra Auxiliar Veneciana"),
        (else_try),
          (eq, ":origin", SOF_AUX_FLEET_PISA),
          (party_set_name, ":fleet_id", "@Escuadra Auxiliar Pisana"),
        (else_try),
          (party_set_name, ":fleet_id", "@Escuadra Auxiliar Alejandrina"),
        (end_try),
        (store_current_day, ":today"),
        (store_add, ":until", ":today", 14),
        (party_set_slot, "p_main_party", slot_sof_naval_aux_fleet_party, ":fleet_id"),
        (party_set_slot, "p_main_party", slot_sof_naval_aux_fleet_until, ":until"),
        (assign, reg0, 1),
        (assign, reg1, ":fleet_id"),
        (str_store_string, s0, "@Flota auxiliar contratada por 14 días para escolta, bloqueo o desembarco."),
      (end_try),
    (end_try),
    (display_message, s0),
  ]),

  # script_sof_sieges_do_corsair_action (#62/#63)
  # Input: param1 = port_no, param2 = action (0=patente corso, 1=caza/abordaje, 2=cobrar primas)
  # Output: reg0=exito(1/0), reg1=valor_relevante, s0=mensaje
  ("sof_sieges_do_corsair_action",
  [
    (store_script_param, ":port_no", 1),
    (store_script_param, ":action", 2),
    (assign, reg0, 0),
    (assign, reg1, 0),

    (try_begin),
      (eq, ":action", 0),
      (store_troop_gold, ":gold", "trp_player"),
      (try_begin),
        (party_slot_eq, "p_main_party", slot_sof_naval_corsair_flag, 1),
        (str_store_string, s0, "@Ya portas una Patente de Corso vigente."),
      (else_try),
        (lt, ":gold", 300),
        (str_store_string, s0, "@Necesitas 300 denares de fianza portuaria para la Patente de Corso."),
      (else_try),
        (troop_remove_gold, "trp_player", 300),
        (party_set_slot, "p_main_party", slot_sof_naval_corsair_flag, 1),
        (assign, reg0, 1),
        (assign, reg1, 1),
        (str_store_string, s0, "@Patente de Corso concedida: cobrarás recompensas por corsarios abatidos."),
      (end_try),
    (else_try),
      (eq, ":action", 1),
      # Generar flotilla corsaria (pt_sof_pool_corsair_fleet) y entrar a abordaje (scn_sof_pool_naval_boarding)
      (set_spawn_radius, 4),
      (spawn_around_party, ":port_no", "pt_sof_pool_corsair_fleet"),
      (assign, ":corsair_id", reg0),
      (try_begin),
        (gt, ":corsair_id", 0),
        (party_is_active, ":corsair_id"),
        (party_add_members, ":corsair_id", "trp_sea_raider_leader", 1),
        (party_add_members, ":corsair_id", "trp_sea_raider", 18),
        (party_set_name, ":corsair_id", "@Flotilla Corsaria Levantina"),
        (party_get_slot, ":bounties", "p_main_party", slot_sof_naval_corsair_bounties),
        (val_add, ":bounties", 1),
        (party_set_slot, "p_main_party", slot_sof_naval_corsair_bounties, ":bounties"),
        (assign, reg0, 1),
        (assign, reg1, ":corsair_id"),
        (str_store_string, s0, "@¡Flotilla corsaria avistada! Pasarelas listas para abordaje naval."),
        (set_jump_mission, "mt_lead_charge"),
        (jump_to_scene, "scn_sof_pool_naval_boarding"),
        (change_screen_mission),
      (end_try),
    (else_try),
      # action == 2: cobrar primas portuarias por corsarios abatidos
      (party_get_slot, ":bounties", "p_main_party", slot_sof_naval_corsair_bounties),
      (try_begin),
        (le, ":bounties", 0),
        (str_store_string, s0, "@No tienes presas corsarias pendientes de cobro en la capitanía."),
      (else_try),
        (party_get_slot, ":has_patent", "p_main_party", slot_sof_naval_corsair_flag),
        (try_begin),
          (eq, ":has_patent", 1),
          (store_mul, ":payout", ":bounties", 650),
        (else_try),
          (store_mul, ":payout", ":bounties", 350),
        (end_try),
        (troop_add_gold, "trp_player", ":payout"),
        (party_set_slot, "p_main_party", slot_sof_naval_corsair_bounties, 0),
        (assign, reg0, 1),
        (assign, reg1, ":payout"),
        (str_store_string, s0, "@La capitanía del puerto te abona {reg1} denares por tus presas corsarias."),
      (end_try),
    (end_try),
    (display_message, s0),
  ]),

  # script_sof_sieges_do_naval_blockade (#65)
  # Input: param1 = port_no, param2 = enable (1=bloquear + apoyo naval, 0=levantar)
  # Output: reg0=exito(1/0), reg1=coastal_support, s0=mensaje
  ("sof_sieges_do_naval_blockade",
  [
    (store_script_param, ":port_no", 1),
    (store_script_param, ":enable", 2),
    (assign, reg0, 0),
    (party_get_slot, ":cap", ":port_no", slot_sof_port_fleet_capacity),
    (party_get_slot, ":ships", "p_main_party", slot_sof_naval_player_ships),
    (party_get_slot, ":aux_p", "p_main_party", slot_sof_naval_aux_fleet_party),

    (try_begin),
      (le, ":cap", 0),
      (str_store_string, s0, "@Esta plaza no es costera; no se puede establecer bloqueo marítimo."),
    (else_try),
      (eq, ":enable", 1),
      (assign, ":has_fleet", 0),
      (try_begin),
        (ge, ":ships", 1),
        (assign, ":has_fleet", 1),
      (else_try),
        (gt, ":aux_p", 0),
        (party_is_active, ":aux_p"),
        (assign, ":has_fleet", 1),
      (end_try),
      (try_begin),
        (eq, ":has_fleet", 0),
        (str_store_string, s0, "@Necesitas al menos 1 nave propia o una flota auxiliar para bloquear el puerto."),
      (else_try),
        (store_faction_of_party, ":pfac", "p_main_party"),
        (party_set_slot, ":port_no", slot_sof_naval_blockade_faction, ":pfac"),
        (party_set_slot, ":port_no", slot_sof_naval_coastal_support, 1),
        (party_get_slot, ":prov", ":port_no", slot_sof_siege_blockade_provisions),
        (val_sub, ":prov", 15),
        (val_max, ":prov", 0),
        (party_set_slot, ":port_no", slot_sof_siege_blockade_provisions, ":prov"),
        (assign, reg0, 1),
        (assign, reg1, 1),
        (str_store_string, s0, "@Bloqueo marítimo y apoyo naval establecidos: suministros portuarios cortados."),
      (end_try),
    (else_try),
      (party_set_slot, ":port_no", slot_sof_naval_blockade_faction, 0),
      (party_set_slot, ":port_no", slot_sof_naval_coastal_support, 0),
      (assign, reg0, 1),
      (assign, reg1, 0),
      (str_store_string, s0, "@Bloqueo marítimo levantado."),
    (end_try),
    (display_message, s0),
  ]),

  # script_sof_sieges_do_amphibious_landing (#64)
  # Input: param1 = target_port
  # Output: reg0=exito(1/0), reg1=target_port, s0=mensaje
  ("sof_sieges_do_amphibious_landing",
  [
    (store_script_param, ":target_port", 1),
    (assign, reg0, 0),
    (assign, reg1, ":target_port"),
    (party_get_slot, ":cap", ":target_port", slot_sof_port_fleet_capacity),
    (party_get_slot, ":ships", "p_main_party", slot_sof_naval_player_ships),
    (party_get_slot, ":aux_p", "p_main_party", slot_sof_naval_aux_fleet_party),

    (assign, ":has_fleet", 0),
    (try_begin),
      (ge, ":ships", 1),
      (assign, ":has_fleet", 1),
    (else_try),
      (gt, ":aux_p", 0),
      (party_is_active, ":aux_p"),
      (assign, ":has_fleet", 1),
    (end_try),

    (try_begin),
      (le, ":cap", 0),
      (str_store_string, s0, "@El objetivo no tiene costa apta para un desembarco anfibio."),
    (else_try),
      (eq, ":has_fleet", 0),
      (str_store_string, s0, "@Requiere al menos 1 nave propia o flota auxiliar para desembarcar en playa."),
    (else_try),
      (party_set_slot, "p_main_party", slot_sof_naval_amphib_ready_port, ":target_port"),
      (party_set_slot, ":target_port", slot_sof_naval_coastal_support, 1),
      (party_relocate_near_party, "p_main_party", ":target_port", 2),
      (party_get_slot, ":morale", ":target_port", slot_sof_siege_psywar_morale),
      (val_sub, ":morale", 10),
      (val_max, ":morale", 0),
      (party_set_slot, ":target_port", slot_sof_siege_psywar_morale, ":morale"),
      (assign, reg0, 1),
      (str_store_party_name, s1, ":target_port"),
      (str_store_string, s0, "@¡Desembarco anfibio sobre las playas de {s1}! Apoyo naval activo."),
      (set_jump_mission, "mt_lead_charge"),
      (jump_to_scene, "scn_sof_pool_amphibious_beach"),
      (change_screen_mission),
    (end_try),
    (display_message, s0),
  ]),

  # script_sof_sieges_do_rescue_shipwreck (#67)
  # Input: param1 = port_no
  # Output: reg0=exito(1/0), reg1=recompensa_oro, s0=mensaje
  ("sof_sieges_do_rescue_shipwreck",
  [
    (store_script_param, ":port_no", 1),
    (assign, reg0, 0),
    (assign, reg1, 0),
    (party_get_slot, ":wreck", ":port_no", slot_sof_naval_wreck_available),

    (try_begin),
      (eq, ":wreck", 0),
      (str_store_string, s0, "@No hay avisos de náufragos ni pecios recientes frente a esta costa."),
    (else_try),
      (party_set_slot, ":port_no", slot_sof_naval_wreck_available, 0),
      (store_random_in_range, ":reward", 350, 701),
      (troop_add_gold, "trp_player", ":reward"),
      (troop_add_item, "trp_player", "itm_smoked_fish", 0),
      (val_add, "$player_honor", 2),
      (assign, reg0, 1),
      (assign, reg1, ":reward"),
      (str_store_string, s0, "@Náufragos rescatados y carga recuperada: +{reg1}d, víveres y +2 Honor."),
    (end_try),
    (display_message, s0),
  ]),

  # -------------------------------------------------------------------------
  # 5. CAMPAMENTO VIVO (#73-#76)
  # -------------------------------------------------------------------------

  # script_sof_sieges_do_camp_palisade (#73)
  # Input: param1 = upgrade (1=construir/reforzar, 0=desmantelar)
  # Output: reg0=exito(1/0), reg1=palisade_lvl, s0=mensaje
  ("sof_sieges_do_camp_palisade",
  [
    (store_script_param, ":upgrade", 1),
    (assign, reg0, 0),
    (party_get_slot, ":lvl", "p_main_party", slot_sof_siege_camp_palisade_lvl),

    (try_begin),
      (eq, ":upgrade", 0),
      (party_set_slot, "p_main_party", slot_sof_siege_camp_palisade_lvl, 0),
      (party_set_slot, "p_main_party", slot_sof_party_camp_fortified, 0),
      (assign, ":lvl", 0),
      (assign, reg0, 1),
      (str_store_string, s0, "@Empalizadas desmanteladas para levantar el campamento."),
    (else_try),
      (ge, ":lvl", 3),
      (str_store_string, s0, "@El campamento ya cuenta con empalizada, zanja y estacas al máximo (Nv.3)."),
    (else_try),
      (store_troop_gold, ":gold", "trp_player"),
      (lt, ":gold", 250),
      (str_store_string, s0, "@Necesitas 250 denares de madera y herramental para fortificar el campamento."),
    (else_try),
      (troop_remove_gold, "trp_player", 250),
      (val_add, ":lvl", 1),
      (party_set_slot, "p_main_party", slot_sof_siege_camp_palisade_lvl, ":lvl"),
      (party_set_slot, "p_main_party", slot_sof_party_camp_fortified, ":lvl"),
      (party_get_morale, ":morale", "p_main_party"),
      (val_add, ":morale", 5),
      (val_min, ":morale", 100),
      (party_set_morale, "p_main_party", ":morale"),
      (assign, reg0, 1),
      (assign, reg1, ":lvl"),
      (str_store_string, s0, "@Campamento fortificado (Empalizada Nv.{reg1}/3). Moral +5 y defensa nocturna activa."),
    (end_try),
    (assign, reg1, ":lvl"),
    (display_message, s0),
  ]),

  # script_sof_sieges_do_camp_smithy (#74)
  # Input: param1 = action (0=instalar/mejorar taller, 1=reparar y fabricar flechas)
  # Output: reg0=exito(1/0), reg1=smithy_lvl, s0=mensaje
  ("sof_sieges_do_camp_smithy",
  [
    (store_script_param, ":action", 1),
    (assign, reg0, 0),
    (party_get_slot, ":lvl", "p_main_party", slot_sof_siege_camp_smithy_lvl),
    (store_troop_gold, ":gold", "trp_player"),

    (try_begin),
      (eq, ":action", 0),
      (try_begin),
        (ge, ":lvl", 2),
        (str_store_string, s0, "@Tu herrería móvil ya está equipada al nivel maestro (2/2)."),
      (else_try),
        (lt, ":gold", 400),
        (str_store_string, s0, "@Necesitas 400 denares para equipar la fragua y herrería móvil."),
      (else_try),
        (troop_remove_gold, "trp_player", 400),
        (val_add, ":lvl", 1),
        (party_set_slot, "p_main_party", slot_sof_siege_camp_smithy_lvl, ":lvl"),
        (assign, reg0, 1),
        (assign, reg1, ":lvl"),
        (str_store_string, s0, "@Herrería móvil operativa (Nv.{reg1}/2)."),
      (end_try),
    (else_try),
      (try_begin),
        (le, ":lvl", 0),
        (str_store_string, s0, "@Debes instalar primero la herrería móvil en tu campamento."),
      (else_try),
        (lt, ":gold", 100),
        (str_store_string, s0, "@Necesitas 100 denares en hierro y madera para forjar flechas y reparar equipo."),
      (else_try),
        (troop_remove_gold, "trp_player", 100),
        (troop_add_item, "trp_player", "itm_arrows", 0),
        (party_get_morale, ":morale", "p_main_party"),
        (val_add, ":morale", 4),
        (val_min, ":morale", 100),
        (party_set_morale, "p_main_party", ":morale"),
        (assign, reg0, 1),
        (str_store_string, s0, "@Escudos reparados, armas afiladas y aljaba de flechas fabricada (+4 moral)."),
      (end_try),
    (end_try),
    (assign, reg1, ":lvl"),
    (display_message, s0),
  ]),

  # script_sof_sieges_do_camp_hunt (#75)
  # Output: reg0=exito(1/0), reg1=forage_nuevo, s0=mensaje
  ("sof_sieges_do_camp_hunt",
  [
    (assign, reg0, 0),
    (store_current_day, ":today"),
    (party_get_slot, ":last_day", "p_main_party", slot_sof_siege_camp_hunt_cd_day),

    (try_begin),
      (le, ":today", ":last_day"),
      (str_store_string, s0, "@Tus cazadores ya salieron hoy. Podrás organizar otra batida mañana."),
    (else_try),
      (party_set_slot, "p_main_party", slot_sof_siege_camp_hunt_cd_day, ":today"),
      (troop_add_item, "trp_player", "itm_dried_meat", 0),
      (troop_add_item, "trp_player", "itm_furs", 0),
      (party_get_slot, ":forage", "p_main_party", slot_sof_party_forage),
      (val_add, ":forage", 25),
      (val_min, ":forage", 100),
      (party_set_slot, "p_main_party", slot_sof_party_forage, ":forage"),
      (party_get_morale, ":morale", "p_main_party"),
      (val_add, ":morale", 3),
      (val_min, ":morale", 100),
      (party_set_morale, "p_main_party", ":morale"),
      (assign, reg0, 1),
      (assign, reg1, ":forage"),
      (str_store_string, s0, "@Caza limpia exitosa: carne seca, pieles y forraje al {reg1}% sin tocar aldeas."),
    (end_try),
    (display_message, s0),
  ]),

  # script_sof_sieges_do_camp_watchtower (#76)
  # Output: reg0=exito(1/0), reg1=scouting_intel, s0=mensaje
  ("sof_sieges_do_camp_watchtower",
  [
    (assign, reg0, 0),
    (store_troop_gold, ":gold", "trp_player"),
    (try_begin),
      (lt, ":gold", 200),
      (str_store_string, s0, "@Necesitas 200 denares para destacar exploradores y levantar una atalaya temporal."),
    (else_try),
      (troop_remove_gold, "trp_player", 200),
      (store_current_day, ":today"),
      (store_add, ":until", ":today", 5),
      (party_set_slot, "p_main_party", slot_sof_siege_camp_watchtower_cd, ":until"),
      (party_set_slot, "p_main_party", slot_sof_party_watchtower_level, 1),
      (party_get_slot, ":intel", "p_main_party", slot_sof_party_scouting_intel),
      (val_add, ":intel", 30),
      (val_min, ":intel", 100),
      (party_set_slot, "p_main_party", slot_sof_party_scouting_intel, ":intel"),
      (assign, reg0, 1),
      (assign, reg1, ":intel"),
      (str_store_string, s0, "@Atalaya fronteriza desplegada por 5 días. Inteligencia de exploración: {reg1}%."),
    (end_try),
    (display_message, s0),
  ]),

  # -------------------------------------------------------------------------
  # 6. TICKS ESCALONADOS (6h y 24h — CERO try_for_parties FRECUENTES)
  # -------------------------------------------------------------------------

  # script_sof_sieges_do_6h_tick
  # Procesa contrabatería, bloqueos terrestres/marítimos y desgaste de asedios activos.
  ("sof_sieges_do_6h_tick",
  [
    (try_for_range, ":center_no", "p_town_1", "p_village_1"),
      (party_get_slot, ":besieger", ":center_no", 54), # slot_center_is_besieged_by
      (party_get_slot, ":naval_blk", ":center_no", slot_sof_naval_blockade_faction),
      (this_or_next|gt, ":besieger", 0),
      (gt, ":naval_blk", 0),

      (party_get_slot, ":prov", ":center_no", slot_sof_siege_blockade_provisions),
      (party_get_slot, ":morale", ":center_no", slot_sof_siege_psywar_morale),
      (party_get_slot, ":blk", ":center_no", slot_sof_siege_blockade_active),
      (party_get_slot, ":eng", ":center_no", slot_sof_siege_engine_count),
      (party_get_slot, ":tgt", ":center_no", slot_sof_siege_engine_target),

      # Desgaste por bloqueo terrestre o marítimo (#56 / #65)
      (try_begin),
        (this_or_next|eq, ":blk", 1),
        (gt, ":naval_blk", 0),
        (val_sub, ":prov", 6),
        (val_sub, ":morale", 2),
        # Reducir también almacén de comida nativo (slot 53) si existe
        (party_get_slot, ":food_store", ":center_no", 53),
        (try_begin),
          (gt, ":food_store", 10),
          (val_sub, ":food_store", 8),
          (party_set_slot, ":center_no", 53, ":food_store"),
        (end_try),
      (end_try),

      # Efecto de contrabatería de máquinas de asedio (#54)
      (try_begin),
        (gt, ":eng", 0),
        (try_begin),
          (eq, ":tgt", SOF_SIEGE_TARGET_WALLS),
          (val_sub, ":morale", ":eng"),
          (party_get_num_companions, ":garr", ":center_no"),
          (try_begin),
            (gt, ":garr", 15),
            (call_script, "script_inflict_casualties_to_party", ":center_no", ":eng"),
          (end_try),
        (else_try),
          (eq, ":tgt", SOF_SIEGE_TARGET_GRANARIES),
          (store_mul, ":gran_loss", ":eng", 3),
          (val_sub, ":prov", ":gran_loss"),
          (val_sub, ":morale", 1),
        (end_try),
      (end_try),

      (val_clamp, ":prov", 0, 100),
      (val_clamp, ":morale", 0, 100),
      (party_set_slot, ":center_no", slot_sof_siege_blockade_provisions, ":prov"),
      (party_set_slot, ":center_no", slot_sof_siege_psywar_morale, ":morale"),
    (end_try),
  ]),

  # script_sof_sieges_do_daily_tick
  # Caducidad segura de flotas auxiliares, atalayas temporales y eventos de pecios (#67).
  ("sof_sieges_do_daily_tick",
  [
    (store_current_day, ":today"),

    # Caducidad segura de flota auxiliar (#66)
    (party_get_slot, ":aux_party", "p_main_party", slot_sof_naval_aux_fleet_party),
    (party_get_slot, ":aux_until", "p_main_party", slot_sof_naval_aux_fleet_until),
    (try_begin),
      (gt, ":aux_party", 0),
      (ge, ":today", ":aux_until"),
      (try_begin),
        (party_is_active, ":aux_party"),
        (remove_party, ":aux_party"),
      (end_try),
      (party_set_slot, "p_main_party", slot_sof_naval_aux_fleet_party, 0),
      (party_set_slot, "p_main_party", slot_sof_naval_aux_fleet_until, 0),
      (display_message, "@El contrato de tu flota auxiliar ha expirado y la escuadra regresa a su puerto."),
    (end_try),

    # Caducidad de atalaya temporal (#76)
    (party_get_slot, ":watch_until", "p_main_party", slot_sof_siege_camp_watchtower_cd),
    (try_begin),
      (gt, ":watch_until", 0),
      (ge, ":today", ":watch_until"),
      (party_set_slot, "p_main_party", slot_sof_siege_camp_watchtower_cd, 0),
      (party_set_slot, "p_main_party", slot_sof_party_watchtower_level, 0),
    (end_try),

    # Generación periódica de pecios/náufragos tras temporales en puertos mayores (#67)
    (store_random_in_range, ":storm_roll", 0, 100),
    (try_begin),
      (lt, ":storm_roll", 25),
      (store_random_in_range, ":port_idx", 0, 6),
      (try_begin),
        (eq, ":port_idx", 0),
        (assign, ":wreck_port", "p_town_4"),
      (else_try),
        (eq, ":port_idx", 1),
        (assign, ":wreck_port", "p_town_7"),
      (else_try),
        (eq, ":port_idx", 2),
        (assign, ":wreck_port", "p_town_16"),
      (else_try),
        (eq, ":port_idx", 3),
        (assign, ":wreck_port", "p_town_1"),
      (else_try),
        (eq, ":port_idx", 4),
        (assign, ":wreck_port", "p_castle_4"),
      (else_try),
        (assign, ":wreck_port", "p_town_18"),
      (end_try),
      (party_set_slot, ":wreck_port", slot_sof_naval_wreck_available, 1),
    (end_try),
  ]),
]


# ===========================================================================
# TRIGGERS ESCALONADOS (SOF_SIEGES_SIMPLE_TRIGGERS / SOF_SIEGES_TRIGGERS)
# ===========================================================================
SOF_SIEGES_SIMPLE_TRIGGERS = [
  # Tick cada 6h: progresión de bloqueos y contrabatería en centros sitiados
  (6,
  [
    (call_script, "script_sof_sieges_do_6h_tick"),
  ]),

  # Tick cada 24h: flotas auxiliares, atalayas temporales y temporales/pecios
  (24,
  [
    (call_script, "script_sof_sieges_do_daily_tick"),
  ]),
]

SOF_SIEGES_TRIGGERS = []


# ===========================================================================
# MENÚS TEMPORALES DE PRUEBA (SOF_SIEGES_MENUS — SIN PRESENTACIONES)
# ===========================================================================
SOF_SIEGES_MENUS = [

  # Hub de Asedios Avanzados (#51-#60) accesible desde mnu_castle_besiege
  ("sof_sieges_siege_hub", 0,
    "Operaciones de Asedio Avanzado (Spec #4)^{s0}",
    "none",
    [
      (call_script, "script_sof_sieges_get_siege_status", "$g_encountered_party"),
    ],
    [
      ("sof_siege_sap_dig",
      [],
      "Cavar_zapa_bajo_la_muralla_(400d).",
      [
        (call_script, "script_sof_sieges_do_siege_sap", "$g_encountered_party", 0),
        (jump_to_menu, "mnu_sof_sieges_siege_hub"),
      ]
      ),

      ("sof_siege_sap_breach",
      [
        (party_get_slot, ":sap", "$g_encountered_party", slot_sof_siege_sap_progress),
        (ge, ":sap", 100),
      ],
      "Lanzar_asalto_por_la_brecha_(scn_sof_pool_siege_breach).",
      [
        (call_script, "script_sof_sieges_do_siege_sap", "$g_encountered_party", 1),
      ]
      ),

      ("sof_siege_countermine_lvl",
      [],
      "Desplegar_escucha_y_contraminas_(300d).",
      [
        (call_script, "script_sof_sieges_do_siege_countermine", "$g_encountered_party", 0),
        (jump_to_menu, "mnu_sof_sieges_siege_hub"),
      ]
      ),

      ("sof_siege_countermine_collapse",
      [],
      "Incursion_subterranea_para_hundir_zapa.",
      [
        (call_script, "script_sof_sieges_do_siege_countermine", "$g_encountered_party", 1),
        (jump_to_menu, "mnu_sof_sieges_siege_hub"),
      ]
      ),

      ("sof_siege_night_prep",
      [],
      "Preparar_infiltracion_nocturna_al_porton_(350d).",
      [
        (call_script, "script_sof_sieges_do_siege_night_infiltration", "$g_encountered_party", 0),
        (jump_to_menu, "mnu_sof_sieges_siege_hub"),
      ]
      ),

      ("sof_siege_night_exec",
      [],
      "Ejecutar_asalto_nocturno_al_porton.",
      [
        (call_script, "script_sof_sieges_do_siege_night_infiltration", "$g_encountered_party", 1),
        (jump_to_menu, "mnu_sof_sieges_siege_hub"),
      ]
      ),

      ("sof_siege_engine_build",
      [],
      "Desplegar_maquina_de_asedio_(500d).",
      [
        (call_script, "script_sof_sieges_do_siege_engines", "$g_encountered_party", 0),
        (jump_to_menu, "mnu_sof_sieges_siege_hub"),
      ]
      ),

      ("sof_siege_engine_walls",
      [],
      "Contrabateria:_bombardear_almenas_(tiradores).",
      [
        (call_script, "script_sof_sieges_do_siege_engines", "$g_encountered_party", 1),
        (jump_to_menu, "mnu_sof_sieges_siege_hub"),
      ]
      ),

      ("sof_siege_engine_granaries",
      [],
      "Contrabateria:_bombardear_graneros_(viveres).",
      [
        (call_script, "script_sof_sieges_do_siege_engines", "$g_encountered_party", 2),
        (jump_to_menu, "mnu_sof_sieges_siege_hub"),
      ]
      ),

      ("sof_siege_naffatun_buy",
      [],
      "Adquirir_cargas_de_fuego_griego_/_naffatun_(450d).",
      [
        (call_script, "script_sof_sieges_do_siege_naffatun", "$g_encountered_party", 0),
        (jump_to_menu, "mnu_sof_sieges_siege_hub"),
      ]
      ),

      ("sof_siege_naffatun_fire",
      [],
      "Lanzar_ataque_de_fuego_griego_/_naffatun.",
      [
        (call_script, "script_sof_sieges_do_siege_naffatun", "$g_encountered_party", 1),
        (jump_to_menu, "mnu_sof_sieges_siege_hub"),
      ]
      ),

      ("sof_siege_blockade_on",
      [],
      "Activar_bloqueo_total_contra_contrabandistas.",
      [
        (call_script, "script_sof_sieges_do_siege_blockade", "$g_encountered_party", 1),
        (jump_to_menu, "mnu_sof_sieges_siege_hub"),
      ]
      ),

      ("sof_siege_postern_bribe",
      [],
      "Sobornar_centinela_de_la_poterna_trasera.",
      [
        (call_script, "script_sof_sieges_do_siege_postern_bribe", "$g_encountered_party"),
        (jump_to_menu, "mnu_sof_sieges_siege_hub"),
      ]
      ),

      ("sof_siege_capitulate_honorable",
      [],
      "Bandera_blanca:_ofrecer_rendicion_honrosa.",
      [
        (call_script, "script_sof_sieges_do_siege_capitulation", "$g_encountered_party", SOF_CAPITULATION_HONORABLE),
        (try_begin),
          (eq, reg0, 1),
          (change_screen_return),
        (else_try),
          (jump_to_menu, "mnu_sof_sieges_siege_hub"),
        (end_try),
      ]
      ),

      ("sof_siege_sortie",
      [],
      "Ejecutar_salida_defensiva_(sortie).",
      [
        (call_script, "script_sof_sieges_do_siege_sortie", "$g_encountered_party"),
        (jump_to_menu, "mnu_sof_sieges_siege_hub"),
      ]
      ),

      ("sof_siege_concentric_citadel",
      [
        (this_or_next|eq, "$g_encountered_party", "p_town_6"),
        (this_or_next|eq, "$g_encountered_party", "p_castle_11"),
        (eq, "$g_encountered_party", "p_castle_23"),
      ],
      "Asaltar_Ciudadela_Concentrica_(scn_sof_pool_concentric_citadel).",
      [
        (call_script, "script_sof_sieges_do_siege_concentric_phase", "$g_encountered_party", 1),
      ]
      ),

      ("sof_siege_back",
      [],
      "Volver_al_asedio.",
      [
        (jump_to_menu, "mnu_castle_besiege"),
      ]
      ),
    ]
  ),

  # Hub Portuario y Naval (#61-#67) accesible desde mnu_town en puertos
  ("sof_sieges_port_hub", 0,
    "Capitania de Puerto y Operaciones Navales (Spec #4)^{s0}^{s2}",
    "none",
    [
      (call_script, "script_sof_sieges_get_naval_status"),
      (str_store_string, s2, s0),
      (call_script, "script_sof_sieges_get_port_info", "$current_town"),
    ],
    [
      ("sof_port_sail_acre",
      [(neq, "$current_town", "p_town_4")],
      "Zarpar_hacia_Acre.",
      [
        (call_script, "script_sof_sieges_do_port_travel", "$current_town", "p_town_4"),
        (try_begin),
          (eq, reg0, 1),
          (change_screen_return),
        (else_try),
          (jump_to_menu, "mnu_sof_sieges_port_hub"),
        (end_try),
      ]
      ),

      ("sof_port_sail_tyre",
      [(neq, "$current_town", "p_town_7")],
      "Zarpar_hacia_Tiro.",
      [
        (call_script, "script_sof_sieges_do_port_travel", "$current_town", "p_town_7"),
        (try_begin),
          (eq, reg0, 1),
          (change_screen_return),
        (else_try),
          (jump_to_menu, "mnu_sof_sieges_port_hub"),
        (end_try),
      ]
      ),

      ("sof_port_sail_jaffa",
      [(neq, "$current_town", "p_town_16")],
      "Zarpar_hacia_Jaffa.",
      [
        (call_script, "script_sof_sieges_do_port_travel", "$current_town", "p_town_16"),
        (try_begin),
          (eq, reg0, 1),
          (change_screen_return),
        (else_try),
          (jump_to_menu, "mnu_sof_sieges_port_hub"),
        (end_try),
      ]
      ),

      ("sof_port_sail_tripoli",
      [(neq, "$current_town", "p_town_1")],
      "Zarpar_hacia_Tripoli.",
      [
        (call_script, "script_sof_sieges_do_port_travel", "$current_town", "p_town_1"),
        (try_begin),
          (eq, reg0, 1),
          (change_screen_return),
        (else_try),
          (jump_to_menu, "mnu_sof_sieges_port_hub"),
        (end_try),
      ]
      ),

      ("sof_port_sail_alexandria",
      [(neq, "$current_town", "p_town_18")],
      "Zarpar_hacia_Alejandria.",
      [
        (call_script, "script_sof_sieges_do_port_travel", "$current_town", "p_town_18"),
        (try_begin),
          (eq, reg0, 1),
          (change_screen_return),
        (else_try),
          (jump_to_menu, "mnu_sof_sieges_port_hub"),
        (end_try),
      ]
      ),

      ("sof_port_buy_ship",
      [],
      "Adquirir_galera_propia_(1800d).",
      [
        (call_script, "script_sof_sieges_do_naval_maintenance", 1),
        (jump_to_menu, "mnu_sof_sieges_port_hub"),
      ]
      ),

      ("sof_port_repair_hull",
      [],
      "Reparar_y_calafatear_cascos.",
      [
        (call_script, "script_sof_sieges_do_naval_maintenance", 0),
        (jump_to_menu, "mnu_sof_sieges_port_hub"),
      ]
      ),

      ("sof_port_hire_aux",
      [],
      "Contratar_flota_auxiliar_genovesa_(1200d,_14d).",
      [
        (call_script, "script_sof_sieges_do_hire_aux_fleet", "$current_town", SOF_AUX_FLEET_GENOA),
        (jump_to_menu, "mnu_sof_sieges_port_hub"),
      ]
      ),

      ("sof_port_corsair_patent",
      [],
      "Solicitar_Patente_de_Corso_(300d).",
      [
        (call_script, "script_sof_sieges_do_corsair_action", "$current_town", 0),
        (jump_to_menu, "mnu_sof_sieges_port_hub"),
      ]
      ),

      ("sof_port_corsair_hunt",
      [],
      "Zarpar_a_cazar_corsarios_(abordaje_naval).",
      [
        (call_script, "script_sof_sieges_do_corsair_action", "$current_town", 1),
      ]
      ),

      ("sof_port_corsair_bounty",
      [],
      "Cobrar_primas_por_corsarios_abatidos.",
      [
        (call_script, "script_sof_sieges_do_corsair_action", "$current_town", 2),
        (jump_to_menu, "mnu_sof_sieges_port_hub"),
      ]
      ),

      ("sof_port_blockade",
      [],
      "Activar_bloqueo_maritimo_y_apoyo_naval.",
      [
        (call_script, "script_sof_sieges_do_naval_blockade", "$current_town", 1),
        (jump_to_menu, "mnu_sof_sieges_port_hub"),
      ]
      ),

      ("sof_port_amphibious",
      [],
      "Lanzar_desembarco_anfibio_en_playa_costera.",
      [
        (call_script, "script_sof_sieges_do_amphibious_landing", "$current_town"),
      ]
      ),

      ("sof_port_rescue_wreck",
      [],
      "Rescatar_naufragos_y_pecios_tras_temporal.",
      [
        (call_script, "script_sof_sieges_do_rescue_shipwreck", "$current_town"),
        (jump_to_menu, "mnu_sof_sieges_port_hub"),
      ]
      ),

      ("sof_port_back",
      [],
      "Volver_a_la_ciudad.",
      [
        (jump_to_menu, "mnu_town"),
      ]
      ),
    ]
  ),

  # Hub de Campamento Vivo (#73-#76) accesible desde mnu_camp
  ("sof_sieges_camp_hub", 0,
    "Campamento Vivo y Flota (Spec #4)^{s0}^{s2}",
    "none",
    [
      (call_script, "script_sof_sieges_get_naval_status"),
      (str_store_string, s2, s0),
      (call_script, "script_sof_sieges_get_camp_status"),
    ],
    [
      ("sof_camp_palisade_up",
      [],
      "Levantar_/_reforzar_empalizadas_y_estacas_(250d).",
      [
        (call_script, "script_sof_sieges_do_camp_palisade", 1),
        (jump_to_menu, "mnu_sof_sieges_camp_hub"),
      ]
      ),

      ("sof_camp_palisade_down",
      [],
      "Desmantelar_empalizadas_del_campamento.",
      [
        (call_script, "script_sof_sieges_do_camp_palisade", 0),
        (jump_to_menu, "mnu_sof_sieges_camp_hub"),
      ]
      ),

      ("sof_camp_smithy_up",
      [],
      "Instalar_/_mejorar_herreria_movil_(400d).",
      [
        (call_script, "script_sof_sieges_do_camp_smithy", 0),
        (jump_to_menu, "mnu_sof_sieges_camp_hub"),
      ]
      ),

      ("sof_camp_smithy_work",
      [],
      "Reparar_equipo_y_forjar_flechas_(100d).",
      [
        (call_script, "script_sof_sieges_do_camp_smithy", 1),
        (jump_to_menu, "mnu_sof_sieges_camp_hub"),
      ]
      ),

      ("sof_camp_hunt",
      [],
      "Organizar_batida_de_caza_mayor_limpia.",
      [
        (call_script, "script_sof_sieges_do_camp_hunt"),
        (jump_to_menu, "mnu_sof_sieges_camp_hub"),
      ]
      ),

      ("sof_camp_watchtower",
      [],
      "Desplegar_atalaya_temporal_fronteriza_(200d,_5d).",
      [
        (call_script, "script_sof_sieges_do_camp_watchtower"),
        (jump_to_menu, "mnu_sof_sieges_camp_hub"),
      ]
      ),

      ("sof_camp_back",
      [],
      "Volver_al_campamento.",
      [
        (jump_to_menu, "mnu_camp"),
      ]
      ),
    ]
  ),
]


# ===========================================================================
# DIÁLOGOS MÍNIMOS DE CAPITULACIÓN (SOF_SIEGES_DIALOGS)
# ===========================================================================
SOF_SIEGES_DIALOGS = [
  [anyone|plyr, "lord_talk",
    [
      (is_between, "$g_encountered_party", "p_town_1", "p_village_1"),
      (party_slot_eq, "$g_encountered_party", 54, "p_main_party"),
    ],
    "Bajo bandera blanca, os ofrezco una capitulación honrosa para salvar la plaza y sus civiles.",
    "sof_sieges_capitulation_reply",
    []
  ],

  [anyone, "sof_sieges_capitulation_reply",
    [
      (call_script, "script_sof_sieges_get_capitulation_odds", "$g_encountered_party", SOF_CAPITULATION_HONORABLE),
    ],
    "{s0}. ¿Mantenéis vuestra palabra de paso seguro?",
    "sof_sieges_capitulation_confirm",
    []
  ],

  [anyone|plyr, "sof_sieges_capitulation_confirm",
    [],
    "Doy mi palabra de honor: saldréis con vuestras armas y la ciudad quedará intacta.",
    "close_window",
    [
      (call_script, "script_sof_sieges_do_siege_capitulation", "$g_encountered_party", SOF_CAPITULATION_HONORABLE),
    ]
  ],

  [anyone|plyr, "sof_sieges_capitulation_confirm",
    [],
    "Aún no es el momento de negociar.",
    "close_window",
    []
  ],
]
