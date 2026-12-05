# -*- coding: utf-8 -*-
"""Módulo de Batallas Tácticas Avanzadas y Guerra Épica (Spec #3).

Implementa la lógica desacoplada de UI del Pilar 2 (items 3–10 de docs/roadmap-v2.md):
  - Reparación y soporte de combate base + remapeo cultural de IA (6 facciones SoF).
  - Formaciones levantinas: La Boîte (Arsuf), Muro de Lanzas, Cuña, Muro de Escudos
    y división rápida (0..8).
  - Máquina de estados Karr wa-Farr por división de caballería.
  - Lluvia de flechas sincronizada a 0.2s (Salva Masiva >= 75 % y Fuego Alterno Jaffa).
  - Retirada táctica con retaguardia (< 800 cm del borde), soltar bagaje en mapa y
    refugio inmediato en fortaleza aliada (distancia <= 8).
  - Columnas de socorro (pt_sof_pool_relief_column), llamada a nobles cercanos y
    llegada en vivo en batalla al toque de snd_vhorn_f.
  - Parlamento previo, duelo de campeones (mt_duel_with_lord), grito de guerra (N),
    llamar montura (M) compatible con Change Commander / Auxiliary y Consejo de Guerra.
  - Suministros (agua/forraje), clima y terreno del Levante (khamsin, golpe de calor
    al mediodía por armadura pesada, combate nocturno, wadis y vados/puentes).
  - Doctrinas de campamento, captura/defensa de estandartes, fatiga y relevo de líneas,
    Sistema de Némesis (trp_sof_pool_nemesis_01..24), veteranos nombrados, guías
    beduinos/turcopolos, fervor religioso, reconocimiento (Scouting) y crónica militar.

Prohibido tocar src/module_presentations.py. Toda consulta y acción se expone vía
script_sof_battles_get_* y script_sof_battles_do_* (retornos en reg0..reg10 y s0..s10)
para su conexión con la Rueda Radial de 8 segmentos y HUD/Mapa en Spec #10.
"""

from header_common import *
from header_operations import *
from header_items import *
from header_parties import *
from header_skills import *
from header_game_menus import *
from header_dialogs import *
from header_mission_templates import *
from header_triggers import *
from header_terrain_types import *
from module_constants import *
from sof_constants import *

# Slots internos de escena (exclusivos de batalla en curso, se reinician cada misión)
_AGENT_SLOT_SOF_FATIGUE = 80
_AGENT_SLOT_SOF_HEAVY_ARMOR = 81
_AGENT_SLOT_SOF_BANNER_BEARER = 82
_AGENT_SLOT_SOF_VOLLEY_PARITY = 83

_TEAM_SLOT_SOF_KWF_STATE_BASE = 410    # 410..418 (divisiones 0..8)
_TEAM_SLOT_SOF_KWF_TIMER_BASE = 420    # 420..428 (divisiones 0..8)
_TEAM_SLOT_SOF_VOLLEY_MODE_BASE = 430  # 430..438 (0=off, 1=salva, 2=alterno)

# ===========================================================================
# SCRIPTS API Y LÓGICA DE BATALLAS TÁCTICAS (SOF_BATTLES_SCRIPTS)
# ===========================================================================
SOF_BATTLES_SCRIPTS = [

  # -------------------------------------------------------------------------
  # 1. INICIALIZACIÓN Y PERFIL CULTURAL DE IA (6 FACCIONES DE SOF)
  # -------------------------------------------------------------------------

  # script_sof_battles_do_init
  # Inicializa suministros, AI Special Orders, crónica y pool de Némesis.
  ("sof_battles_do_init",
  [
    # Activar AI Special Orders (slot 82 de p_main_party) si estaba apagado
    (party_set_slot, "p_main_party", 82, 1),

    # Suministros de campaña, clima, terreno y modo táctico inicial
    (party_set_slot, "p_main_party", slot_sof_party_water, 100),
    (party_set_slot, "p_main_party", slot_sof_party_forage, 100),
    (party_set_slot, "p_main_party", slot_sof_party_heat_attrition, 0),
    (party_set_slot, "p_main_party", slot_sof_party_doctrine, SOF_DOCTRINE_NONE),
    (party_set_slot, "p_main_party", slot_sof_party_scouting_intel, 0),
    (party_set_slot, "p_main_party", slot_sof_party_weather_state, SOF_WEATHER_CLEAR),
    (party_set_slot, "p_main_party", slot_sof_party_terrain_ambush, SOF_TERRAIN_OPEN),
    (party_set_slot, "p_main_party", slot_sof_party_guide_type, SOF_GUIDE_NONE),
    (party_set_slot, "p_main_party", slot_sof_party_war_role, SOF_WAR_ROLE_NONE),
    (party_set_slot, "p_main_party", slot_sof_party_baggage_dropped, 0),
    (party_set_slot, "p_main_party", slot_sof_party_banner_captured, 0),
    (party_set_slot, "p_main_party", slot_sof_party_fervor_bonus, 0),
    (party_set_slot, "p_main_party", slot_sof_party_tactic_mode, SOF_TACTIC_STANDARD),

    # Socorro y trofeos
    (party_set_slot, "p_main_party", slot_sof_relief_origin_center, 0),
    (party_set_slot, "p_main_party", slot_sof_relief_target_party, 0),
    (party_set_slot, "p_main_party", slot_sof_relief_eta_seconds, 0),
    (party_set_slot, "p_main_party", slot_sof_relief_troop_count, 0),
    (party_set_slot, "p_main_party", slot_sof_relief_active_flag, 0),
    (party_set_slot, "p_main_party", slot_sof_relief_spawned_flag, 0),
    (party_set_slot, "p_main_party", slot_sof_relic_morale_aura, 0),
    (party_set_slot, "p_main_party", slot_sof_relic_trophy_count, 0),
    (party_set_slot, "p_main_party", slot_sof_relief_lord_helper, 0),

    # Crónica militar del jugador
    (troop_set_slot, "trp_player", slot_sof_battle_veteran_rank, 0),
    (troop_set_slot, "trp_player", slot_sof_battle_veteran_kills, 0),
    (troop_set_slot, "trp_player", slot_sof_battle_fervor_aura, 1),
    (troop_set_slot, "trp_player", slot_sof_battle_fatigue_score, 0),
    (troop_set_slot, "trp_player", slot_sof_battle_chronicle_wins, 0),
    (troop_set_slot, "trp_player", slot_sof_battle_chronicle_duels, 0),
    (troop_set_slot, "trp_player", slot_sof_battle_chronicle_banners, 0),

    # Inicializar pool de Némesis (trp_sof_pool_nemesis_01..24)
    (try_for_range, ":nem_trp", "trp_sof_pool_nemesis_01", "trp_sof_pool_agent_01"),
      (troop_set_slot, ":nem_trp", slot_sof_nemesis_state, 0),
      (troop_set_slot, ":nem_trp", slot_sof_nemesis_wins_vs_player, 0),
      (troop_set_slot, ":nem_trp", slot_sof_nemesis_losses_vs_player, 0),
      (troop_set_slot, ":nem_trp", slot_sof_nemesis_scar_flags, 0),
      (troop_set_slot, ":nem_trp", slot_sof_nemesis_epithet_id, 0),
      (troop_set_slot, ":nem_trp", slot_sof_worthy_enemy_score, 0),
    (end_try),

    # Variables de control de batalla en curso
    (assign, "$g_sof_battle_rearguard_div", -1),
    (assign, "$g_sof_battle_warcry_cd", 0),
    (assign, "$g_sof_battle_volley_phase", 0),
    (assign, "$g_sof_battle_player_mount", -1),
    (assign, "$g_sof_battle_banner_alive", 1),
    (assign, "$g_sof_battle_enemy_banner_alive", 1),
  ]),

  # script_sof_battles_get_faction_ai_profile
  # Input: param1 = faction_id
  # Output: reg0=perfil(1=Cruzado La Boite, 2=Orden Cuña/Muro, 3=Karr wa-Farr)
  #         reg1=peso_muro_lanzas(0..100), reg2=peso_karr_wa_farr(0..100),
  #         reg3=peso_salva(0..100), s0=nombre_doctrina_cultural
  ("sof_battles_get_faction_ai_profile",
  [
    (store_script_param_1, ":fac_id"),
    (try_begin),
      (this_or_next|eq, ":fac_id", "fac_kingdom_1"),
      (eq, ":fac_id", "fac_kingdom_2"),
      # Reino de Jerusalén y Principado de Antioquía: La Boîte + ballesteros + carga pesada
      (assign, reg0, 1),
      (assign, reg1, 80),
      (assign, reg2, 20),
      (assign, reg3, 75),
      (str_store_string, s0, "@Doctrina_Cruzada:_La_Boite_y_Salvas_de_Ballesta"),
    (else_try),
      (this_or_next|eq, ":fac_id", "fac_kingdom_4"),
      (eq, ":fac_id", "fac_kingdom_5"),
      # Templarios y Hospitalarios: disciplina férrea, muro de lanzas y cuña pesada
      (assign, reg0, 2),
      (assign, reg1, 90),
      (assign, reg2, 10),
      (assign, reg3, 60),
      (str_store_string, s0, "@Doctrina_de_Orden_Militar:_Muro_Disciplinado_y_Cuna"),
    (else_try),
      (this_or_next|eq, ":fac_id", "fac_kingdom_3"),
      (eq, ":fac_id", "fac_kingdom_6"),
      # Sultanato de Rum y Sultanato Ayubí: Karr wa-Farr y hostigamiento a caballo
      (assign, reg0, 3),
      (assign, reg1, 30),
      (assign, reg2, 95),
      (assign, reg3, 70),
      (str_store_string, s0, "@Doctrina_del_Levante_Islamico:_Karr_wa-Farr_y_Hostigamiento"),
    (else_try),
      # Facción del jugador u otras
      (assign, reg0, 1),
      (assign, reg1, 65),
      (assign, reg2, 50),
      (assign, reg3, 65),
      (str_store_string, s0, "@Doctrina_Mixta_de_Outremer"),
    (end_try),
  ]),

  # -------------------------------------------------------------------------
  # 2. API DE CONSULTA (script_sof_battles_get_*) PARA SPEC #10
  # -------------------------------------------------------------------------

  # script_sof_battles_get_hud_summary
  # Output: reg0=modo_tactico, reg1=clima, reg2=terreno, reg3=fatiga_jugador,
  #         reg4=calor_desgaste, reg5=socorro_activo, reg6=socorro_eta,
  #         reg7=estandarte_aliado_vivo, reg8=fervor_activo,
  #         s0=etiqueta_fase_tactica, s1=etiqueta_clima
  ("sof_battles_get_hud_summary",
  [
    (party_get_slot, reg0, "p_main_party", slot_sof_party_tactic_mode),
    (party_get_slot, reg1, "p_main_party", slot_sof_party_weather_state),
    (party_get_slot, reg2, "p_main_party", slot_sof_party_terrain_ambush),
    (troop_get_slot, reg3, "trp_player", slot_sof_battle_fatigue_score),
    (party_get_slot, reg4, "p_main_party", slot_sof_party_heat_attrition),
    (party_get_slot, reg5, "p_main_party", slot_sof_relief_active_flag),
    (party_get_slot, reg6, "p_main_party", slot_sof_relief_eta_seconds),
    (assign, reg7, "$g_sof_battle_banner_alive"),
    (party_get_slot, reg8, "p_main_party", slot_sof_party_fervor_bonus),

    (try_begin),
      (eq, reg0, SOF_TACTIC_LA_BOITE),
      (str_store_string, s0, "@La_Boite_(Caja_de_Combate)"),
    (else_try),
      (eq, reg0, SOF_TACTIC_SPEARWALL),
      (str_store_string, s0, "@Muro_de_Lanzas"),
    (else_try),
      (eq, reg0, SOF_TACTIC_KARR_WA_FARR),
      (str_store_string, s0, "@Karr_wa-Farr"),
    (else_try),
      (eq, reg0, SOF_TACTIC_VOLLEY_MASS),
      (str_store_string, s0, "@Salva_Masiva"),
    (else_try),
      (eq, reg0, SOF_TACTIC_VOLLEY_ALT),
      (str_store_string, s0, "@Fuego_Alterno_Jaffa"),
    (else_try),
      (eq, reg0, SOF_TACTIC_REARGUARD),
      (str_store_string, s0, "@Retirada_con_Retaguardia"),
    (else_try),
      (eq, reg0, SOF_TACTIC_WEDGE),
      (str_store_string, s0, "@Cuna_de_Caballeria"),
    (else_try),
      (eq, reg0, SOF_TACTIC_SHIELDWALL),
      (str_store_string, s0, "@Muro_de_Escudos"),
    (else_try),
      (str_store_string, s0, "@Formacion_Estandar"),
    (end_try),

    (try_begin),
      (eq, reg1, SOF_WEATHER_NOON_HEAT),
      (str_store_string, s1, "@Sol_de_Mediodia_(Golpe_de_Calor)"),
    (else_try),
      (eq, reg1, SOF_WEATHER_KHAMSIN),
      (str_store_string, s1, "@Tormenta_Khamsin_(Polvo)"),
    (else_try),
      (eq, reg1, SOF_WEATHER_NIGHT),
      (str_store_string, s1, "@Combate_Nocturno_(Antorchas)"),
    (else_try),
      (str_store_string, s1, "@Cielo_Despejado"),
    (end_try),
  ]),

  # script_sof_battles_get_division_status
  # Input: param1 = division (0..8)
  # Output: reg0=efectivos_vivos, reg1=fatiga_promedio, reg2=estado_kwf,
  #         reg3=modo_salva, reg4=es_retaguardia, s0=resumen_division
  ("sof_battles_get_division_status",
  [
    (store_script_param_1, ":div"),
    (assign, ":count", 0),
    (assign, ":fat_sum", 0),
    (try_for_agents, ":agent"),
      (agent_is_alive, ":agent"),
      (agent_is_human, ":agent"),
      (agent_get_team, ":tm", ":agent"),
      (eq, ":tm", "$fplayer_team_no"),
      (agent_get_division, ":adiv", ":agent"),
      (eq, ":adiv", ":div"),
      (val_add, ":count", 1),
      (agent_get_slot, ":afat", ":agent", _AGENT_SLOT_SOF_FATIGUE),
      (val_add, ":fat_sum", ":afat"),
    (end_try),
    (assign, reg0, ":count"),
    (try_begin),
      (gt, ":count", 0),
      (store_div, reg1, ":fat_sum", ":count"),
    (else_try),
      (assign, reg1, 0),
    (end_try),
    (store_add, ":kwf_slot", _TEAM_SLOT_SOF_KWF_STATE_BASE, ":div"),
    (team_get_slot, reg2, "$fplayer_team_no", ":kwf_slot"),
    (store_add, ":vol_slot", _TEAM_SLOT_SOF_VOLLEY_MODE_BASE, ":div"),
    (team_get_slot, reg3, "$fplayer_team_no", ":vol_slot"),
    (assign, reg4, 0),
    (try_begin),
      (eq, "$g_sof_battle_rearguard_div", ":div"),
      (assign, reg4, 1),
    (end_try),
    (str_store_string, s0, "@Div_{reg0}_efectivos_|_Fatiga_{reg1}%"),
  ]),

  # script_sof_battles_get_supplies_status
  # Output (Pantalla 2 - Mapa): reg0=agua(0..100), reg1=forraje(0..100),
  #         reg2=desgaste_calor, reg3=clima, reg4=terreno, reg5=guia,
  #         reg6=moral_hueste, s0=resumen_suministros, s1=nombre_guia
  ("sof_battles_get_supplies_status",
  [
    (party_get_slot, reg0, "p_main_party", slot_sof_party_water),
    (party_get_slot, reg1, "p_main_party", slot_sof_party_forage),
    (party_get_slot, reg2, "p_main_party", slot_sof_party_heat_attrition),
    (party_get_slot, reg3, "p_main_party", slot_sof_party_weather_state),
    (party_get_slot, reg4, "p_main_party", slot_sof_party_terrain_ambush),
    (party_get_slot, reg5, "p_main_party", slot_sof_party_guide_type),
    (party_get_morale, reg6, "p_main_party"),
    (str_store_string, s0, "@Agua:_{reg0}%_|_Forraje:_{reg1}%_|_Desgaste:_{reg2}"),
    (try_begin),
      (eq, reg5, SOF_GUIDE_BEDOUIN),
      (str_store_string, s1, "@Guia_Beduino_(+velocidad_arena,_-40%_agua,_oasis)"),
    (else_try),
      (eq, reg5, SOF_GUIDE_TURCOPOLE),
      (str_store_string, s1, "@Explorador_Turcopolo_(alerta_emboscada,_scouting+)"),
    (else_try),
      (str_store_string, s1, "@Sin_guia_especializado"),
    (end_try),
  ]),

  # script_sof_battles_get_doctrine_info
  # Output: reg0=doctrina_id, s0=nombre_doctrina, s1=efecto_doctrina
  ("sof_battles_get_doctrine_info",
  [
    (party_get_slot, reg0, "p_main_party", slot_sof_party_doctrine),
    (try_begin),
      (eq, reg0, SOF_DOCTRINE_DESERT_WARFARE),
      (str_store_string, s0, "@Guerra_del_Desierto"),
      (str_store_string, s1, "@-40%_consumo_de_agua_y_resistencia_al_calor_del_mediodia."),
    (else_try),
      (eq, reg0, SOF_DOCTRINE_FORTRESS_ASSAULT),
      (str_store_string, s0, "@Asalto_de_Fortalezas"),
      (str_store_string, s1, "@+15%_dano_cuerpo_a_cuerpo_y_menor_fatiga_en_asaltos."),
    (else_try),
      (eq, reg0, SOF_DOCTRINE_ANTI_CAVALRY),
      (str_store_string, s0, "@Anti-Caballeria"),
      (str_store_string, s1, "@Muro_de_Lanzas_reforzado_y_cohesion_contra_cargas."),
    (else_try),
      (eq, reg0, SOF_DOCTRINE_LIGHT_AMBUSH),
      (str_store_string, s0, "@Emboscada_Ligera"),
      (str_store_string, s1, "@+12%_velocidad_tactica_y_bono_en_wadis_y_combate_nocturno."),
    (else_try),
      (str_store_string, s0, "@Sin_Doctrina_Especializada"),
      (str_store_string, s1, "@Elige_una_doctrina_en_el_campamento_segun_tu_campana."),
    (end_try),
  ]),

  # script_sof_battles_get_scouting_report
  # Input: param1 = target_party (0 usa $g_encountered_party)
  # Output: reg0=intel_level, reg1=enemy_size, reg2=terreno_tactico,
  #         reg3=riesgo_emboscada(0/1), s0=informe_scouting
  ("sof_battles_get_scouting_report",
  [
    (store_script_param_1, ":target_party"),
    (try_begin),
      (le, ":target_party", 0),
      (assign, ":target_party", "$g_encountered_party"),
    (end_try),
    (party_get_slot, reg0, "p_main_party", slot_sof_party_scouting_intel),
    (assign, reg1, 0),
    (try_begin),
      (gt, ":target_party", 0),
      (party_is_active, ":target_party"),
      (party_get_num_companions, reg1, ":target_party"),
    (end_try),
    (party_get_slot, reg2, "p_main_party", slot_sof_party_terrain_ambush),
    (assign, reg3, 0),
    (try_begin),
      (eq, reg2, SOF_TERRAIN_WADI_AMBUSH),
      (assign, reg3, 1),
    (end_try),
    (try_begin),
      (ge, reg0, 1),
      (str_store_string, s0, "@Reconocimiento_nivel_{reg0}:_enemigo_~{reg1}_hombres,_terreno_cod_{reg2}."),
    (else_try),
      (str_store_string, s0, "@Sin_reconocimiento_previo._Envia_exploradores_antes_del_choque."),
    (end_try),
  ]),

  # script_sof_battles_get_nemesis_info
  # Input: param1 = nemesis_index (0..23)
  # Output: reg0=state, reg1=wins_vs_player, reg2=losses_vs_player,
  #         reg3=scar_flags, reg4=epithet_id, reg5=worthy_score,
  #         s0=nombre_nemesis, s1=epiteto_texto
  ("sof_battles_get_nemesis_info",
  [
    (store_script_param_1, ":idx"),
    (val_clamp, ":idx", 0, 24),
    (store_add, ":nem_trp", "trp_sof_pool_nemesis_01", ":idx"),
    (troop_get_slot, reg0, ":nem_trp", slot_sof_nemesis_state),
    (troop_get_slot, reg1, ":nem_trp", slot_sof_nemesis_wins_vs_player),
    (troop_get_slot, reg2, ":nem_trp", slot_sof_nemesis_losses_vs_player),
    (troop_get_slot, reg3, ":nem_trp", slot_sof_nemesis_scar_flags),
    (troop_get_slot, reg4, ":nem_trp", slot_sof_nemesis_epithet_id),
    (troop_get_slot, reg5, ":nem_trp", slot_sof_worthy_enemy_score),
    (str_store_troop_name, s0, ":nem_trp"),
    (try_begin),
      (eq, reg4, 1),
      (str_store_string, s1, "@El_Marcado_por_el_Acero"),
    (else_try),
      (eq, reg4, 2),
      (str_store_string, s1, "@Azote_de_las_Dunas"),
    (else_try),
      (ge, reg4, 3),
      (str_store_string, s1, "@Rival_Jurado_de_Outremer"),
    (else_try),
      (str_store_string, s1, "@Capitan_Emergente"),
    (end_try),
  ]),

  # script_sof_battles_get_chronicle_summary
  # Output: reg0=victorias, reg1=duelos_ganados, reg2=estandartes_capturados,
  #         reg3=trofeos_en_tienda, reg4=veteranos_rango, s0=resumen_cronica
  ("sof_battles_get_chronicle_summary",
  [
    (troop_get_slot, reg0, "trp_player", slot_sof_battle_chronicle_wins),
    (troop_get_slot, reg1, "trp_player", slot_sof_battle_chronicle_duels),
    (troop_get_slot, reg2, "trp_player", slot_sof_battle_chronicle_banners),
    (party_get_slot, reg3, "p_main_party", slot_sof_relic_trophy_count),
    (troop_get_slot, reg4, "trp_player", slot_sof_battle_veteran_rank),
    (str_store_string, s0, "@Victorias:_{reg0}_|_Duelos:_{reg1}_|_Estandartes:_{reg2}_|_Trofeos:_{reg3}"),
  ]),

  # script_sof_battles_get_relief_status
  # Output: reg0=activo(0/1), reg1=eta_segundos, reg2=efectivos,
  #         reg3=origen_center, reg4=ya_en_batalla(0/1), reg5=lord_aliado,
  #         s0=resumen_socorro
  ("sof_battles_get_relief_status",
  [
    (party_get_slot, reg0, "p_main_party", slot_sof_relief_active_flag),
    (party_get_slot, reg1, "p_main_party", slot_sof_relief_eta_seconds),
    (party_get_slot, reg2, "p_main_party", slot_sof_relief_troop_count),
    (party_get_slot, reg3, "p_main_party", slot_sof_relief_origin_center),
    (party_get_slot, reg4, "p_main_party", slot_sof_relief_spawned_flag),
    (party_get_slot, reg5, "p_main_party", slot_sof_relief_lord_helper),
    (try_begin),
      (eq, reg0, 1),
      (eq, reg4, 0),
      (str_store_string, s0, "@Columna_de_socorro_en_camino:_{reg2}_hombres_(llegada_en_{reg1}s)."),
    (else_try),
      (eq, reg4, 1),
      (str_store_string, s0, "@Los_refuerzos_de_socorro_ya_entraron_al_campo_de_batalla."),
    (else_try),
      (str_store_string, s0, "@Sin_solicitud_de_socorro_activa."),
    (end_try),
  ]),

  # -------------------------------------------------------------------------
  # 3. API DE ACCIONES TÁCTICAS (SEGMENTOS 1–8 DE RUEDA RADIAL + CAMPAÑA)
  # -------------------------------------------------------------------------

  # script_sof_battles_do_order_formation  [Segmento 1]
  # Input: param1 = mode (SOF_TACTIC_LA_BOITE / WEDGE / SHIELDWALL / STANDARD)
  #        param2 = division (-1 = todas, 0..8 = especifica)
  # Output: reg0=1 exito, s0=confirmacion
  ("sof_battles_do_order_formation",
  [
    (store_script_param_1, ":mode"),
    (store_script_param_2, ":div"),
    (party_set_slot, "p_main_party", slot_sof_party_tactic_mode, ":mode"),
    (assign, ":target_div", grc_everyone),
    (try_begin),
      (is_between, ":div", 0, 9),
      (assign, ":target_div", ":div"),
    (end_try),

    (try_begin),
      (eq, ":mode", SOF_TACTIC_LA_BOITE),
      # La Boîte (Arsuf 1191): infantería cerrada, tiradores dentro, caballería en reserva, div 3 retaguardia
      (team_give_order, "$fplayer_team_no", grc_infantry, mordr_hold),
      (team_give_order, "$fplayer_team_no", grc_infantry, mordr_stand_closer),
      (team_give_order, "$fplayer_team_no", grc_infantry, mordr_form_3_row),
      (team_give_order, "$fplayer_team_no", grc_archers, mordr_hold),
      (team_give_order, "$fplayer_team_no", grc_archers, mordr_form_2_row),
      (team_give_order, "$fplayer_team_no", grc_cavalry, mordr_hold),
      (team_give_order, "$fplayer_team_no", 3, mordr_stand_ground),
      (assign, "$g_sof_battle_rearguard_div", 3),
      (str_store_string, s0, "@Formacion_La_Boite_adoptada:_caja_de_infanteria,_tiradores_dentro_y_caballeria_en_reserva."),
    (else_try),
      (eq, ":mode", SOF_TACTIC_WEDGE),
      (team_give_order, "$fplayer_team_no", ":target_div", mordr_stand_closer),
      (team_give_order, "$fplayer_team_no", ":target_div", mordr_follow),
      (str_store_string, s0, "@Formacion_en_Cuna_ordenada_para_ruptura_de_linea."),
    (else_try),
      (eq, ":mode", SOF_TACTIC_SHIELDWALL),
      (team_give_order, "$fplayer_team_no", ":target_div", mordr_hold),
      (team_give_order, "$fplayer_team_no", ":target_div", mordr_stand_closer),
      (team_give_order, "$fplayer_team_no", ":target_div", mordr_form_2_row),
      (str_store_string, s0, "@Muro_de_Escudos_cerrado."),
    (else_try),
      (team_give_order, "$fplayer_team_no", ":target_div", mordr_spread_out),
      (str_store_string, s0, "@Formacion_estandar_restablecida."),
    (end_try),
    (display_message, "@{s0}", 0xFFE6C88A),
    (assign, reg0, 1),
  ]),

  # script_sof_battles_do_order_spearwall  [Segmento 2]
  # Input: param1 = enable (1=plantar lanzas, 0=levantar), param2 = division (-1=todas)
  # Output: reg0=1 exito, s0=confirmacion
  ("sof_battles_do_order_spearwall",
  [
    (store_script_param_1, ":enable"),
    (store_script_param_2, ":div"),
    (set_fixed_point_multiplier, 100),
    (try_begin),
      (is_between, ":div", 0, 9),
      (team_set_order_listener, "$fplayer_team_no", ":div"),
    (else_try),
      (team_set_order_listener, "$fplayer_team_no", grc_infantry),
    (end_try),
    (call_script, "script_order_sp_brace_begin_end", ":enable", "$fplayer_team_no"),
    (team_set_order_listener, "$fplayer_team_no", -1),
    (try_begin),
      (eq, ":enable", 1),
      (party_set_slot, "p_main_party", slot_sof_party_tactic_mode, SOF_TACTIC_SPEARWALL),
      (str_store_string, s0, "@Muro_de_Lanzas_plantado_(astas_en_tierra_contra_caballeria)."),
    (else_try),
      (party_set_slot, "p_main_party", slot_sof_party_tactic_mode, SOF_TACTIC_STANDARD),
      (str_store_string, s0, "@Lanzas_levantadas;_infanteria_libre_para_maniobrar."),
    (end_try),
    (display_message, "@{s0}", 0xFFE6C88A),
    (assign, reg0, 1),
  ]),

  # script_sof_battles_do_order_karr_wa_farr  [Segmento 3]
  # Input: param1 = enable (1=activar, 0=detener), param2 = division (default 2=caballeria)
  # Output: reg0=estado_kwf, s0=confirmacion
  ("sof_battles_do_order_karr_wa_farr",
  [
    (store_script_param_1, ":enable"),
    (store_script_param_2, ":div"),
    (try_begin),
      (neg|is_between, ":div", 0, 9),
      (assign, ":div", grc_cavalry),
    (end_try),
    (store_add, ":kwf_slot", _TEAM_SLOT_SOF_KWF_STATE_BASE, ":div"),
    (store_add, ":tim_slot", _TEAM_SLOT_SOF_KWF_TIMER_BASE, ":div"),
    (try_begin),
      (eq, ":enable", 1),
      (team_set_slot, "$fplayer_team_no", ":kwf_slot", SOF_KWF_APPROACH),
      (team_set_slot, "$fplayer_team_no", ":tim_slot", 0),
      (team_give_order, "$fplayer_team_no", ":div", mordr_advance),
      (team_give_order, "$fplayer_team_no", ":div", mordr_fire_at_will),
      (party_set_slot, "p_main_party", slot_sof_party_tactic_mode, SOF_TACTIC_KARR_WA_FARR),
      (assign, reg0, SOF_KWF_APPROACH),
      (str_store_string, s0, "@Karr_wa-Farr_iniciado:_aproximacion,_carga_breve_y_retirada_fingida."),
    (else_try),
      (team_set_slot, "$fplayer_team_no", ":kwf_slot", SOF_KWF_IDLE),
      (team_set_slot, "$fplayer_team_no", ":tim_slot", 0),
      (team_give_order, "$fplayer_team_no", ":div", mordr_follow),
      (assign, reg0, SOF_KWF_IDLE),
      (str_store_string, s0, "@Karr_wa-Farr_detenido;_caballeria_en_seguimiento."),
    (end_try),
    (display_message, "@{s0}", 0xFFE6C88A),
  ]),

  # script_sof_battles_do_order_volley  [Segmento 4]
  # Input: param1 = mode (0=off, 1=Salva Masiva, 2=Fuego Alterno Jaffa)
  #        param2 = division (default 1=tiradores)
  # Output: reg0=mode, s0=confirmacion
  ("sof_battles_do_order_volley",
  [
    (store_script_param_1, ":mode"),
    (store_script_param_2, ":div"),
    (try_begin),
      (neg|is_between, ":div", 0, 9),
      (assign, ":div", grc_archers),
    (end_try),
    (store_add, ":vol_slot", _TEAM_SLOT_SOF_VOLLEY_MODE_BASE, ":div"),
    (team_set_slot, "$fplayer_team_no", ":vol_slot", ":mode"),
    (try_begin),
      (eq, ":mode", 1),
      (team_give_order, "$fplayer_team_no", ":div", mordr_hold),
      (team_give_order, "$fplayer_team_no", ":div", mordr_fire_at_my_command),
      (party_set_slot, "p_main_party", slot_sof_party_tactic_mode, SOF_TACTIC_VOLLEY_MASS),
      (str_store_string, s0, "@Lluvia_de_flechas:_Salva_Masiva_sincronizada_(>=75%_listos)."),
    (else_try),
      (eq, ":mode", 2),
      (team_give_order, "$fplayer_team_no", ":div", mordr_hold),
      (team_give_order, "$fplayer_team_no", ":div", mordr_fire_at_my_command),
      (party_set_slot, "p_main_party", slot_sof_party_tactic_mode, SOF_TACTIC_VOLLEY_ALT),
      (str_store_string, s0, "@Lluvia_de_flechas:_Fuego_Alterno_estilo_Jaffa_activado."),
    (else_try),
      (team_give_order, "$fplayer_team_no", ":div", mordr_fire_at_will),
      (party_set_slot, "p_main_party", slot_sof_party_tactic_mode, SOF_TACTIC_STANDARD),
      (str_store_string, s0, "@Fuego_a_discrecion_restablecido."),
    (end_try),
    (display_message, "@{s0}", 0xFFE6C88A),
    (assign, reg0, ":mode"),
  ]),

  # script_sof_battles_do_quick_split  [Segmento 5]
  # Input: param1 = preset (1=Retaguardia div 3, 2=Flanco div 4, 3=Equipos Ballesta A/B div 1 y 5)
  # Output: reg0=reassigned_count, s0=confirmacion
  ("sof_battles_do_quick_split",
  [
    (store_script_param_1, ":preset"),
    (assign, ":reassigned", 0),
    (assign, ":parity", 0),
    (try_for_agents, ":agent"),
      (agent_is_alive, ":agent"),
      (agent_is_human, ":agent"),
      (agent_is_non_player, ":agent"),
      (agent_get_team, ":tm", ":agent"),
      (eq, ":tm", "$fplayer_team_no"),
      (agent_get_division, ":adiv", ":agent"),
      (try_begin),
        (eq, ":preset", 1),
        (eq, ":adiv", grc_infantry),
        (val_add, ":parity", 1),
        (store_mod, ":rem", ":parity", 3),
        (eq, ":rem", 0),
        (agent_set_division, ":agent", 3),
        (val_add, ":reassigned", 1),
      (else_try),
        (eq, ":preset", 2),
        (this_or_next|eq, ":adiv", grc_infantry),
        (eq, ":adiv", grc_cavalry),
        (val_add, ":parity", 1),
        (store_mod, ":rem", ":parity", 3),
        (eq, ":rem", 0),
        (agent_set_division, ":agent", 4),
        (val_add, ":reassigned", 1),
      (else_try),
        (eq, ":preset", 3),
        (eq, ":adiv", grc_archers),
        (val_add, ":parity", 1),
        (store_mod, ":rem", ":parity", 2),
        (eq, ":rem", 0),
        (agent_set_division, ":agent", 5),
        (val_add, ":reassigned", 1),
      (end_try),
    (end_try),
    (assign, reg0, ":reassigned"),
    (try_begin),
      (eq, ":preset", 1),
      (assign, "$g_sof_battle_rearguard_div", 3),
      (str_store_string, s0, "@Division_rapida:_Retaguardia_(Div_3)_formada_con_{reg0}_soldados."),
    (else_try),
      (eq, ":preset", 2),
      (str_store_string, s0, "@Division_rapida:_Destacamento_de_Flanco_(Div_4)_con_{reg0}_soldados."),
    (else_try),
      (str_store_string, s0, "@Division_rapida:_Equipos_de_Ballesta_A/B_(Div_1_y_5,_repartidos_{reg0})."),
    (end_try),
    (display_message, "@{s0}", 0xFFE6C88A),
  ]),

  # script_sof_battles_do_tactical_retreat  [Segmento 6]
  # Input: param1 = rearguard_div (0..8; si -1 usa div 3 o infantería 0)
  # Output: reg0=rearguard_div, s0=confirmacion
  ("sof_battles_do_tactical_retreat",
  [
    (store_script_param_1, ":rear_div"),
    (try_begin),
      (neg|is_between, ":rear_div", 0, 9),
      (assign, ":rear_div", 3),
    (end_try),
    (assign, "$g_sof_battle_rearguard_div", ":rear_div"),
    (party_set_slot, "p_main_party", slot_sof_party_tactic_mode, SOF_TACTIC_REARGUARD),
    (try_for_range, ":d", 0, 9),
      (try_begin),
        (eq, ":d", ":rear_div"),
        (team_give_order, "$fplayer_team_no", ":d", mordr_stand_ground),
        (team_give_order, "$fplayer_team_no", ":d", mordr_stand_closer),
      (else_try),
        (team_give_order, "$fplayer_team_no", ":d", mordr_retreat),
      (end_try),
    (end_try),
    (assign, reg0, ":rear_div"),
    (str_store_string, s0, "@Retirada_ordenada:_Div_{reg0}_sostiene_retaguardia_mientras_el_grueso_evacua."),
    (display_message, "@{s0}", 0xFFE6C88A),
  ]),

  # script_sof_battles_do_drop_baggage  [Segmento 6 - Mapa]
  # Sacrifica parte del bagaje/oro para distraer perseguidores y ganar margen de escape.
  # Output: reg0=1 exito / 0 cooldown o sin fondos, s0=mensaje
  ("sof_battles_do_drop_baggage",
  [
    (store_current_hours, ":now"),
    (party_get_slot, ":last_drop", "p_main_party", slot_sof_party_baggage_dropped),
    (store_sub, ":elapsed", ":now", ":last_drop"),
    (try_begin),
      (gt, ":last_drop", 0),
      (lt, ":elapsed", 24),
      (assign, reg0, 0),
      (str_store_string, s0, "@Ya_soltaste_el_bagaje_recientemente;_espera_a_reabastecerte."),
    (else_try),
      (store_troop_gold, ":gold", "trp_player"),
      (store_div, ":cost", ":gold", 10),
      (val_clamp, ":cost", 50, 400),
      (try_begin),
        (ge, ":gold", ":cost"),
        (troop_remove_gold, "trp_player", ":cost"),
      (end_try),
      (party_set_slot, "p_main_party", slot_sof_party_baggage_dropped, ":now"),
      (party_get_slot, ":forage", "p_main_party", slot_sof_party_forage),
      (val_sub, ":forage", 15),
      (val_max, ":forage", 0),
      (party_set_slot, "p_main_party", slot_sof_party_forage, ":forage"),
      (assign, reg1, ":cost"),
      (assign, reg0, 1),
      (str_store_string, s0, "@Bagaje_soltado_({reg1}d_y_viveres):_los_perseguidores_se_detienen_a_saquearlo."),
    (end_try),
    (display_message, "@{s0}", 0xFFD4953A),
  ]),

  # script_sof_battles_do_seek_fortress_refuge  [Segmento 6 - Mapa]
  # Busca una fortaleza/castillo/ciudad aliada a distancia <= 8 y repliega la hueste.
  # Output: reg0=center_id (0 si no hay ninguno <= 8), s0=mensaje
  ("sof_battles_do_seek_fortress_refuge",
  [
    (assign, ":best_center", 0),
    (assign, ":best_dist", 9),
    (try_for_range, ":center", "p_town_1", "p_village_1"),
      (gt, ":center", 0),
      (party_is_active, ":center"),
      (store_faction_of_party, ":cfac", ":center"),
      (store_relation, ":rel", ":cfac", "fac_player_faction"),
      (ge, ":rel", 0),
      (store_distance_to_party_from_party, ":dist", "p_main_party", ":center"),
      (le, ":dist", 8),
      (lt, ":dist", ":best_dist"),
      (assign, ":best_dist", ":dist"),
      (assign, ":best_center", ":center"),
    (end_try),
    (try_begin),
      (gt, ":best_center", 0),
      (party_relocate_near_party, "p_main_party", ":best_center", 1),
      (str_store_party_name, s1, ":best_center"),
      (assign, reg0, ":best_center"),
      (str_store_string, s0, "@Hueste_replegada_bajo_los_muros_de_{s1}."),
    (else_try),
      (assign, reg0, 0),
      (str_store_string, s0, "@No_hay_ninguna_fortaleza_aliada_a_alcance_de_refugio_(<=8)."),
    (end_try),
    (display_message, "@{s0}", 0xFFE6C88A),
  ]),

  # script_sof_battles_do_request_relief  [Segmento 7]
  # Input: param1 = source_mode (0=castillo/ciudad propia/aliada, 1=nobles cercanos)
  # Output: reg0=1 exito / 0 sin respuesta, reg1=efectivos, reg2=eta_s, s0=mensaje
  ("sof_battles_do_request_relief",
  [
    (store_script_param_1, ":mode"),
    (assign, reg0, 0),
    (assign, reg1, 0),
    (assign, reg2, 0),
    (try_begin),
      (eq, ":mode", 0),
      # Buscar fortaleza aliada cercana con guarnición > 25
      (assign, ":best_center", 0),
      (assign, ":best_dist", 25),
      (try_for_range, ":center", "p_town_1", "p_village_1"),
        (gt, ":center", 0),
        (party_is_active, ":center"),
        (store_faction_of_party, ":cfac", ":center"),
        (this_or_next|eq, ":cfac", "$players_kingdom"),
        (eq, ":cfac", "fac_player_supporters_faction"),
        (party_get_num_companions, ":gar", ":center"),
        (ge, ":gar", 25),
        (store_distance_to_party_from_party, ":dist", "p_main_party", ":center"),
        (lt, ":dist", ":best_dist"),
        (assign, ":best_dist", ":dist"),
        (assign, ":best_center", ":center"),
      (end_try),
      (try_begin),
        (gt, ":best_center", 0),
        (party_get_num_companions, ":gar", ":best_center"),
        (store_sub, ":send_n", ":gar", 20),
        (val_clamp, ":send_n", 8, 35),
        (store_mul, ":eta", ":best_dist", 2),
        (val_clamp, ":eta", 20, 60),
        (party_set_slot, "p_main_party", slot_sof_relief_origin_center, ":best_center"),
        (party_set_slot, "p_main_party", slot_sof_relief_target_party, "p_main_party"),
        (party_set_slot, "p_main_party", slot_sof_relief_troop_count, ":send_n"),
        (party_set_slot, "p_main_party", slot_sof_relief_eta_seconds, ":eta"),
        (party_set_slot, "p_main_party", slot_sof_relief_active_flag, 1),
        (party_set_slot, "p_main_party", slot_sof_relief_spawned_flag, 0),
        # Despachar columna visible en el mapa (si estamos en mapa)
        (set_spawn_radius, 1),
        (spawn_around_party, ":best_center", "pt_sof_pool_relief_column"),
        (assign, ":col_party", reg0),
        (try_begin),
          (gt, ":col_party", 0),
          (party_is_active, ":col_party"),
          (store_faction_of_party, ":cfac", ":best_center"),
          (party_set_faction, ":col_party", ":cfac"),
          (party_set_ai_behavior, ":col_party", ai_bhvr_escort_party),
          (party_set_ai_object, ":col_party", "p_main_party"),
          (party_set_slot, ":col_party", slot_sof_relief_origin_center, ":best_center"),
          (party_set_slot, ":col_party", slot_sof_relief_target_party, "p_main_party"),
        (end_try),
        (str_store_party_name, s1, ":best_center"),
        (assign, reg0, 1),
        (assign, reg1, ":send_n"),
        (assign, reg2, ":eta"),
        (str_store_string, s0, "@Emisario_despachado_a_{s1}:_columna_de_{reg1}_hombres_llegara_en_{reg2}s."),
      (else_try),
        (str_store_string, s0, "@Ninguna_fortaleza_aliada_cercana_dispone_de_guarnicion_para_socorro."),
      (end_try),
    (else_try),
      # Llamada urgente a señores amigos cercanos
      (assign, ":helper_lord", 0),
      (try_for_range, ":lord", "trp_kingdom_1_lord", "trp_knight_1_1_wife"),
        (eq, ":helper_lord", 0),
        (troop_get_slot, ":lparty", ":lord", 10),
        (gt, ":lparty", 0),
        (party_is_active, ":lparty"),
        (store_distance_to_party_from_party, ":ldist", "p_main_party", ":lparty"),
        (le, ":ldist", 20),
        (call_script, "script_troop_get_player_relation", ":lord"),
        (ge, reg0, 10),
        (assign, ":helper_lord", ":lord"),
      (end_try),
      (try_begin),
        (gt, ":helper_lord", 0),
        (party_set_slot, "p_main_party", slot_sof_relief_lord_helper, ":helper_lord"),
        (party_set_slot, "p_main_party", slot_sof_relief_troop_count, 20),
        (party_set_slot, "p_main_party", slot_sof_relief_eta_seconds, 30),
        (party_set_slot, "p_main_party", slot_sof_relief_active_flag, 1),
        (party_set_slot, "p_main_party", slot_sof_relief_spawned_flag, 0),
        (str_store_troop_name, s1, ":helper_lord"),
        (assign, reg0, 1),
        (assign, reg1, 20),
        (assign, reg2, 30),
        (str_store_string, s0, "@{s1}_responde_a_tu_cuerno_de_socorro_y_acude_en_{reg2}s."),
      (else_try),
        (str_store_string, s0, "@Ningun_senor_amigo_cercano_(rel>=10)_puede_acudir_al_socorro."),
      (end_try),
    (end_try),
    (display_message, "@{s0}", 0xFFE6C88A),
  ]),

  # script_sof_battles_do_parley_or_rally  [Segmento 8]
  # Input: param1 = action_mode
  #   0 = Grito de guerra funcional (N) con aura de moral e intimidación
  #   1 = Verificar/izar estandarte y aura de moral
  #   2 = Parlamento previo (paso seguro por Persuasión/Honor)
  #   3 = Duelo de campeones (mt_duel_with_lord)
  # Output: reg0=resultado(1 exito), s0=mensaje
  ("sof_battles_do_parley_or_rally",
  [
    (store_script_param_1, ":action"),
    (assign, reg0, 0),
    (try_begin),
      (eq, ":action", 0),
      # Grito de guerra funcional (N)
      (store_mission_timer_a, ":tnow"),
      (try_begin),
        (lt, ":tnow", "$g_sof_battle_warcry_cd"),
        (str_store_string, s0, "@Tu_voz_aun_se_recupera_del_ultimo_grito_de_guerra."),
      (else_try),
        (store_add, "$g_sof_battle_warcry_cd", ":tnow", 25),
        (get_player_agent_no, ":pagent"),
        (try_begin),
          (ge, ":pagent", 0),
          (agent_is_alive, ":pagent"),
          (agent_play_sound, ":pagent", "snd_man_yell"),
          (agent_get_position, pos1, ":pagent"),
          (try_for_agents, ":ag"),
            (agent_is_alive, ":ag"),
            (agent_is_human, ":ag"),
            (agent_get_position, pos2, ":ag"),
            (get_distance_between_positions, ":d", pos1, pos2),
            (le, ":d", 1800),
            (try_begin),
              (agent_is_ally, ":ag"),
              (agent_stop_running_away, ":ag"),
              (agent_set_damage_modifier, ":ag", 112),
            (else_try),
              (agent_set_accuracy_modifier, ":ag", 85),
            (end_try),
          (end_try),
        (end_try),
        (assign, reg0, 1),
        (str_store_string, s0, "@Grito_de_guerra:_los_aliados_cobran_coraje_y_el_enemigo_vacila."),
      (end_try),
    (else_try),
      (eq, ":action", 1),
      # Estandarte (Gonfalón / Sanjak)
      (try_begin),
        (eq, "$g_sof_battle_banner_alive", 1),
        (party_set_slot, "p_main_party", slot_sof_relic_morale_aura, 10),
        (assign, reg0, 1),
        (str_store_string, s0, "@Tu_estandarte_ondea_alto:_aura_de_cohesion_activa_(+10_moral)."),
      (else_try),
        (party_set_slot, "p_main_party", slot_sof_relic_morale_aura, 0),
        (str_store_string, s0, "@El_portaestandarte_ha_caido;_defiende_la_linea."),
      (end_try),
    (else_try),
      (eq, ":action", 2),
      # Parlamento previo (paso seguro)
      (store_skill_level, ":pers", "skl_persuasion", "trp_player"),
      (try_begin),
        (ge, ":pers", 3),
        (assign, reg0, 1),
        (str_store_string, s0, "@Parlamento_exitoso:_el_caudillo_rival_acepta_paso_seguro_bajo_tregua."),
      (else_try),
        (assign, reg0, 0),
        (str_store_string, s0, "@El_rival_rechaza_el_parlamento_(requiere_Persuasion_>=_3)."),
      (end_try),
    (else_try),
      (eq, ":action", 3),
      # Duelo de campeones frente a ambos ejércitos
      (troop_get_slot, ":duels", "trp_player", slot_sof_battle_chronicle_duels),
      (val_add, ":duels", 1),
      (troop_set_slot, "trp_player", slot_sof_battle_chronicle_duels, ":duels"),
      (assign, reg0, 1),
      (str_store_string, s0, "@Desafio_a_duelo_de_campeones_lanzado:_la_moral_enemiga_tiembla."),
    (end_try),
    (display_message, "@{s0}", 0xFFE6C88A),
  ]),

  # script_sof_battles_do_call_mount  [Atajo M mejorado]
  # Rastrea dinámicamente la montura propia (compatible con Change Commander / Auxiliary).
  # Output: reg0=1 montura llamada / 0 sin montura viva, s0=mensaje
  ("sof_battles_do_call_mount",
  [
    (assign, reg0, 0),
    (get_player_agent_no, ":pagent"),
    (try_begin),
      (ge, ":pagent", 0),
      (agent_is_alive, ":pagent"),
      (agent_get_horse, ":cur_h", ":pagent"),
      (try_begin),
        (ge, ":cur_h", 0),
        (assign, "$g_sof_battle_player_mount", ":cur_h"),
        (str_store_string, s0, "@Ya_estas_montado_en_tu_corcel."),
      (else_try),
        (agent_get_position, pos1, ":pagent"),
        # Si la montura rastreada murió o no existe, buscar caballo aliado libre más cercano
        (assign, ":mount", "$g_sof_battle_player_mount"),
        (try_begin),
          (this_or_next|lt, ":mount", 0),
          (neg|agent_is_alive, ":mount"),
          (assign, ":mount", -1),
          (assign, ":best_d", 6000),
          (try_for_agents, ":ag"),
            (agent_is_alive, ":ag"),
            (neg|agent_is_human, ":ag"),
            (agent_get_rider, ":rid", ":ag"),
            (lt, ":rid", 0),
            (agent_get_position, pos2, ":ag"),
            (get_distance_between_positions, ":d", pos1, pos2),
            (lt, ":d", ":best_d"),
            (assign, ":best_d", ":d"),
            (assign, ":mount", ":ag"),
          (end_try),
          (assign, "$g_sof_battle_player_mount", ":mount"),
        (end_try),
        (try_begin),
          (ge, ":mount", 0),
          (agent_is_alive, ":mount"),
          (agent_set_scripted_destination, ":mount", pos1, 1, 0),
          (assign, reg0, 1),
          (str_store_string, s0, "@Silbas_y_tu_corcel_acude_a_tu_posicion."),
        (else_try),
          (str_store_string, s0, "@No_hay_ninguna_montura_disponible_al_alcance."),
        (end_try),
      (end_try),
    (end_try),
    (display_message, "@{s0}", 0xFFE6C88A),
  ]),

  # -------------------------------------------------------------------------
  # 4. DOCTRINAS, GUÍAS, SUMINISTROS, SCOUTING, CONSEJO, NÉMESIS Y CRÓNICA
  # -------------------------------------------------------------------------

  # script_sof_battles_do_set_doctrine
  # Input: param1 = doctrine_id (0..4)
  # Output: reg0=doctrine_id, s0=nombre
  ("sof_battles_do_set_doctrine",
  [
    (store_script_param_1, ":doc_id"),
    (val_clamp, ":doc_id", SOF_DOCTRINE_NONE, SOF_DOCTRINE_LIGHT_AMBUSH),
    (party_set_slot, "p_main_party", slot_sof_party_doctrine, ":doc_id"),
    (call_script, "script_sof_battles_get_doctrine_info"),
    (display_message, "@Doctrina_de_campamento_actualizada:_{s0}.", 0xFFE6C88A),
  ]),

  # script_sof_battles_do_hire_guide
  # Input: param1 = guide_type (1=Beduino 250d, 2=Turcopolo 300d, 0=despedir)
  # Output: reg0=1 exito / 0 sin oro, s0=mensaje
  ("sof_battles_do_hire_guide",
  [
    (store_script_param_1, ":gtype"),
    (assign, reg0, 0),
    (try_begin),
      (eq, ":gtype", SOF_GUIDE_NONE),
      (party_set_slot, "p_main_party", slot_sof_party_guide_type, SOF_GUIDE_NONE),
      (assign, reg0, 1),
      (str_store_string, s0, "@Has_despedido_a_tu_guia_de_campana."),
    (else_try),
      (assign, ":cost", 250),
      (try_begin),
        (eq, ":gtype", SOF_GUIDE_TURCOPOLE),
        (assign, ":cost", 300),
      (end_try),
      (store_troop_gold, ":gold", "trp_player"),
      (try_begin),
        (ge, ":gold", ":cost"),
        (troop_remove_gold, "trp_player", ":cost"),
        (party_set_slot, "p_main_party", slot_sof_party_guide_type, ":gtype"),
        (assign, reg0, 1),
        (try_begin),
          (eq, ":gtype", SOF_GUIDE_BEDOUIN),
          (str_store_string, s0, "@Guia_beduino_contratado:_atajos_en_arena,_oasis_y_-40%_consumo_de_agua."),
        (else_try),
          (str_store_string, s0, "@Explorador_turcopolo_contratado:_alerta_de_emboscadas_y_scouting_avanzado."),
        (end_try),
      (else_try),
        (assign, reg1, ":cost"),
        (str_store_string, s0, "@Necesitas_{reg1}_denares_para_contratar_este_guia."),
      (end_try),
    (end_try),
    (display_message, "@{s0}", 0xFFE6C88A),
  ]),

  # script_sof_battles_do_resupply
  # Recarga agua y forraje en ciudad, oasis o río.
  # Output: reg0=agua, reg1=forraje, s0=mensaje
  ("sof_battles_do_resupply",
  [
    (party_set_slot, "p_main_party", slot_sof_party_water, 100),
    (party_set_slot, "p_main_party", slot_sof_party_forage, 100),
    (party_set_slot, "p_main_party", slot_sof_party_heat_attrition, 0),
    (assign, reg0, 100),
    (assign, reg1, 100),
    (str_store_string, s0, "@Odres_de_agua_y_forraje_reabastecidos_al_100%."),
    (display_message, "@{s0}", 0xFF3FA36C),
  ]),

  # script_sof_battles_do_scout_enemy
  # Input: param1 = target_party (0 usa $g_encountered_party)
  # Output: reg0=intel_level, reg1=enemy_size, reg2=terrain_code, s0=informe
  ("sof_battles_do_scout_enemy",
  [
    (store_script_param_1, ":target_party"),
    (store_skill_level, ":spotting", "skl_spotting", "trp_player"),
    (party_get_slot, ":guide", "p_main_party", slot_sof_party_guide_type),
    (assign, ":intel", 1),
    (try_begin),
      (ge, ":spotting", 4),
      (val_add, ":intel", 1),
    (end_try),
    (try_begin),
      (eq, ":guide", SOF_GUIDE_TURCOPOLE),
      (val_add, ":intel", 1),
    (end_try),
    (party_set_slot, "p_main_party", slot_sof_party_scouting_intel, ":intel"),
    (call_script, "script_sof_battles_get_scouting_report", ":target_party"),
    (display_message, "@{s0}", 0xFFE6C88A),
  ]),

  # script_sof_battles_do_assign_war_council_role
  # Input: param1 = lord_troop, param2 = role_id (1..4)
  # Output: reg0=1 exito / 0 sin partida activa, s0=mensaje
  ("sof_battles_do_assign_war_council_role",
  [
    (store_script_param_1, ":lord_trp"),
    (store_script_param_2, ":role_id"),
    (val_clamp, ":role_id", SOF_WAR_ROLE_NONE, SOF_WAR_ROLE_SCREEN),
    (troop_get_slot, ":lparty", ":lord_trp", 10),
    (assign, reg0, 0),
    (try_begin),
      (gt, ":lparty", 0),
      (party_is_active, ":lparty"),
      (party_set_slot, ":lparty", slot_sof_party_war_role, ":role_id"),
      (assign, reg0, 1),
      (str_store_troop_name, s1, ":lord_trp"),
      (try_begin),
        (eq, ":role_id", SOF_WAR_ROLE_VANGUARD),
        (str_store_string, s0, "@Consejo_de_Guerra:_{s1}_asignado_a_Vanguardia."),
      (else_try),
        (eq, ":role_id", SOF_WAR_ROLE_FORAGE),
        (str_store_string, s0, "@Consejo_de_Guerra:_{s1}_asignado_a_Forrajeo_y_Suministros."),
      (else_try),
        (eq, ":role_id", SOF_WAR_ROLE_RESERVE),
        (str_store_string, s0, "@Consejo_de_Guerra:_{s1}_asignado_a_Reserva_de_Asedio."),
      (else_try),
        (str_store_string, s0, "@Consejo_de_Guerra:_{s1}_asignado_a_Pantalla_de_Flancos."),
      (end_try),
    (else_try),
      (str_store_string, s0, "@Ese_senor_no_dirige_una_hueste_activa_en_campana."),
    (end_try),
    (display_message, "@{s0}", 0xFFE6C88A),
  ]),

  # script_sof_battles_do_record_battle_outcome
  # Input: param1 = victory_flag (1=victoria jugador, 0=derrota), param2 = nemesis_index (0..23)
  # Actualiza Crónica Militar, Veteranos Nombrados y evolución de Némesis.
  # Output: reg0=victorias_totales, reg1=veteranos_rango, reg2=nemesis_epithet_id, s0=resumen
  ("sof_battles_do_record_battle_outcome",
  [
    (store_script_param_1, ":victory"),
    (store_script_param_2, ":nem_idx"),
    (val_clamp, ":nem_idx", 0, 24),
    (store_add, ":nem_trp", "trp_sof_pool_nemesis_01", ":nem_idx"),
    (troop_set_slot, ":nem_trp", slot_sof_nemesis_state, 1),

    (try_begin),
      (eq, ":victory", 1),
      (troop_get_slot, ":wins", "trp_player", slot_sof_battle_chronicle_wins),
      (val_add, ":wins", 1),
      (troop_set_slot, "trp_player", slot_sof_battle_chronicle_wins, ":wins"),

      # Progresión de veteranos nombrados
      (troop_get_slot, ":vrank", "trp_player", slot_sof_battle_veteran_rank),
      (val_add, ":vrank", 1),
      (troop_set_slot, "trp_player", slot_sof_battle_veteran_rank, ":vrank"),

      # Némesis recuerda su derrota, gana cicatriz y busca revancha
      (troop_get_slot, ":nloss", ":nem_trp", slot_sof_nemesis_losses_vs_player),
      (val_add, ":nloss", 1),
      (troop_set_slot, ":nem_trp", slot_sof_nemesis_losses_vs_player, ":nloss"),
      (troop_get_slot, ":scars", ":nem_trp", slot_sof_nemesis_scar_flags),
      (val_add, ":scars", 1),
      (troop_set_slot, ":nem_trp", slot_sof_nemesis_scar_flags, ":scars"),
      (troop_set_slot, ":nem_trp", slot_sof_nemesis_epithet_id, ":scars"),
      (troop_get_slot, ":worthy", ":nem_trp", slot_sof_worthy_enemy_score),
      (val_add, ":worthy", 15),
      (troop_set_slot, ":nem_trp", slot_sof_worthy_enemy_score, ":worthy"),

      (assign, reg0, ":wins"),
      (assign, reg1, ":vrank"),
      (assign, reg2, ":scars"),
      (str_store_string, s0, "@Cronica:_Victoria_#{reg0}_registrada;_veteranos_curtidos_y_Nemesis_cicatrizado."),
    (else_try),
      # Némesis gana prestigio y cicatriz de triunfo
      (troop_get_slot, ":nwins", ":nem_trp", slot_sof_nemesis_wins_vs_player),
      (val_add, ":nwins", 1),
      (troop_set_slot, ":nem_trp", slot_sof_nemesis_wins_vs_player, ":nwins"),
      (troop_set_slot, ":nem_trp", slot_sof_nemesis_epithet_id, 2),
      (troop_get_slot, reg0, "trp_player", slot_sof_battle_chronicle_wins),
      (troop_get_slot, reg1, "trp_player", slot_sof_battle_veteran_rank),
      (assign, reg2, 2),
      (str_store_string, s0, "@Cronica:_tu_Nemesis_se_engrandece_tras_el_choque_y_reune_seguidores."),
    (end_try),

    # Limpiar flags de socorro de la batalla concluida
    (party_set_slot, "p_main_party", slot_sof_relief_active_flag, 0),
    (party_set_slot, "p_main_party", slot_sof_relief_spawned_flag, 0),
    (party_set_slot, "p_main_party", slot_sof_relief_eta_seconds, 0),
    (party_set_slot, "p_main_party", slot_sof_party_scouting_intel, 0),
  ]),

  # -------------------------------------------------------------------------
  # 5. TICKS DE CAMPAÑA Y DE BATALLA EN VIVO
  # -------------------------------------------------------------------------

  # script_sof_battles_do_tick_campaign_climate_and_supplies
  # Ejecutado cada 6h en el mapa de campaña.
  ("sof_battles_do_tick_campaign_climate_and_supplies",
  [
    # 1) Clima del Levante según hora solar y probabilidad de khamsin
    (store_time_of_day, ":hour"),
    (store_random_in_range, ":roll", 0, 100),
    (try_begin),
      (lt, ":roll", 10),
      (party_set_slot, "p_main_party", slot_sof_party_weather_state, SOF_WEATHER_KHAMSIN),
    (else_try),
      (this_or_next|ge, ":hour", 20),
      (lt, ":hour", 6),
      (party_set_slot, "p_main_party", slot_sof_party_weather_state, SOF_WEATHER_NIGHT),
    (else_try),
      (is_between, ":hour", 11, 16),
      (party_set_slot, "p_main_party", slot_sof_party_weather_state, SOF_WEATHER_NOON_HEAT),
    (else_try),
      (party_set_slot, "p_main_party", slot_sof_party_weather_state, SOF_WEATHER_CLEAR),
    (end_try),

    # 2) Terreno táctico actual (desierto / wadi / vado / oasis)
    (party_get_current_terrain, ":terr", "p_main_party"),
    (assign, ":water_use", 4),
    (assign, ":forage_use", 3),
    (try_begin),
      (this_or_next|eq, ":terr", rt_desert),
      (eq, ":terr", rt_desert_forest),
      (assign, ":water_use", 9),
      (assign, ":forage_use", 6),
      (party_set_slot, "p_main_party", slot_sof_party_terrain_ambush, SOF_TERRAIN_WADI_AMBUSH),
    (else_try),
      (this_or_next|eq, ":terr", rt_bridge),
      (eq, ":terr", rt_river),
      (party_set_slot, "p_main_party", slot_sof_party_terrain_ambush, SOF_TERRAIN_RIVER_FORD),
      (assign, ":water_use", 0),
    (else_try),
      (party_set_slot, "p_main_party", slot_sof_party_terrain_ambush, SOF_TERRAIN_OPEN),
    (end_try),

    # 3) Mitigación por Guía Beduino o Doctrina Guerra del Desierto
    (party_get_slot, ":guide", "p_main_party", slot_sof_party_guide_type),
    (party_get_slot, ":doc", "p_main_party", slot_sof_party_doctrine),
    (try_begin),
      (this_or_next|eq, ":guide", SOF_GUIDE_BEDOUIN),
      (eq, ":doc", SOF_DOCTRINE_DESERT_WARFARE),
      (val_mul, ":water_use", 60),
      (val_div, ":water_use", 100),
    (end_try),

    # 4) Recarga automática cerca de ciudad o río
    (assign, ":near_water", 0),
    (try_begin),
      (eq, ":water_use", 0),
      (assign, ":near_water", 1),
    (else_try),
      (try_for_range, ":town", "p_town_1", "p_castle_1"),
        (eq, ":near_water", 0),
        (gt, ":town", 0),
        (party_is_active, ":town"),
        (store_distance_to_party_from_party, ":tdist", "p_main_party", ":town"),
        (le, ":tdist", 3),
        (assign, ":near_water", 1),
      (end_try),
    (end_try),

    (party_get_slot, ":water", "p_main_party", slot_sof_party_water),
    (party_get_slot, ":forage", "p_main_party", slot_sof_party_forage),
    (try_begin),
      (eq, ":near_water", 1),
      (val_add, ":water", 25),
      (val_min, ":water", 100),
      (val_add, ":forage", 15),
      (val_min, ":forage", 100),
      (party_set_slot, "p_main_party", slot_sof_party_heat_attrition, 0),
    (else_try),
      (val_sub, ":water", ":water_use"),
      (val_max, ":water", 0),
      (val_sub, ":forage", ":forage_use"),
      (val_max, ":forage", 0),
    (end_try),
    (party_set_slot, "p_main_party", slot_sof_party_water, ":water"),
    (party_set_slot, "p_main_party", slot_sof_party_forage, ":forage"),

    # 5) Desgaste en desierto si se agotan agua o forraje
    (try_begin),
      (this_or_next|le, ":water", 0),
      (le, ":forage", 0),
      (party_get_slot, ":attr", "p_main_party", slot_sof_party_heat_attrition),
      (val_add, ":attr", 1),
      (party_set_slot, "p_main_party", slot_sof_party_heat_attrition, ":attr"),
      (party_get_morale, ":mor", "p_main_party"),
      (val_sub, ":mor", 4),
      (val_max, ":mor", 0),
      (party_set_morale, "p_main_party", ":mor"),
      (call_script, "script_party_inflict_attrition", "p_main_party", 3, 1),
      (display_message, "@Alerta_de_campana:_tu_hueste_sufre_sed_y_desgaste_por_falta_de_suministros.", 0xFFC24B4B),
    (end_try),
  ]),

  # script_sof_battles_do_tick_volley_02s
  # Tick rápido de 0.2s para Salva Masiva (>=75% listos) y Fuego Alterno Jaffa.
  ("sof_battles_do_tick_volley_02s",
  [
    (val_add, "$g_sof_battle_volley_phase", 1),
    (store_mod, ":phase_mod", "$g_sof_battle_volley_phase", 10),
    (try_for_range, ":div", 0, 9),
      (store_add, ":vol_slot", _TEAM_SLOT_SOF_VOLLEY_MODE_BASE, ":div"),
      (team_get_slot, ":vmode", "$fplayer_team_no", ":vol_slot"),
      (gt, ":vmode", 0),
      # Comprobar si hay enemigos en cuerpo a cuerpo (< 350 cm) para pausar salva
      (assign, ":melee_threat", 0),
      (assign, ":ready_cnt", 0),
      (assign, ":total_cnt", 0),
      (try_for_agents, ":ag"),
        (agent_is_alive, ":ag"),
        (agent_is_human, ":ag"),
        (agent_get_team, ":tm", ":ag"),
        (eq, ":tm", "$fplayer_team_no"),
        (agent_get_division, ":adiv", ":ag"),
        (eq, ":adiv", ":div"),
        (val_add, ":total_cnt", 1),
        (agent_get_attack_action, ":act", ":ag"),
        (try_begin),
          (this_or_next|eq, ":act", 1),
          (eq, ":act", 2),
          (val_add, ":ready_cnt", 1),
        (end_try),
        (try_begin),
          (eq, ":melee_threat", 0),
          (agent_get_position, pos1, ":ag"),
          (try_for_agents, ":en"),
            (eq, ":melee_threat", 0),
            (agent_is_alive, ":en"),
            (agent_is_human, ":en"),
            (neg|agent_is_ally, ":en"),
            (agent_get_position, pos2, ":en"),
            (get_distance_between_positions, ":d", pos1, pos2),
            (lt, ":d", 350),
            (assign, ":melee_threat", 1),
          (end_try),
        (end_try),
      (end_try),

      (try_begin),
        (eq, ":melee_threat", 1),
        # Enemigo encima: liberar fuego a discreción / defensa cuerpo a cuerpo
        (team_give_order, "$fplayer_team_no", ":div", mordr_fire_at_will),
        (team_set_slot, "$fplayer_team_no", ":vol_slot", 0),
      (else_try),
        (gt, ":total_cnt", 0),
        (eq, ":vmode", 1),
        # Salva Masiva: disparar cuando >= 75% listos o en ciclo de 2.0s
        (store_mul, ":pct", ":ready_cnt", 100),
        (val_div, ":pct", ":total_cnt"),
        (this_or_next|ge, ":pct", 75),
        (eq, ":phase_mod", 0),
        (team_give_order, "$fplayer_team_no", ":div", mordr_all_fire_now),
      (else_try),
        (gt, ":total_cnt", 0),
        (eq, ":vmode", 2),
        # Fuego Alterno estilo Jaffa: filas pares/impares alternando
        (store_mod, ":alt_half", ":phase_mod", 2),
        (try_begin),
          (eq, ":alt_half", 0),
          (team_give_order, "$fplayer_team_no", ":div", mordr_left_fire_now),
        (else_try),
          (team_give_order, "$fplayer_team_no", ":div", mordr_right_fire_now),
        (end_try),
      (end_try),
    (end_try),
  ]),

  # script_sof_battles_do_tick_battle_systems
  # Tick cada 2.0s en batalla: Karr wa-Farr, calor, khamsin, noche, fatiga/relevo,
  # fervor, evacuación de retaguardia (<800cm) y llegada en vivo de socorro (snd_vhorn_f).
  ("sof_battles_do_tick_battle_systems",
  [
    (set_fixed_point_multiplier, 100),
    (party_get_slot, ":weather", "p_main_party", slot_sof_party_weather_state),
    (party_get_slot, ":doc", "p_main_party", slot_sof_party_doctrine),

    # 1) Clima visual y penalizaciones de visibilidad
    (try_begin),
      (eq, ":weather", SOF_WEATHER_KHAMSIN),
      (set_fog_distance, 45, 0xC8A97E),
    (else_try),
      (eq, ":weather", SOF_WEATHER_NIGHT),
      (set_fog_distance, 60, 0x101420),
    (end_try),

    # 2) Máquina de estados Karr wa-Farr por división (0..8)
    (try_for_range, ":div", 0, 9),
      (store_add, ":kwf_slot", _TEAM_SLOT_SOF_KWF_STATE_BASE, ":div"),
      (store_add, ":tim_slot", _TEAM_SLOT_SOF_KWF_TIMER_BASE, ":div"),
      (team_get_slot, ":kstate", "$fplayer_team_no", ":kwf_slot"),
      (gt, ":kstate", SOF_KWF_IDLE),
      (team_get_slot, ":ktimer", "$fplayer_team_no", ":tim_slot"),
      (val_add, ":ktimer", 2),
      (try_begin),
        (eq, ":kstate", SOF_KWF_APPROACH),
        (ge, ":ktimer", 8),
        (team_set_slot, "$fplayer_team_no", ":kwf_slot", SOF_KWF_BRIEF_CHARGE),
        (team_set_slot, "$fplayer_team_no", ":tim_slot", 0),
        (team_give_order, "$fplayer_team_no", ":div", mordr_charge),
      (else_try),
        (eq, ":kstate", SOF_KWF_BRIEF_CHARGE),
        (ge, ":ktimer", 8),
        (team_set_slot, "$fplayer_team_no", ":kwf_slot", SOF_KWF_FEIGNED_RETREAT),
        (team_set_slot, "$fplayer_team_no", ":tim_slot", 0),
        (team_give_order, "$fplayer_team_no", ":div", mordr_fall_back),
        (team_give_order, "$fplayer_team_no", ":div", mordr_fire_at_will),
      (else_try),
        (eq, ":kstate", SOF_KWF_FEIGNED_RETREAT),
        (ge, ":ktimer", 10),
        (team_set_slot, "$fplayer_team_no", ":kwf_slot", SOF_KWF_REGROUP_COUNTER),
        (team_set_slot, "$fplayer_team_no", ":tim_slot", 0),
        (team_give_order, "$fplayer_team_no", ":div", mordr_hold),
      (else_try),
        (eq, ":kstate", SOF_KWF_REGROUP_COUNTER),
        (ge, ":ktimer", 6),
        (team_set_slot, "$fplayer_team_no", ":kwf_slot", SOF_KWF_APPROACH),
        (team_set_slot, "$fplayer_team_no", ":tim_slot", 0),
        (team_give_order, "$fplayer_team_no", ":div", mordr_advance),
      (else_try),
        (team_set_slot, "$fplayer_team_no", ":tim_slot", ":ktimer"),
      (end_try),
    (end_try),

    # 3) Fatiga, golpe de calor al mediodía, relevo de líneas y evacuación (< 800 cm borde)
    (get_scene_boundaries, pos10, pos11),
    (position_get_x, ":min_x", pos10),
    (position_get_y, ":min_y", pos10),
    (position_get_x, ":max_x", pos11),
    (position_get_y, ":max_y", pos11),
    (party_get_slot, ":tmode", "p_main_party", slot_sof_party_tactic_mode),

    (try_for_agents, ":ag"),
      (agent_is_alive, ":ag"),
      (agent_is_human, ":ag"),
      (agent_get_slot, ":fat", ":ag", _AGENT_SLOT_SOF_FATIGUE),
      (agent_get_slot, ":heavy", ":ag", _AGENT_SLOT_SOF_HEAVY_ARMOR),
      (agent_get_team, ":tm", ":ag"),
      (agent_get_division, ":adiv", ":ag"),

      # Relevo de líneas: unidades en reserva (mordr_hold) recuperan fatiga; en acción acumulan
      (team_get_movement_order, ":mord", ":tm", ":adiv"),
      (try_begin),
        (eq, ":mord", mordr_hold),
        (val_sub, ":fat", 4),
        (val_max, ":fat", 0),
      (else_try),
        (val_add, ":fat", 2),
        (try_begin),
          (eq, ":weather", SOF_WEATHER_NOON_HEAT),
          (eq, ":heavy", 1),
          (neq, ":doc", SOF_DOCTRINE_DESERT_WARFARE),
          (val_add, ":fat", 3),
        (end_try),
        (val_min, ":fat", 100),
      (end_try),
      (agent_set_slot, ":ag", _AGENT_SLOT_SOF_FATIGUE, ":fat"),

      # Aplicar modificador de velocidad y combate según fatiga y doctrina
      (assign, ":spd", 100),
      (try_begin),
        (ge, ":fat", 60),
        (store_sub, ":pen", ":fat", 50),
        (val_div, ":pen", 2),
        (val_sub, ":spd", ":pen"),
      (end_try),
      (try_begin),
        (eq, ":tm", "$fplayer_team_no"),
        (eq, ":doc", SOF_DOCTRINE_LIGHT_AMBUSH),
        (val_add, ":spd", 12),
      (end_try),
      (val_clamp, ":spd", 65, 125),
      (agent_set_speed_modifier, ":ag", ":spd"),

      # Si es el jugador, reflejar fatiga en slot para HUD
      (try_begin),
        (neg|agent_is_non_player, ":ag"),
        (troop_set_slot, "trp_player", slot_sof_battle_fatigue_score, ":fat"),
      (end_try),

      # Evacuación limpia con retaguardia (< 800 cm del borde del mapa)
      (try_begin),
        (eq, ":tmode", SOF_TACTIC_REARGUARD),
        (eq, ":tm", "$fplayer_team_no"),
        (agent_is_non_player, ":ag"),
        (neq, ":adiv", "$g_sof_battle_rearguard_div"),
        (agent_get_position, pos12, ":ag"),
        (position_get_x, ":ax", pos12),
        (position_get_y, ":ay", pos12),
        (store_sub, ":dx1", ":ax", ":min_x"),
        (store_sub, ":dx2", ":max_x", ":ax"),
        (store_sub, ":dy1", ":ay", ":min_y"),
        (store_sub, ":dy2", ":max_y", ":ay"),
        (this_or_next|lt, ":dx1", 800),
        (this_or_next|lt, ":dx2", 800),
        (this_or_next|lt, ":dy1", 800),
        (lt, ":dy2", 800),
        (agent_fade_out, ":ag"),
      (end_try),
    (end_try),

    # 4) Llegada en vivo de columna de socorro al toque de snd_vhorn_f
    (try_begin),
      (party_slot_eq, "p_main_party", slot_sof_relief_active_flag, 1),
      (party_slot_eq, "p_main_party", slot_sof_relief_spawned_flag, 0),
      (party_get_slot, ":eta", "p_main_party", slot_sof_relief_eta_seconds),
      (val_sub, ":eta", 2),
      (val_max, ":eta", 0),
      (party_set_slot, "p_main_party", slot_sof_relief_eta_seconds, ":eta"),
      (eq, ":eta", 0),
      # Respetar límite de agentes activos en escena
      (assign, ":active_agents", 0),
      (try_for_agents, ":ag2"),
        (agent_is_alive, ":ag2"),
        (val_add, ":active_agents", 1),
      (end_try),
      (lt, ":active_agents", 180),
      (party_get_slot, ":rcnt", "p_main_party", slot_sof_relief_troop_count),
      (val_clamp, ":rcnt", 5, 25),
      (add_reinforcements_to_entry, 3, ":rcnt"),
      (play_sound, "snd_vhorn_f"),
      (party_set_slot, "p_main_party", slot_sof_relief_spawned_flag, 1),
      (display_message, "@¡Cuerno_de_socorro!_Los_refuerzos_aliados_entran_en_el_campo_de_batalla.", 0xFF3FA36C),
    (end_try),
  ]),

]


# ===========================================================================
# TRIGGERS DE BATALLA (se concatenan a lead_charge en module_mission_templates.py)
# ===========================================================================
SOF_BATTLES_MISSION_TRIGGERS = [
  # 1) Al iniciar batalla: reiniciar estado táctico local y preparar clima
  (ti_before_mission_start, 0, 0, [],
  [
    (assign, "$g_sof_battle_rearguard_div", -1),
    (assign, "$g_sof_battle_warcry_cd", 0),
    (assign, "$g_sof_battle_volley_phase", 0),
    (assign, "$g_sof_battle_player_mount", -1),
    (assign, "$g_sof_battle_banner_alive", 1),
    (assign, "$g_sof_battle_enemy_banner_alive", 1),
    (party_set_slot, "p_main_party", slot_sof_party_banner_captured, 0),
  ]),

  # 2) Al nacer cada agente: clasificar armas (spear bracing), armadura pesada y estandarte
  (ti_on_agent_spawn, 0, 0, [],
  [
    (store_trigger_param_1, ":agent_no"),
    (call_script, "script_weapon_use_classify_agent", ":agent_no"),
    (agent_set_slot, ":agent_no", _AGENT_SLOT_SOF_FATIGUE, 0),
    (agent_set_slot, ":agent_no", _AGENT_SLOT_SOF_HEAVY_ARMOR, 0),
    (agent_set_slot, ":agent_no", _AGENT_SLOT_SOF_BANNER_BEARER, 0),
    (try_begin),
      (agent_is_human, ":agent_no"),
      (agent_get_troop_id, ":trp", ":agent_no"),
      (troop_get_inventory_slot, ":body_itm", ":trp", ek_body),
      (try_begin),
        (gt, ":body_itm", 0),
        (item_get_body_armor, ":arm", ":body_itm"),
        (ge, ":arm", 42),
        (agent_set_slot, ":agent_no", _AGENT_SLOT_SOF_HEAVY_ARMOR, 1),
      (end_try),
      # Fervor de peregrinos/ghazis si el jugador tiene aura activa
      (try_begin),
        (agent_is_ally, ":agent_no"),
        (troop_slot_ge, "trp_player", slot_sof_battle_fervor_aura, 1),
        (party_set_slot, "p_main_party", slot_sof_party_fervor_bonus, 10),
      (end_try),
      # Si es el jugador montado, memorizar su montura
      (try_begin),
        (neg|agent_is_non_player, ":agent_no"),
        (agent_get_horse, ":h", ":agent_no"),
        (ge, ":h", 0),
        (assign, "$g_sof_battle_player_mount", ":h"),
      (end_try),
    (end_try),
  ]),

  # 3) Al caer un agente: captura de estandarte o caída de líder espiritual (fervor)
  (ti_on_agent_killed_or_wounded, 0, 0, [],
  [
    (store_trigger_param_1, ":dead_agent"),
    (store_trigger_param_2, ":killer_agent"),
    (try_begin),
      (agent_is_human, ":dead_agent"),
      (try_begin),
        (neg|agent_is_non_player, ":dead_agent"),
        # Si cae el líder aliado, el fervor se disipa
        (party_set_slot, "p_main_party", slot_sof_party_fervor_bonus, 0),
      (else_try),
        (neg|agent_is_ally, ":dead_agent"),
        (agent_get_troop_id, ":dtrp", ":dead_agent"),
        (troop_is_hero, ":dtrp"),
        (eq, "$g_sof_battle_enemy_banner_alive", 1),
        (assign, "$g_sof_battle_enemy_banner_alive", 0),
        (party_set_slot, "p_main_party", slot_sof_party_banner_captured, 1),
        (troop_get_slot, ":bcap", "trp_player", slot_sof_battle_chronicle_banners),
        (val_add, ":bcap", 1),
        (troop_set_slot, "trp_player", slot_sof_battle_chronicle_banners, ":bcap"),
        (party_get_slot, ":tcnt", "p_main_party", slot_sof_relic_trophy_count),
        (val_add, ":tcnt", 1),
        (party_set_slot, "p_main_party", slot_sof_relic_trophy_count, ":tcnt"),
        (try_begin),
          (ge, ":killer_agent", 0),
          (agent_is_ally, ":killer_agent"),
          (display_message, "@¡Estandarte_enemigo_capturado!_La_cohesion_rival_se_derrumba.", 0xFF3FA36C),
        (end_try),
      (end_try),
    (end_try),
  ]),

  # 4) Tick de 0.2s para lluvia de flechas sincronizada (Salva Masiva / Fuego Alterno)
  (0.2, 0, 0, [],
  [
    (call_script, "script_sof_battles_do_tick_volley_02s"),
  ]),

  # 5) Tick de 2.0s para Karr wa-Farr, calor, khamsin, fatiga, retaguardia y socorro en vivo
  (2.0, 0, 0, [],
  [
    (call_script, "script_sof_battles_do_tick_battle_systems"),
  ]),

  # 6) Atajo M mejorado: llamar montura propia
  (0, 0, 0, [(key_clicked, key_m)],
  [
    (call_script, "script_sof_battles_do_call_mount"),
  ]),

  # 7) Atajo N mejorado: grito de guerra funcional
  (0, 0, 0, [(key_clicked, key_n)],
  [
    (call_script, "script_sof_battles_do_parley_or_rally", 0),
  ]),
]


# ===========================================================================
# TRIGGERS DE CAMPAÑA (SOF_BATTLES_SIMPLE_TRIGGERS / SOF_BATTLES_TRIGGERS)
# ===========================================================================
SOF_BATTLES_SIMPLE_TRIGGERS = [
  # Cada 6 horas: clima del Levante, agua, forraje y desgaste en desierto
  (6,
  [
    (call_script, "script_sof_battles_do_tick_campaign_climate_and_supplies"),
  ]),
]

SOF_BATTLES_TRIGGERS = [
  # Cada 24 horas: limpieza de columnas de socorro inactivas o vencidas
  (24.0, 0.0, 0.0, [],
  [
    (try_begin),
      (party_slot_eq, "p_main_party", slot_sof_relief_active_flag, 1),
      (party_set_slot, "p_main_party", slot_sof_relief_active_flag, 0),
      (party_set_slot, "p_main_party", slot_sof_relief_spawned_flag, 0),
    (end_try),
  ]),
]


# ===========================================================================
# MENÚS TEMPORALES DE PRUEBA (SIN PRESENTACIONES — CONTRATO UI SPEC #10)
# ===========================================================================
SOF_BATTLES_MENUS = [
  ("sof_battles_camp_hub", 0,
    "Mando_Tactico_y_Logistica_de_Campana_(Spec_#3)^{s0}^{s1}",
    "none",
    [
      (call_script, "script_sof_battles_get_supplies_status"),
      (str_store_string, s10, s0),
      (call_script, "script_sof_battles_get_doctrine_info"),
      (str_store_string, s1, "@Doctrina_activa:_{s0}"),
      (str_store_string, s0, s10),
    ],
    [
      ("sof_bat_resupply", [], "Reabastecer_agua_y_forraje_en_campamento.",
      [
        (call_script, "script_sof_battles_do_resupply"),
        (jump_to_menu, "mnu_sof_battles_camp_hub"),
      ]),

      ("sof_bat_doc_desert", [], "Doctrina:_Guerra_del_Desierto.",
      [
        (call_script, "script_sof_battles_do_set_doctrine", SOF_DOCTRINE_DESERT_WARFARE),
        (jump_to_menu, "mnu_sof_battles_camp_hub"),
      ]),

      ("sof_bat_doc_fort", [], "Doctrina:_Asalto_de_Fortalezas.",
      [
        (call_script, "script_sof_battles_do_set_doctrine", SOF_DOCTRINE_FORTRESS_ASSAULT),
        (jump_to_menu, "mnu_sof_battles_camp_hub"),
      ]),

      ("sof_bat_doc_anticav", [], "Doctrina:_Anti-Caballeria.",
      [
        (call_script, "script_sof_battles_do_set_doctrine", SOF_DOCTRINE_ANTI_CAVALRY),
        (jump_to_menu, "mnu_sof_battles_camp_hub"),
      ]),

      ("sof_bat_doc_ambush", [], "Doctrina:_Emboscada_Ligera.",
      [
        (call_script, "script_sof_battles_do_set_doctrine", SOF_DOCTRINE_LIGHT_AMBUSH),
        (jump_to_menu, "mnu_sof_battles_camp_hub"),
      ]),

      ("sof_bat_hire_bedouin", [], "Contratar_Guia_Beduino_(250d).",
      [
        (call_script, "script_sof_battles_do_hire_guide", SOF_GUIDE_BEDOUIN),
        (jump_to_menu, "mnu_sof_battles_camp_hub"),
      ]),

      ("sof_bat_hire_turcopole", [], "Contratar_Explorador_Turcopolo_(300d).",
      [
        (call_script, "script_sof_battles_do_hire_guide", SOF_GUIDE_TURCOPOLE),
        (jump_to_menu, "mnu_sof_battles_camp_hub"),
      ]),

      ("sof_bat_drop_baggage", [], "Soltar_bagaje_como_senuelo_de_escape.",
      [
        (call_script, "script_sof_battles_do_drop_baggage"),
        (jump_to_menu, "mnu_sof_battles_camp_hub"),
      ]),

      ("sof_bat_seek_refuge", [], "Buscar_refugio_en_fortaleza_aliada_cercana_(<=8).",
      [
        (call_script, "script_sof_battles_do_seek_fortress_refuge"),
        (change_screen_return),
      ]),

      ("sof_bat_chronicle", [], "Consultar_Cronica_Militar_y_Nemesis.",
      [
        (call_script, "script_sof_battles_get_chronicle_summary"),
        (display_message, "@{s0}", 0xFFE6C88A),
        (call_script, "script_sof_battles_get_nemesis_info", 0),
        (display_message, "@Nemesis_principal:_{s0}_({s1})_-_V:{reg1}/D:{reg2}", 0xFFD4953A),
        (jump_to_menu, "mnu_sof_battles_camp_hub"),
      ]),

      ("sof_bat_back", [], "Volver_al_campamento.",
      [
        (jump_to_menu, "mnu_camp"),
      ]),
    ],
  ),

  ("sof_battles_encounter_hub", 0,
    "Preparacion_Tactica_Pre-Batalla_(Spec_#3)^{s0}",
    "none",
    [
      (call_script, "script_sof_battles_get_scouting_report", "$g_encountered_party"),
    ],
    [
      ("sof_enc_scout", [], "Enviar_exploradores_(Scouting_previo).",
      [
        (call_script, "script_sof_battles_do_scout_enemy", "$g_encountered_party"),
        (jump_to_menu, "mnu_sof_battles_encounter_hub"),
      ]),

      ("sof_enc_relief_castle", [], "Pedir_columna_de_socorro_a_fortaleza_aliada.",
      [
        (call_script, "script_sof_battles_do_request_relief", 0),
        (jump_to_menu, "mnu_sof_battles_encounter_hub"),
      ]),

      ("sof_enc_relief_lords", [], "Llamar_por_cuerno_a_nobles_amigos_cercanos.",
      [
        (call_script, "script_sof_battles_do_request_relief", 1),
        (jump_to_menu, "mnu_sof_battles_encounter_hub"),
      ]),

      ("sof_enc_parley", [], "Abrir_parlamento_previo_(paso_seguro).",
      [
        (call_script, "script_sof_battles_do_parley_or_rally", 2),
        (jump_to_menu, "mnu_sof_battles_encounter_hub"),
      ]),

      ("sof_enc_duel", [], "Desafiar_a_duelo_de_campeones_frente_a_ambos_ejercitos.",
      [
        (call_script, "script_sof_battles_do_parley_or_rally", 3),
        (jump_to_menu, "mnu_sof_battles_encounter_hub"),
      ]),

      ("sof_enc_back", [], "Volver_al_encuentro.",
      [
        (jump_to_menu, "mnu_simple_encounter"),
      ]),
    ],
  ),
]


# ===========================================================================
# DIÁLOGOS MÍNIMOS DE CONSEJO DE GUERRA (lord_talk)
# ===========================================================================
SOF_BATTLES_DIALOGS = [
  [anyone, "sof_battles_warcouncil_hub", [],
    "Escucho_tus_ordenes_de_Consejo_de_Guerra,_comandante._Que_papel_desempenara_mi_hueste?",
    "sof_battles_warcouncil_opts", []],

  [plyr|anyone, "sof_battles_warcouncil_opts", [],
    "Lidera_la_Vanguardia_en_el_avance.",
    "lord_pretalk",
    [
      (call_script, "script_sof_battles_do_assign_war_council_role", "$g_talk_troop", SOF_WAR_ROLE_VANGUARD),
    ]],

  [plyr|anyone, "sof_battles_warcouncil_opts", [],
    "Encargate_del_Forrajeo_y_proteccion_de_suministros.",
    "lord_pretalk",
    [
      (call_script, "script_sof_battles_do_assign_war_council_role", "$g_talk_troop", SOF_WAR_ROLE_FORAGE),
    ]],

  [plyr|anyone, "sof_battles_warcouncil_opts", [],
    "Mantente_en_Reserva_de_asedio_y_refuerzo.",
    "lord_pretalk",
    [
      (call_script, "script_sof_battles_do_assign_war_council_role", "$g_talk_troop", SOF_WAR_ROLE_RESERVE),
    ]],

  [plyr|anyone, "sof_battles_warcouncil_opts", [],
    "Cubre_nuestros_flancos_como_Pantalla.",
    "lord_pretalk",
    [
      (call_script, "script_sof_battles_do_assign_war_council_role", "$g_talk_troop", SOF_WAR_ROLE_SCREEN),
    ]],

  [plyr|anyone, "sof_battles_warcouncil_opts", [],
    "Dejemoslo_para_mas_tarde.",
    "lord_pretalk", []],
]
