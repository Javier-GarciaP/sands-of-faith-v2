# -*- coding: utf-8 -*-
"""Módulo de Diplomacia Viva, Dinastía vs. Capítulos e Intriga (Spec #9).

Contiene la lógica desacoplada de UI para:
  - Diplomacia viva: treguas hudna (mín. 30-40d), fatiga de guerra, alianzas por
    interés (personalidad slot 52, honor, fatiga), embargos y contrabando (#21),
    arbitraje Sulh (#15), patronazgo Waqf/hospitales (#14), regalos culturales (#17),
    clero/Ulemas (#20), huéspedes de honor Aman (#24), asilo político (#22),
    embajadas externas Bizancio/Venecia-Roma/Bagdad (#41, #16), rivalidad Órdenes vs.
    Comunas Italianas (#42) y eventos dinámicos del Levante (#39/#96/#97).
  - Asimetría Dinastía vs. Capítulos de Órdenes Militares:
    * Reinos seculares (fac_kingdom_1, 2, 3, 6): herederos en trp_sof_pool_heir_01..16,
      envejecimiento, tutoría, designación y bodas dinásticas.
    * Órdenes Militares (fac_kingdom_4 Templarios, fac_kingdom_5 Hospitalarios):
      bloqueo de bodas/princesas y gobierno por Elección de Capítulo y votos de
      Comendadores (trp_sof_pool_chapter_knight_01..12).
  - Intriga abierta y espionaje: red de agentes (trp_sof_pool_agent_01..16),
    inteligencia económica (#23) y militar, contrainteligencia creciente, sabotaje
    de suministros, secuestro/rescate (cooldown 30-60d, respetando asimetría de
    Órdenes), fomento de traiciones (con inmunidad post-defección) y tratos con
    Masyaf / Hashashin (#19, incluida la "daga en la almohada").

Prohibido importar module_* o tocar module_presentations.py.
Toda interacción externa se expone mediante script_sof_diplomacy_get_* y
script_sof_diplomacy_do_* para su integración en la Pantalla Maestra 5 (Spec #10).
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
# SCRIPTS DE DIPLOMACIA VIVA, DINASTÍA E INTRIGA (SOF_DIPLOMACY_SCRIPTS)
# ===========================================================================
SOF_DIPLOMACY_SCRIPTS = [

  # -------------------------------------------------------------------------
  # 1. INICIALIZACIÓN DEL MUNDO (Spec #9)
  # -------------------------------------------------------------------------

  # script_sof_diplomacy_do_init_world
  # Inicializa fatiga, Masyaf, eventos, pools de herederos, Comendadores y agentes.
  ("sof_diplomacy_do_init_world",
  [
    # Inicializar facciones (jugador + 6 reinos del Levante)
    (try_for_range, ":fac_no", "fac_player_supporters_faction", "fac_kingdoms_end"),
      (faction_set_slot, ":fac_no", slot_sof_faction_war_exhaustion, 0),
      (faction_set_slot, ":fac_no", slot_sof_faction_hudna_until_day, 0),
      (faction_set_slot, ":fac_no", slot_sof_faction_embargo_target, 0),
      (faction_set_slot, ":fac_no", slot_sof_faction_embassy_flags, 0),
      (faction_set_slot, ":fac_no", slot_sof_faction_alliance_target, 0),
      (faction_set_slot, ":fac_no", slot_sof_faction_waqf_patronage, 0),
      (faction_set_slot, ":fac_no", slot_sof_faction_clergy_influence, 10),
      (faction_set_slot, ":fac_no", slot_sof_faction_aman_hostage_trp, 0),
      (faction_set_slot, ":fac_no", slot_sof_faction_sulh_cooldown_day, 0),
      (faction_set_slot, ":fac_no", slot_sof_faction_levant_event_id, SOF_EVENT_NONE),
      (faction_set_slot, ":fac_no", slot_sof_faction_counterintel_alert, 10),
      (faction_set_slot, ":fac_no", slot_sof_faction_masyaf_relation, 0),
      (faction_set_slot, ":fac_no", slot_sof_faction_kidnap_cooldown_day, 0),
      (faction_set_slot, ":fac_no", slot_sof_faction_kidnap_captive_trp, 0),
      (faction_set_slot, ":fac_no", slot_sof_faction_sabotage_supply_days, 0),
      (faction_set_slot, ":fac_no", slot_sof_faction_spy_econ_intel, 0),
      (faction_set_slot, ":fac_no", slot_sof_faction_spy_mil_intel, 0),
      (faction_set_slot, ":fac_no", slot_sof_faction_defection_immunity_day, 0),
      (faction_set_slot, ":fac_no", slot_sof_faction_chapter_election_day, 60),
      (faction_set_slot, ":fac_no", slot_sof_faction_chapter_grandmaster_cand, 0),
      (faction_set_slot, ":fac_no", slot_sof_faction_exile_asylum_count, 0),
      (faction_set_slot, ":fac_no", slot_sof_faction_order_commune_stance, SOF_STANCE_NEUTRAL),
      (faction_set_slot, ":fac_no", slot_sof_faction_levant_event_until_day, 0),
      (faction_set_slot, ":fac_no", slot_sof_faction_hashashin_immunity_day, 0),
    (end_try),

    # Inicializar pool de herederos (16 plazas libres)
    (try_for_range, ":heir_trp", "trp_sof_pool_heir_01", "trp_sof_pool_chapter_knight_01"),
      (troop_set_slot, ":heir_trp", slot_sof_dynasty_parent_id, 0),
      (troop_set_slot, ":heir_trp", slot_sof_dynasty_age, 0),
      (troop_set_slot, ":heir_trp", slot_sof_dynasty_tutor_id, 0),
      (troop_set_slot, ":heir_trp", slot_sof_dynasty_education_focus, SOF_EDU_NONE),
      (troop_set_slot, ":heir_trp", slot_sof_heir_designated, 0),
      (troop_set_slot, ":heir_trp", slot_sof_succession_generation, 0),
      (troop_set_slot, ":heir_trp", slot_sof_dynasty_betrothed_id, 0),
    (end_try),

    # Inicializar pool de Comendadores de Capítulo (6 Templarios + 6 Hospitalarios)
    (assign, ":idx", 0),
    (try_for_range, ":ck_trp", "trp_sof_pool_chapter_knight_01", "trp_sof_pool_nemesis_01"),
      (try_begin),
        (lt, ":idx", 6),
        (troop_set_slot, ":ck_trp", slot_sof_dynasty_parent_id, "fac_kingdom_4"),
      (else_try),
        (troop_set_slot, ":ck_trp", slot_sof_dynasty_parent_id, "fac_kingdom_5"),
      (end_try),
      (store_random_in_range, ":vote_w", 1, 4),
      (troop_set_slot, ":ck_trp", slot_sof_chapter_vote_weight, ":vote_w"),
      (troop_set_slot, ":ck_trp", slot_sof_dynasty_tutor_id, 0),
      (troop_set_slot, ":ck_trp", slot_sof_heir_designated, 0),
      (val_add, ":idx", 1),
    (end_try),

    # Inicializar pool de agentes de espionaje (16 agentes)
    (try_for_range, ":ag_trp", "trp_sof_pool_agent_01", "trp_sof_pool_sworn_guard_01"),
      (troop_set_slot, ":ag_trp", slot_sof_agent_state, SOF_AGENT_STATE_IDLE),
      (troop_set_slot, ":ag_trp", slot_sof_agent_target_faction, 0),
      (troop_set_slot, ":ag_trp", slot_sof_dynasty_education_focus, SOF_AGENT_ROLE_NONE),
      (troop_set_slot, ":ag_trp", slot_sof_chapter_vote_weight, 70),
      (troop_set_slot, ":ag_trp", slot_sof_intrigue_cooldown_day, 0),
    (end_try),
  ]),

  # -------------------------------------------------------------------------
  # 2. CONSULTAS API (script_sof_diplomacy_get_*)
  # -------------------------------------------------------------------------

  # script_sof_diplomacy_get_kingdom_status
  # Input: param1 = faction_no
  # Output:
  #   reg0 = relación con jugador, reg1 = fatiga de guerra (0..100),
  #   reg2 = días restantes hudna, reg3 = facción aliada, reg4 = facción embargada,
  #   reg5 = patronazgo Waqf, reg6 = influencia clero/ulemas,
  #   reg7 = es Orden Militar (1/0), reg8 = embajadas bitmask,
  #   reg9 = huésped Aman troop, reg10 = en guerra con jugador (1/0)
  #   s0 = nombre facción, s1 = estado, s2 = tipo gobierno, s3 = resumen
  ("sof_diplomacy_get_kingdom_status",
  [
    (store_script_param, ":fac_no", 1),
    (store_current_day, ":today"),
    (str_store_faction_name, s0, ":fac_no"),

    (store_relation, ":rel", ":fac_no", "fac_player_supporters_faction"),
    (faction_get_slot, ":exhaust", ":fac_no", slot_sof_faction_war_exhaustion),
    (faction_get_slot, ":hudna_until", ":fac_no", slot_sof_faction_hudna_until_day),
    (store_sub, ":hudna_rem", ":hudna_until", ":today"),
    (val_max, ":hudna_rem", 0),

    (faction_get_slot, ":ally", ":fac_no", slot_sof_faction_alliance_target),
    (faction_get_slot, ":embargo", ":fac_no", slot_sof_faction_embargo_target),
    (faction_get_slot, ":waqf", ":fac_no", slot_sof_faction_waqf_patronage),
    (faction_get_slot, ":clergy", ":fac_no", slot_sof_faction_clergy_influence),
    (faction_get_slot, ":embassy", ":fac_no", slot_sof_faction_embassy_flags),
    (faction_get_slot, ":aman", ":fac_no", slot_sof_faction_aman_hostage_trp),

    (assign, ":is_order", 0),
    (try_begin),
      (this_or_next|eq, ":fac_no", "fac_kingdom_4"),
      (eq, ":fac_no", "fac_kingdom_5"),
      (assign, ":is_order", 1),
      (str_store_string, s2, "@Orden Militar (Capitulo)"),
    (else_try),
      (str_store_string, s2, "@Reino Secular (Dinastia)"),
    (end_try),

    (assign, ":at_war", 0),
    (try_begin),
      (lt, ":rel", 0),
      (assign, ":at_war", 1),
      (str_store_string, s1, "@En Guerra"),
    (else_try),
      (gt, ":hudna_rem", 0),
      (str_store_string, s1, "@Hudna activa"),
    (else_try),
      (eq, ":ally", "fac_player_supporters_faction"),
      (str_store_string, s1, "@Aliado"),
    (else_try),
      (str_store_string, s1, "@Paz"),
    (end_try),

    (assign, reg0, ":rel"),
    (assign, reg1, ":exhaust"),
    (assign, reg2, ":hudna_rem"),
    (assign, reg3, ":ally"),
    (assign, reg4, ":embargo"),
    (assign, reg5, ":waqf"),
    (assign, reg6, ":clergy"),
    (assign, reg7, ":is_order"),
    (assign, reg8, ":embassy"),
    (assign, reg9, ":aman"),
    (assign, reg10, ":at_war"),
    (str_store_string, s3, "@{s0} [{s1}] | Rel: {reg0} | Fatiga: {reg1}% | Hudna: {reg2}d | {s2}"),
  ]),

  # script_sof_diplomacy_get_alliance_evaluation
  # Evalúa alianza o hudna sin automatismos según personalidad (slot 52), fatiga, relación y honor.
  # Input: param1 = faction_no
  # Output: reg0 = score (-100..100), reg1 = acepta alianza (1/0), reg2 = acepta hudna (1/0),
  #         reg3 = riesgo de traición en crisis (0..100), s0 = motivo
  ("sof_diplomacy_get_alliance_evaluation",
  [
    (store_script_param, ":fac_no", 1),
    (store_relation, ":rel", ":fac_no", "fac_player_supporters_faction"),
    (faction_get_slot, ":exhaust", ":fac_no", slot_sof_faction_war_exhaustion),
    (faction_get_slot, ":waqf", ":fac_no", slot_sof_faction_waqf_patronage),
    (faction_get_slot, ":leader", ":fac_no", 11),

    (assign, ":personality", 0),
    (try_begin),
      (gt, ":leader", 0),
      (troop_get_slot, ":personality", ":leader", 52),
    (end_try),

    # Puntuación de interés real
    (assign, ":score", ":rel"),
    (store_div, ":honor_mod", "$player_honor", 2),
    (val_add, ":score", ":honor_mod"),
    (store_div, ":exhaust_mod", ":exhaust", 3),
    (val_add, ":score", ":exhaust_mod"),
    (store_div, ":waqf_mod", ":waqf", 5),
    (val_add, ":score", ":waqf_mod"),

    # Modificador por personalidad del gobernante (1=marcial, 2=astuto, 3=cruel, 4=honorable)
    (assign, ":betray_risk", 25),
    (try_begin),
      (eq, ":personality", 4),
      (val_add, ":score", 10),
      (assign, ":betray_risk", 10),
      (str_store_string, s0, "@Gobernante honorable: valora tu palabra y patronazgo."),
    (else_try),
      (this_or_next|eq, ":personality", 2),
      (eq, ":personality", 3),
      (val_sub, ":score", 10),
      (assign, ":betray_risk", 55),
      (str_store_string, s0, "@Gobernante calculador: exige ventaja clara y puede traicionar en crisis."),
    (else_try),
      (str_store_string, s0, "@Evaluacion pragmatica por fatiga de guerra e interes comun."),
    (end_try),

    # Agravios del jugador aumentan desconfianza y riesgo de traición
    (troop_get_slot, ":grievances", "trp_player", slot_sof_murder_grievance_score),
    (store_div, ":g_pen", ":grievances", 2),
    (val_sub, ":score", ":g_pen"),
    (val_add, ":betray_risk", ":g_pen"),
    (val_clamp, ":score", -100, 101),
    (val_clamp, ":betray_risk", 0, 101),

    (assign, ":accept_ally", 0),
    (try_begin),
      (ge, ":score", 35),
      (ge, ":rel", 10),
      (assign, ":accept_ally", 1),
    (end_try),

    (assign, ":accept_hudna", 0),
    (try_begin),
      (this_or_next|ge, ":score", 10),
      (ge, ":exhaust", 40),
      (assign, ":accept_hudna", 1),
    (end_try),

    (assign, reg0, ":score"),
    (assign, reg1, ":accept_ally"),
    (assign, reg2, ":accept_hudna"),
    (assign, reg3, ":betray_risk"),
  ]),

  # script_sof_diplomacy_get_dynasty_or_chapter_status
  # Input: param1 = faction_no
  # Output (Orden Militar fac_kingdom_4/5):
  #   reg0 = 1, reg1 = votos favorables jugador, reg2 = votos totales Orden,
  #   reg3 = días hasta elección, reg4 = candidato apoyado, reg5 = postura Orden/Comuna
  # Output (Reino Secular):
  #   reg0 = 0, reg1 = total herederos activos, reg2 = heredero designado,
  #   reg3 = edad designado, reg4 = enfoque educativo, reg5 = tutor,
  #   reg6 = boda/compromiso troop, reg7 = generación
  #   s0 = tipo régimen, s1 = resumen
  ("sof_diplomacy_get_dynasty_or_chapter_status",
  [
    (store_script_param, ":fac_no", 1),
    (store_current_day, ":today"),

    (try_begin),
      (this_or_next|eq, ":fac_no", "fac_kingdom_4"),
      (eq, ":fac_no", "fac_kingdom_5"),
      (assign, ":player_votes", 0),
      (assign, ":total_votes", 0),
      (try_for_range, ":ck_trp", "trp_sof_pool_chapter_knight_01", "trp_sof_pool_nemesis_01"),
        (troop_slot_eq, ":ck_trp", slot_sof_dynasty_parent_id, ":fac_no"),
        (troop_get_slot, ":w", ":ck_trp", slot_sof_chapter_vote_weight),
        (val_add, ":total_votes", ":w"),
        (try_begin),
          (troop_slot_eq, ":ck_trp", slot_sof_dynasty_tutor_id, "trp_player"),
          (val_add, ":player_votes", ":w"),
        (end_try),
      (end_try),

      (faction_get_slot, ":elec_day", ":fac_no", slot_sof_faction_chapter_election_day),
      (store_sub, ":days_left", ":elec_day", ":today"),
      (val_max, ":days_left", 0),
      (faction_get_slot, ":cand", ":fac_no", slot_sof_faction_chapter_grandmaster_cand),
      (faction_get_slot, ":stance", "fac_player_supporters_faction", slot_sof_faction_order_commune_stance),

      # Sincronizar slot_sof_faction_chapter_votes (239) para compatibilidad con Spec #10
      (faction_set_slot, ":fac_no", slot_sof_faction_chapter_votes, ":player_votes"),

      (assign, reg0, 1),
      (assign, reg1, ":player_votes"),
      (assign, reg2, ":total_votes"),
      (assign, reg3, ":days_left"),
      (assign, reg4, ":cand"),
      (assign, reg5, ":stance"),
      (str_store_string, s0, "@Capitulo de Orden Militar"),
      (str_store_string, s1, "@Votos Comendadores: {reg1}/{reg2} | Prox. Eleccion: {reg3}d"),
    (else_try),
      (assign, ":heir_count", 0),
      (assign, ":desig_trp", 0),
      (assign, ":desig_age", 0),
      (assign, ":desig_edu", SOF_EDU_NONE),
      (assign, ":desig_tutor", 0),
      (assign, ":desig_betrothed", 0),
      (assign, ":desig_gen", 1),

      (try_for_range, ":heir_trp", "trp_sof_pool_heir_01", "trp_sof_pool_chapter_knight_01"),
        (troop_get_slot, ":parent", ":heir_trp", slot_sof_dynasty_parent_id),
        (gt, ":parent", 0),
        (val_add, ":heir_count", 1),
        (try_begin),
          (this_or_next|troop_slot_eq, ":heir_trp", slot_sof_heir_designated, 1),
          (eq, ":desig_trp", 0),
          (assign, ":desig_trp", ":heir_trp"),
          (troop_get_slot, ":desig_age", ":heir_trp", slot_sof_dynasty_age),
          (troop_get_slot, ":desig_edu", ":heir_trp", slot_sof_dynasty_education_focus),
          (troop_get_slot, ":desig_tutor", ":heir_trp", slot_sof_dynasty_tutor_id),
          (troop_get_slot, ":desig_betrothed", ":heir_trp", slot_sof_dynasty_betrothed_id),
          (troop_get_slot, ":desig_gen", ":heir_trp", slot_sof_succession_generation),
        (end_try),
      (end_try),

      (assign, reg0, 0),
      (assign, reg1, ":heir_count"),
      (assign, reg2, ":desig_trp"),
      (assign, reg3, ":desig_age"),
      (assign, reg4, ":desig_edu"),
      (assign, reg5, ":desig_tutor"),
      (assign, reg6, ":desig_betrothed"),
      (assign, reg7, ":desig_gen"),
      (str_store_string, s0, "@Casa Dinastica Secular"),
      (str_store_string, s1, "@Herederos: {reg1} | Edad designado: {reg3} | Generacion: {reg7}"),
    (end_try),
  ]),

  # script_sof_diplomacy_get_heir_details
  # Input: param1 = heir_troop_no
  # Output: reg0 = parent, reg1 = age, reg2 = tutor, reg3 = edu_focus, reg4 = designated,
  #         reg5 = betrothed, reg6 = generation, s0 = nombre, s1 = enfoque
  ("sof_diplomacy_get_heir_details",
  [
    (store_script_param, ":heir_trp", 1),
    (str_store_troop_name, s0, ":heir_trp"),
    (troop_get_slot, reg0, ":heir_trp", slot_sof_dynasty_parent_id),
    (troop_get_slot, reg1, ":heir_trp", slot_sof_dynasty_age),
    (troop_get_slot, reg2, ":heir_trp", slot_sof_dynasty_tutor_id),
    (troop_get_slot, reg3, ":heir_trp", slot_sof_dynasty_education_focus),
    (troop_get_slot, reg4, ":heir_trp", slot_sof_heir_designated),
    (troop_get_slot, reg5, ":heir_trp", slot_sof_dynasty_betrothed_id),
    (troop_get_slot, reg6, ":heir_trp", slot_sof_succession_generation),

    (try_begin),
      (eq, reg3, SOF_EDU_MARTIAL),
      (str_store_string, s1, "@Marcial"),
    (else_try),
      (eq, reg3, SOF_EDU_DIPLOMACY),
      (str_store_string, s1, "@Diplomacia"),
    (else_try),
      (eq, reg3, SOF_EDU_STEWARDSHIP),
      (str_store_string, s1, "@Administracion"),
    (else_try),
      (eq, reg3, SOF_EDU_INTRIGUE),
      (str_store_string, s1, "@Intriga"),
    (else_try),
      (str_store_string, s1, "@Sin enfoque"),
    (end_try),
  ]),

  # script_sof_diplomacy_get_intrigue_overview
  # Input: param1 = target_faction
  # Output:
  #   reg0 = agentes activos totales, reg1 = agentes en target_faction,
  #   reg2 = intel económica (0..100), reg3 = intel militar (0..100),
  #   reg4 = alerta contrainteligencia rival (0..100), reg5 = días cooldown secuestro,
  #   reg6 = troop cautivo secuestrado, reg7 = días sabotaje suministro,
  #   reg8 = relación Masyaf (-100..100), reg9 = días inmunidad Masyaf,
  #   reg10 = es Orden Militar (1/0)
  #   s0 = resumen espionaje, s1 = estado Masyaf
  ("sof_diplomacy_get_intrigue_overview",
  [
    (store_script_param, ":target_fac", 1),
    (store_current_day, ":today"),

    (assign, ":active_total", 0),
    (assign, ":active_target", 0),
    (try_for_range, ":ag_trp", "trp_sof_pool_agent_01", "trp_sof_pool_sworn_guard_01"),
      (troop_slot_eq, ":ag_trp", slot_sof_agent_state, SOF_AGENT_STATE_DEPLOYED),
      (val_add, ":active_total", 1),
      (try_begin),
        (troop_slot_eq, ":ag_trp", slot_sof_agent_target_faction, ":target_fac"),
        (val_add, ":active_target", 1),
      (end_try),
    (end_try),

    (faction_get_slot, ":econ_intel", ":target_fac", slot_sof_faction_spy_econ_intel),
    (faction_get_slot, ":mil_intel", ":target_fac", slot_sof_faction_spy_mil_intel),
    (faction_get_slot, ":alert", ":target_fac", slot_sof_faction_counterintel_alert),
    (faction_get_slot, ":kidnap_cd", ":target_fac", slot_sof_faction_kidnap_cooldown_day),
    (store_sub, ":kidnap_rem", ":kidnap_cd", ":today"),
    (val_max, ":kidnap_rem", 0),
    (faction_get_slot, ":captive", ":target_fac", slot_sof_faction_kidnap_captive_trp),
    (faction_get_slot, ":sabotage_d", ":target_fac", slot_sof_faction_sabotage_supply_days),
    (faction_get_slot, ":masyaf_rel", "fac_player_supporters_faction", slot_sof_faction_masyaf_relation),
    (faction_get_slot, ":masyaf_imm", "fac_player_supporters_faction", slot_sof_faction_hashashin_immunity_day),
    (store_sub, ":masyaf_rem", ":masyaf_imm", ":today"),
    (val_max, ":masyaf_rem", 0),

    (assign, ":is_order", 0),
    (try_begin),
      (this_or_next|eq, ":target_fac", "fac_kingdom_4"),
      (eq, ":target_fac", "fac_kingdom_5"),
      (assign, ":is_order", 1),
    (end_try),

    (assign, reg0, ":active_total"),
    (assign, reg1, ":active_target"),
    (assign, reg2, ":econ_intel"),
    (assign, reg3, ":mil_intel"),
    (assign, reg4, ":alert"),
    (assign, reg5, ":kidnap_rem"),
    (assign, reg6, ":captive"),
    (assign, reg7, ":sabotage_d"),
    (assign, reg8, ":masyaf_rel"),
    (assign, reg9, ":masyaf_rem"),
    (assign, reg10, ":is_order"),
    (str_store_string, s0, "@Agentes: {reg1}/{reg0} | Intel Econ: {reg2}% | Mil: {reg3}% | Alerta rival: {reg4}%"),
    (str_store_string, s1, "@Masyaf Rel: {reg8} | Inmunidad: {reg9}d | Sabotaje: {reg7}d | CD Secuestro: {reg5}d"),
  ]),

  # script_sof_diplomacy_get_agent_details
  # Input: param1 = agent_troop_no
  # Output: reg0 = state, reg1 = role, reg2 = target_faction, reg3 = cover (0..100), s0 = nombre, s1 = estado
  ("sof_diplomacy_get_agent_details",
  [
    (store_script_param, ":ag_trp", 1),
    (str_store_troop_name, s0, ":ag_trp"),
    (troop_get_slot, reg0, ":ag_trp", slot_sof_agent_state),
    (troop_get_slot, reg1, ":ag_trp", slot_sof_dynasty_education_focus),
    (troop_get_slot, reg2, ":ag_trp", slot_sof_agent_target_faction),
    (troop_get_slot, reg3, ":ag_trp", slot_sof_chapter_vote_weight),
    (try_begin),
      (eq, reg0, SOF_AGENT_STATE_DEPLOYED),
      (str_store_string, s1, "@Desplegado"),
    (else_try),
      (eq, reg0, SOF_AGENT_STATE_COMPROMISED),
      (str_store_string, s1, "@Comprometido"),
    (else_try),
      (eq, reg0, SOF_AGENT_STATE_CAPTURED),
      (str_store_string, s1, "@Capturado"),
    (else_try),
      (str_store_string, s1, "@En reserva"),
    (end_try),
  ]),

  # script_sof_diplomacy_get_levant_event_status
  # Output: reg0 = event_id, reg1 = días restantes, reg2 = embassy_flags,
  #         reg3 = postura Órdenes/Comunas, reg4 = exiliados acogidos,
  #         s0 = nombre evento, s1 = descripción breve
  ("sof_diplomacy_get_levant_event_status",
  [
    (store_current_day, ":today"),
    (faction_get_slot, ":ev_id", "fac_player_supporters_faction", slot_sof_faction_levant_event_id),
    (faction_get_slot, ":ev_until", "fac_player_supporters_faction", slot_sof_faction_levant_event_until_day),
    (store_sub, ":ev_rem", ":ev_until", ":today"),
    (val_max, ":ev_rem", 0),
    (faction_get_slot, ":emb", "fac_player_supporters_faction", slot_sof_faction_embassy_flags),
    (faction_get_slot, ":stance", "fac_player_supporters_faction", slot_sof_faction_order_commune_stance),
    (faction_get_slot, ":exiles", "fac_player_supporters_faction", slot_sof_faction_exile_asylum_count),

    (try_begin),
      (eq, ":ev_id", SOF_EVENT_CRUSADER_FLEET),
      (str_store_string, s0, "@Flota Cruzada de Primavera"),
      (str_store_string, s1, "@Refuerzos en Acre/Tiro y alta demanda naval."),
    (else_try),
      (eq, ":ev_id", SOF_EVENT_EASTERN_COLUMN),
      (str_store_string, s0, "@Columna Oriental hacia Damasco"),
      (str_store_string, s1, "@Refuerzos orientales y tension en frontera."),
    (else_try),
      (eq, ":ev_id", SOF_EVENT_SYRIA_EARTHQUAKE),
      (str_store_string, s0, "@Terremoto en Siria"),
      (str_store_string, s1, "@Murallas danadas y contratos urgentes de socorro."),
    (else_try),
      (eq, ":ev_id", SOF_EVENT_LOCUST_PLAGUE),
      (str_store_string, s0, "@Plaga de Langostas"),
      (str_store_string, s1, "@Escasez de grano y alza en precios de viveres."),
    (else_try),
      (eq, ":ev_id", SOF_EVENT_GREAT_HAJJ),
      (str_store_string, s0, "@Gran Caravana del Hajj"),
      (str_store_string, s1, "@Auge comercial y escoltas en rutas de Damasco."),
    (else_try),
      (str_store_string, s0, "@Calma en el Levante"),
      (str_store_string, s1, "@Sin oleadas ni desastres activos."),
    (end_try),

    (assign, reg0, ":ev_id"),
    (assign, reg1, ":ev_rem"),
    (assign, reg2, ":emb"),
    (assign, reg3, ":stance"),
    (assign, reg4, ":exiles"),
  ]),

  # -------------------------------------------------------------------------
  # 3. ACCIONES DE DIPLOMACIA VIVA (script_sof_diplomacy_do_*)
  # -------------------------------------------------------------------------

  # script_sof_diplomacy_do_propose_hudna
  # Negocia tregua hudna (mínimo 30-40 días).
  # Input: param1 = faction_no, param2 = duration_days (clamp 30..60)
  # Output: reg0 = 1 éxito / 0 rechazado
  ("sof_diplomacy_do_propose_hudna",
  [
    (store_script_param, ":fac_no", 1),
    (store_script_param, ":duration", 2),
    (val_clamp, ":duration", 30, 61),
    (call_script, "script_sof_diplomacy_get_alliance_evaluation", ":fac_no"),
    (assign, ":can_hudna", reg2),
    (assign, reg0, 0),

    (try_begin),
      (eq, ":can_hudna", 1),
      (store_current_day, ":today"),
      (store_add, ":until", ":today", ":duration"),
      (faction_set_slot, ":fac_no", slot_sof_faction_hudna_until_day, ":until"),

      # Si estaban en guerra, firmar paz efectiva
      (store_relation, ":rel", ":fac_no", "fac_player_supporters_faction"),
      (try_begin),
        (lt, ":rel", 0),
        (call_script, "script_diplomacy_start_peace_between_kingdoms", "fac_player_supporters_faction", ":fac_no", 0),
      (end_try),

      # Alivia fatiga de guerra
      (faction_get_slot, ":exhaust", ":fac_no", slot_sof_faction_war_exhaustion),
      (val_sub, ":exhaust", 15),
      (val_max, ":exhaust", 0),
      (faction_set_slot, ":fac_no", slot_sof_faction_war_exhaustion, ":exhaust"),
      (call_script, "script_change_player_honor", 1),

      (str_store_faction_name, s0, ":fac_no"),
      (assign, reg1, ":duration"),
      (display_message, "@Tregua hudna firmada con {s0} por {reg1} dias.", 0xFF3FA36C),
      (assign, reg0, 1),
    (else_try),
      (str_store_faction_name, s0, ":fac_no"),
      (display_message, "@{s0} rechaza la hudna: fatiga insuficiente o desconfianza.", 0xFFC24B4B),
    (end_try),
  ]),

  # script_sof_diplomacy_do_negotiate_alliance
  # Negocia alianza por interés real (no automatizada).
  # Input: param1 = faction_no
  # Output: reg0 = 1 éxito / 0 rechazado
  ("sof_diplomacy_do_negotiate_alliance",
  [
    (store_script_param, ":fac_no", 1),
    (call_script, "script_sof_diplomacy_get_alliance_evaluation", ":fac_no"),
    (assign, ":can_ally", reg1),
    (assign, reg0, 0),

    (try_begin),
      (eq, ":can_ally", 1),
      (faction_set_slot, ":fac_no", slot_sof_faction_alliance_target, "fac_player_supporters_faction"),
      (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_alliance_target, ":fac_no"),
      (call_script, "script_change_player_relation_with_faction", ":fac_no", 8),
      (str_store_faction_name, s0, ":fac_no"),
      (display_message, "@Alianza formal sellada con {s0} basada en interes mutuo.", 0xFF3FA36C),
      (assign, reg0, 1),
    (else_try),
      (str_store_faction_name, s1, ":fac_no"),
      (display_message, "@{s1} rechaza la alianza: {s0}", 0xFFD4953A),
    (end_try),
  ]),

  # script_sof_diplomacy_do_set_embargo
  # Embargos estratégicos y contrabando (#21).
  # Input: param1 = target_faction, param2 = smuggle_flag (0 = respetar/imponer embargo, 1 = contrabando clandestino)
  # Output: reg0 = 1 éxito / 0 error
  ("sof_diplomacy_do_set_embargo",
  [
    (store_script_param, ":target_fac", 1),
    (store_script_param, ":smuggle", 2),
    (assign, reg0, 0),

    (try_begin),
      (eq, ":smuggle", 0),
      (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_embargo_target, ":target_fac"),
      (faction_get_slot, ":clergy", "fac_player_supporters_faction", slot_sof_faction_clergy_influence),
      (val_add, ":clergy", 8),
      (val_clamp, ":clergy", -100, 101),
      (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_clergy_influence, ":clergy"),
      (call_script, "script_change_player_relation_with_faction", ":target_fac", -6),
      (str_store_faction_name, s0, ":target_fac"),
      (display_message, "@Embargo comercial decretado contra {s0} (+8 influencia clero/ulemas).", 0xFFD4953A),
      (assign, reg0, 1),
    (else_try),
      # Contrabando clandestino de hierro, madera naval y caballos
      (store_random_in_range, ":profit", 1800, 3201),
      (troop_add_gold, "trp_player", ":profit"),
      (call_script, "script_change_player_honor", -2),
      (faction_get_slot, ":alert", ":target_fac", slot_sof_faction_counterintel_alert),
      (val_add, ":alert", 12),
      (val_clamp, ":alert", 0, 101),
      (faction_set_slot, ":target_fac", slot_sof_faction_counterintel_alert, ":alert"),
      (assign, reg1, ":profit"),
      (display_message, "@Contrabando estrategico completado: +{reg1}d (-2 honor, +12% alerta).", 0xFFD4953A),
      (assign, reg0, 1),
    (end_try),
  ]),

  # script_sof_diplomacy_do_sulh_arbitration
  # Arbitraje de sangre / Sulh y Treguas de Dios (#15).
  # Input: param1 = faction_a, param2 = faction_b
  # Output: reg0 = 1 éxito / 0 cooldown
  ("sof_diplomacy_do_sulh_arbitration",
  [
    (store_script_param, ":fac_a", 1),
    (store_script_param, ":fac_b", 2),
    (store_current_day, ":today"),
    (faction_get_slot, ":cd_day", "fac_player_supporters_faction", slot_sof_faction_sulh_cooldown_day),
    (assign, reg0, 0),

    (try_begin),
      (ge, ":today", ":cd_day"),
      (store_add, ":next_cd", ":today", 14),
      (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_sulh_cooldown_day, ":next_cd"),

      (troop_add_gold, "trp_player", 1200),
      (call_script, "script_change_player_honor", 3),
      (call_script, "script_change_player_relation_with_faction", ":fac_a", 5),
      (call_script, "script_change_player_relation_with_faction", ":fac_b", 5),

      # Reducir fatiga en ambas facciones y sumar favor contable (#36)
      (faction_get_slot, ":ex_a", ":fac_a", slot_sof_faction_war_exhaustion),
      (val_sub, ":ex_a", 10),
      (val_max, ":ex_a", 0),
      (faction_set_slot, ":fac_a", slot_sof_faction_war_exhaustion, ":ex_a"),

      (faction_get_slot, ":ex_b", ":fac_b", slot_sof_faction_war_exhaustion),
      (val_sub, ":ex_b", 10),
      (val_max, ":ex_b", 0),
      (faction_set_slot, ":fac_b", slot_sof_faction_war_exhaustion, ":ex_b"),

      (troop_get_slot, ":fav", "trp_player", slot_sof_accounting_favors),
      (val_add, ":fav", 1),
      (troop_set_slot, "trp_player", slot_sof_accounting_favors, ":fav"),

      (display_message, "@Arbitraje Sulh exitoso: +1200d, +3 honor, +1 favor y relacion con ambas cortes.", 0xFF3FA36C),
      (assign, reg0, 1),
    (else_try),
      (store_sub, reg1, ":cd_day", ":today"),
      (display_message, "@Debes esperar {reg1} dias para convocar otro arbitraje Sulh.", 0xFFD4953A),
    (end_try),
  ]),

  # script_sof_diplomacy_do_waqf_patronage
  # Patronazgo de Santuarios, Hospitales y Madrasas (Waqf, #14).
  # Input: param1 = faction_no, param2 = tier (1=1500d, 2=3500d)
  # Output: reg0 = 1 éxito / 0 sin oro
  ("sof_diplomacy_do_waqf_patronage",
  [
    (store_script_param, ":fac_no", 1),
    (store_script_param, ":tier", 2),
    (assign, ":cost", 1500),
    (assign, ":gain", 12),
    (try_begin),
      (ge, ":tier", 2),
      (assign, ":cost", 3500),
      (assign, ":gain", 25),
    (end_try),

    (store_troop_gold, ":gold", "trp_player"),
    (assign, reg0, 0),
    (try_begin),
      (ge, ":gold", ":cost"),
      (troop_remove_gold, "trp_player", ":cost"),
      (faction_get_slot, ":waqf", ":fac_no", slot_sof_faction_waqf_patronage),
      (val_add, ":waqf", ":gain"),
      (val_clamp, ":waqf", 0, 101),
      (faction_set_slot, ":fac_no", slot_sof_faction_waqf_patronage, ":waqf"),

      (faction_get_slot, ":clergy", ":fac_no", slot_sof_faction_clergy_influence),
      (val_add, ":clergy", 10),
      (val_clamp, ":clergy", -100, 101),
      (faction_set_slot, ":fac_no", slot_sof_faction_clergy_influence, ":clergy"),

      (call_script, "script_change_player_relation_with_faction", ":fac_no", 6),
      (call_script, "script_change_player_honor", 2),
      (str_store_faction_name, s0, ":fac_no"),
      (assign, reg1, ":waqf"),
      (display_message, "@Patronazgo Waqf / Hospital fundado en {s0} (Legitimidad: {reg1}%).", 0xFF3FA36C),
      (assign, reg0, 1),
    (else_try),
      (assign, reg1, ":cost"),
      (display_message, "@Necesitas {reg1}d para fundar este patronazgo Waqf/Hospital.", 0xFFC24B4B),
    (end_try),
  ]),

  # script_sof_diplomacy_do_send_cultural_gift
  # Regalos exóticos y embajadas culturales (#17).
  # Input: param1 = faction_no, param2 = gift_type (SOF_GIFT_*)
  # Output: reg0 = 1 éxito / 0 sin oro
  ("sof_diplomacy_do_send_cultural_gift",
  [
    (store_script_param, ":fac_no", 1),
    (store_script_param, ":gift_type", 2),
    (assign, ":cost", 1200),
    (assign, ":rel_gain", 6),

    # Ajuste cultural al gusto del gobernante
    (try_begin),
      (eq, ":gift_type", SOF_GIFT_ARABIAN_HORSE),
      (assign, ":cost", 2000),
      (assign, ":rel_gain", 10),
    (else_try),
      (eq, ":gift_type", SOF_GIFT_MANUSCRIPTS),
      (this_or_next|eq, ":fac_no", "fac_kingdom_6"),
      (eq, ":fac_no", "fac_kingdom_3"),
      (assign, ":rel_gain", 11),
    (else_try),
      (eq, ":gift_type", SOF_GIFT_BYZANTINE_SILK),
      (this_or_next|eq, ":fac_no", "fac_kingdom_1"),
      (eq, ":fac_no", "fac_kingdom_2"),
      (assign, ":rel_gain", 11),
    (end_try),

    (store_troop_gold, ":gold", "trp_player"),
    (assign, reg0, 0),
    (try_begin),
      (ge, ":gold", ":cost"),
      (troop_remove_gold, "trp_player", ":cost"),
      (call_script, "script_change_player_relation_with_faction", ":fac_no", ":rel_gain"),
      (str_store_faction_name, s0, ":fac_no"),
      (assign, reg1, ":rel_gain"),
      (display_message, "@Embajada cultural recibida en {s0} (+{reg1} relacion).", 0xFF3FA36C),
      (assign, reg0, 1),
    (else_try),
      (assign, reg1, ":cost"),
      (display_message, "@Fondos insuficientes para el presente diplomatico ({reg1}d).", 0xFFC24B4B),
    (end_try),
  ]),

  # script_sof_diplomacy_do_clergy_petition
  # Influencia ante el Patriarcado Latino y los Ulemas (#20).
  # Input: param1 = faction_no, param2 = action_type (SOF_CLERGY_*)
  # Output: reg0 = 1 éxito / 0 influencia insuficiente
  ("sof_diplomacy_do_clergy_petition",
  [
    (store_script_param, ":fac_no", 1),
    (store_script_param, ":act", 2),
    (faction_get_slot, ":clergy", ":fac_no", slot_sof_faction_clergy_influence),
    (assign, reg0, 0),

    (try_begin),
      (ge, ":clergy", 20),
      (val_sub, ":clergy", 15),
      (faction_set_slot, ":fac_no", slot_sof_faction_clergy_influence, ":clergy"),
      (try_begin),
        (eq, ":act", SOF_CLERGY_PEACE_ARBITRATION),
        (call_script, "script_sof_diplomacy_do_propose_hudna", ":fac_no", 35),
      (else_try),
        (eq, ":act", SOF_CLERGY_LIFT_EMBARGO),
        (faction_set_slot, ":fac_no", slot_sof_faction_embargo_target, 0),
        (display_message, "@El Patriarcado / Ulemas levantan las sanciones de embargo.", 0xFF3FA36C),
      (else_try),
        (call_script, "script_change_player_honor", 2),
        (call_script, "script_change_player_relation_with_faction", ":fac_no", 5),
        (display_message, "@Decreto de legitimacion moral obtenido (+2 honor, +5 relacion).", 0xFF3FA36C),
      (end_try),
      (assign, reg0, 1),
    (else_try),
      (display_message, "@Necesitas al menos 20 de influencia ante el Clero / Ulemas (funda Waqf/Hospital).", 0xFFD4953A),
    (end_try),
  ]),

  # script_sof_diplomacy_do_exchange_aman_hostage
  # Intercambio de Huéspedes de Honor (Aman / Rehenes Diplomáticos, #24).
  # Input: param1 = faction_no
  # Output: reg0 = 1 éxito / 0 ya activo
  ("sof_diplomacy_do_exchange_aman_hostage",
  [
    (store_script_param, ":fac_no", 1),
    (faction_get_slot, ":cur_aman", ":fac_no", slot_sof_faction_aman_hostage_trp),
    (assign, reg0, 0),

    (try_begin),
      (eq, ":cur_aman", 0),
      (faction_get_slot, ":leader", ":fac_no", 11),
      (faction_set_slot, ":fac_no", slot_sof_faction_aman_hostage_trp, ":leader"),
      (store_current_day, ":today"),
      (store_add, ":hudna_until", ":today", 40),
      (faction_set_slot, ":fac_no", slot_sof_faction_hudna_until_day, ":hudna_until"),
      (call_script, "script_change_player_relation_with_faction", ":fac_no", 8),
      (str_store_faction_name, s0, ":fac_no"),
      (display_message, "@Intercambio Aman de huespedes de honor con {s0}: pacto blindado 40 dias.", 0xFF3FA36C),
      (assign, reg0, 1),
    (else_try),
      (display_message, "@Ya existe un huesped de honor Aman activo con esta corte.", 0xFFD4953A),
    (end_try),
  ]),

  # script_sof_diplomacy_do_grant_exile_asylum
  # Asilo político y captación de exiliados (#22).
  # Input: param1 = source_faction
  # Output: reg0 = 1 éxito / 0 sin oro
  ("sof_diplomacy_do_grant_exile_asylum",
  [
    (store_script_param, ":src_fac", 1),
    (store_troop_gold, ":gold", "trp_player"),
    (assign, reg0, 0),

    (try_begin),
      (ge, ":gold", 1000),
      (troop_remove_gold, "trp_player", 1000),
      (faction_get_slot, ":cnt", "fac_player_supporters_faction", slot_sof_faction_exile_asylum_count),
      (val_add, ":cnt", 1),
      (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_exile_asylum_count, ":cnt"),

      # Aporta inteligencia del reino de origen a costa de fricción política
      (faction_get_slot, ":mil_i", ":src_fac", slot_sof_faction_spy_mil_intel),
      (val_add, ":mil_i", 20),
      (val_clamp, ":mil_i", 0, 101),
      (faction_set_slot, ":src_fac", slot_sof_faction_spy_mil_intel, ":mil_i"),
      (call_script, "script_change_player_relation_with_faction", ":src_fac", -4),
      (str_store_faction_name, s0, ":src_fac"),
      (display_message, "@Exiliados de {s0} acogidos en tu corte (+20% intel militar, -4 relacion con {s0}).", 0xFF3FA36C),
      (assign, reg0, 1),
    (else_try),
      (display_message, "@Necesitas 1000d para mantener a los exiliados politicos.", 0xFFC24B4B),
    (end_try),
  ]),

  # script_sof_diplomacy_do_external_embassy
  # Embajadas externas de Bizancio, Venecia/Roma y Bagdad (#41) y Cartas de Franquicia (#16).
  # Input: param1 = embassy_bit (SOF_EMBASSY_*)
  # Output: reg0 = 1 éxito / 0 error
  ("sof_diplomacy_do_external_embassy",
  [
    (store_script_param, ":bit", 1),
    (faction_get_slot, ":flags", "fac_player_supporters_faction", slot_sof_faction_embassy_flags),
    (assign, ":has", ":flags"),
    (val_and, ":has", ":bit"),
    (store_troop_gold, ":gold", "trp_player"),
    (assign, reg0, 0),

    (try_begin),
      (gt, ":has", 0),
      (display_message, "@Esta embajada externa o carta de franquicia ya esta activa.", 0xFFD4953A),
    (else_try),
      (lt, ":gold", 2500),
      (display_message, "@Necesitas 2500d para establecer esta embajada externa / franquicia.", 0xFFC24B4B),
    (else_try),
      (troop_remove_gold, "trp_player", 2500),
      (val_or, ":flags", ":bit"),
      (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_embassy_flags, ":flags"),
      (call_script, "script_change_player_honor", 2),
      (try_begin),
        (eq, ":bit", SOF_EMBASSY_BYZANTIUM),
        (display_message, "@Embajada con Bizancio abierta: cupos de seda imperial y subsidio.", 0xFF3FA36C),
      (else_try),
        (eq, ":bit", SOF_EMBASSY_VENICE_ROME),
        (display_message, "@Embajada con Venecia / Roma abierta: respaldo comercial y naval.", 0xFF3FA36C),
      (else_try),
        (eq, ":bit", SOF_EMBASSY_BAGHDAD),
        (display_message, "@Embajada con Bagdad abierta: prestigio diplomatico y rutas orientales.", 0xFF3FA36C),
      (else_try),
        (display_message, "@Carta de Franquicia adquirida: exenciones aduaneras y titulo menor.", 0xFF3FA36C),
      (end_try),
      (assign, reg0, 1),
    (end_try),
  ]),

  # script_sof_diplomacy_do_set_order_commune_stance
  # Rivalidad comercial entre Órdenes Militares y Comunas Italianas (#42).
  # Input: param1 = stance_id (SOF_STANCE_*)
  # Output: reg0 = 1
  ("sof_diplomacy_do_set_order_commune_stance",
  [
    (store_script_param, ":stance", 1),
    (val_clamp, ":stance", SOF_STANCE_NEUTRAL, 4),
    (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_order_commune_stance, ":stance"),

    (try_begin),
      (eq, ":stance", SOF_STANCE_ORDERS),
      (call_script, "script_change_player_relation_with_faction", "fac_kingdom_4", 6),
      (call_script, "script_change_player_relation_with_faction", "fac_kingdom_5", 6),
      (display_message, "@Postura Pro-Ordenes Militares: +6 relacion con Templarios y Hospitalarios.", 0xFF3FA36C),
    (else_try),
      (eq, ":stance", SOF_STANCE_COMMUNES),
      (troop_add_gold, "trp_player", 1500),
      (call_script, "script_change_player_relation_with_faction", "fac_kingdom_4", -4),
      (display_message, "@Postura Pro-Comunas Italianas: +1500d de concesiones portuarias.", 0xFFD4953A),
    (else_try),
      (eq, ":stance", SOF_STANCE_MEDIATOR),
      (troop_add_gold, "trp_player", 600),
      (call_script, "script_change_player_honor", 2),
      (display_message, "@Mediacion entre Ordenes y Comunas: +600d comision y +2 honor.", 0xFF3FA36C),
    (else_try),
      (display_message, "@Postura neutral ante la rivalidad Ordenes-Comunas.", 0xFFEDE6D8),
    (end_try),
    (assign, reg0, 1),
  ]),

  # -------------------------------------------------------------------------
  # 4. DINASTÍA SECULAR VS. CAPÍTULOS DE ÓRDENES MILITARES
  # -------------------------------------------------------------------------

  # script_sof_diplomacy_do_spawn_heir
  # Crea un heredero en trp_sof_pool_heir_01..16 (bloqueado si el jugador gobierna una Orden Militar).
  # Input: param1 = spouse_troop (opcional; si 0 usa slot 30 del jugador)
  # Output: reg0 = heir_troop_no (o 0 si bloqueado/lleno)
  ("sof_diplomacy_do_spawn_heir",
  [
    (store_script_param, ":spouse", 1),
    (assign, reg0, 0),

    # Asimetría histórica: las Órdenes Militares no tienen sucesión dinástica
    (try_begin),
      (this_or_next|eq, "$players_kingdom", "fac_kingdom_4"),
      (eq, "$players_kingdom", "fac_kingdom_5"),
      (display_message, "@Las Ordenes Militares no tienen herederos dinasticos: usa Eleccion de Capitulo.", 0xFFC24B4B),
    (else_try),
      (try_begin),
        (eq, ":spouse", 0),
        (troop_get_slot, ":spouse", "trp_player", 30),
      (end_try),

      # Buscar plaza libre en trp_sof_pool_heir_01..16
      (assign, ":found", 0),
      (try_for_range, ":heir_trp", "trp_sof_pool_heir_01", "trp_sof_pool_chapter_knight_01"),
        (eq, ":found", 0),
        (troop_slot_eq, ":heir_trp", slot_sof_dynasty_parent_id, 0),
        (assign, ":found", ":heir_trp"),
      (end_try),

      (try_begin),
        (gt, ":found", 0),
        (troop_set_slot, ":found", slot_sof_dynasty_parent_id, "trp_player"),
        (troop_set_slot, ":found", slot_sof_dynasty_age, 1),
        (troop_set_slot, ":found", slot_sof_dynasty_tutor_id, "trp_player"),
        (troop_set_slot, ":found", slot_sof_dynasty_education_focus, SOF_EDU_DIPLOMACY),
        (troop_set_slot, ":found", slot_sof_succession_generation, 2),
        # Si no hay designado aún, marcar como heredero principal
        (assign, ":any_desig", 0),
        (try_for_range, ":h2", "trp_sof_pool_heir_01", "trp_sof_pool_chapter_knight_01"),
          (troop_slot_eq, ":h2", slot_sof_heir_designated, 1),
          (assign, ":any_desig", 1),
        (end_try),
        (try_begin),
          (eq, ":any_desig", 0),
          (troop_set_slot, ":found", slot_sof_heir_designated, 1),
        (end_try),
        (assign, reg0, ":found"),
        (display_message, "@Un nuevo heredero ha nacido para tu Casa Dinastica.", 0xFF3FA36C),
      (else_try),
        (display_message, "@No quedan plazas disponibles en el registro de herederos.", 0xFFD4953A),
      (end_try),
    (end_try),
  ]),

  # script_sof_diplomacy_do_assign_heir_tutor
  # Asigna tutor, enfoque educativo y opcionalmente designa heredero principal.
  # Input: param1 = heir_troop, param2 = tutor_troop, param3 = edu_focus (SOF_EDU_*)
  # Output: reg0 = 1 éxito / 0 inválido
  ("sof_diplomacy_do_assign_heir_tutor",
  [
    (store_script_param, ":heir_trp", 1),
    (store_script_param, ":tutor_trp", 2),
    (store_script_param, ":focus", 3),
    (assign, reg0, 0),

    (try_begin),
      (is_between, ":heir_trp", "trp_sof_pool_heir_01", "trp_sof_pool_chapter_knight_01"),
      (troop_get_slot, ":parent", ":heir_trp", slot_sof_dynasty_parent_id),
      (gt, ":parent", 0),
      (val_clamp, ":focus", SOF_EDU_MARTIAL, 5),
      (troop_set_slot, ":heir_trp", slot_sof_dynasty_tutor_id, ":tutor_trp"),
      (troop_set_slot, ":heir_trp", slot_sof_dynasty_education_focus, ":focus"),

      # Designar como heredero principal
      (try_for_range, ":h2", "trp_sof_pool_heir_01", "trp_sof_pool_chapter_knight_01"),
        (troop_set_slot, ":h2", slot_sof_heir_designated, 0),
      (end_try),
      (troop_set_slot, ":heir_trp", slot_sof_heir_designated, 1),
      (display_message, "@Tutoria y enfoque educativo asignados al heredero designado.", 0xFF3FA36C),
      (assign, reg0, 1),
    (else_try),
      (display_message, "@No hay un heredero activo valido para asignar tutor.", 0xFFC24B4B),
    (end_try),
  ]),

  # script_sof_diplomacy_do_arrange_dynastic_marriage
  # Negocia boda dinástica con un reino secular (bloqueada para Órdenes Militares).
  # Input: param1 = heir_troop, param2 = target_faction
  # Output: reg0 = 1 éxito / 0 bloqueado
  ("sof_diplomacy_do_arrange_dynastic_marriage",
  [
    (store_script_param, ":heir_trp", 1),
    (store_script_param, ":target_fac", 2),
    (assign, reg0, 0),

    (try_begin),
      (this_or_next|eq, ":target_fac", "fac_kingdom_4"),
      (eq, ":target_fac", "fac_kingdom_5"),
      (display_message, "@Imposible pactar boda dinastica con una Orden Militar monastica.", 0xFFC24B4B),
    (else_try),
      (is_between, ":heir_trp", "trp_sof_pool_heir_01", "trp_sof_pool_chapter_knight_01"),
      (troop_get_slot, ":parent", ":heir_trp", slot_sof_dynasty_parent_id),
      (gt, ":parent", 0),
      (store_troop_gold, ":gold", "trp_player"),
      (ge, ":gold", 2000),
      (troop_remove_gold, "trp_player", 2000),
      (faction_get_slot, ":leader", ":target_fac", 11),
      (troop_set_slot, ":heir_trp", slot_sof_dynasty_betrothed_id, ":leader"),
      (call_script, "script_change_player_relation_with_faction", ":target_fac", 15),
      (store_current_day, ":today"),
      (store_add, ":hudna", ":today", 50),
      (faction_set_slot, ":target_fac", slot_sof_faction_hudna_until_day, ":hudna"),
      (str_store_faction_name, s0, ":target_fac"),
      (display_message, "@Compromiso dinastico sellado con {s0} (+15 relacion y paz garantizada 50d).", 0xFF3FA36C),
      (assign, reg0, 1),
    (else_try),
      (display_message, "@Se requiere un heredero activo y 2000d de dote para la boda dinastica.", 0xFFD4953A),
    (end_try),
  ]),

  # script_sof_diplomacy_do_chapter_vote_campaign
  # Exclusivo para Órdenes Militares (fac_kingdom_4 Templarios / fac_kingdom_5 Hospitalarios):
  # Gana el voto de un Comendador del pool trp_sof_pool_chapter_knight_01..12.
  # Input: param1 = order_faction, param2 = commander_troop (0 = siguiente sin convencer)
  # Output: reg0 = 1 éxito / 0 error
  ("sof_diplomacy_do_chapter_vote_campaign",
  [
    (store_script_param, ":order_fac", 1),
    (store_script_param, ":cmdr_trp", 2),
    (assign, reg0, 0),

    (try_begin),
      (neq, ":order_fac", "fac_kingdom_4"),
      (neq, ":order_fac", "fac_kingdom_5"),
      (display_message, "@Solo Templarios y Hospitalarios se gobiernan por Eleccion de Capitulo.", 0xFFC24B4B),
    (else_try),
      (try_begin),
        (eq, ":cmdr_trp", 0),
        (try_for_range, ":ck", "trp_sof_pool_chapter_knight_01", "trp_sof_pool_nemesis_01"),
          (eq, ":cmdr_trp", 0),
          (troop_slot_eq, ":ck", slot_sof_dynasty_parent_id, ":order_fac"),
          (neg|troop_slot_eq, ":ck", slot_sof_dynasty_tutor_id, "trp_player"),
          (assign, ":cmdr_trp", ":ck"),
        (end_try),
      (end_try),

      (store_troop_gold, ":gold", "trp_player"),
      (try_begin),
        (eq, ":cmdr_trp", 0),
        (display_message, "@Ya cuentas con el apoyo de todos los Comendadores de esta Orden.", 0xFF3FA36C),
      (else_try),
        (lt, ":gold", 1500),
        (display_message, "@Necesitas 1500d de donacion a la Encomienda para asegurar el voto de Capitulo.", 0xFFC24B4B),
      (else_try),
        (troop_remove_gold, "trp_player", 1500),
        (troop_set_slot, ":cmdr_trp", slot_sof_dynasty_tutor_id, "trp_player"),
        (faction_set_slot, ":order_fac", slot_sof_faction_chapter_grandmaster_cand, "trp_player"),
        (call_script, "script_sof_diplomacy_get_dynasty_or_chapter_status", ":order_fac"),
        (str_store_faction_name, s0, ":order_fac"),
        (display_message, "@Comendador de {s0} comprometido en Capitulo. Votos: {reg1}/{reg2}.", 0xFF3FA36C),
        (assign, reg0, 1),
      (end_try),
    (end_try),
  ]),

  # -------------------------------------------------------------------------
  # 5. INTRIGA ABIERTA, ESPIONAJE Y MASYAF / HASHASHIN
  # -------------------------------------------------------------------------

  # script_sof_diplomacy_do_deploy_agent
  # Despliega un agente de trp_sof_pool_agent_01..16 en target_faction con un rol.
  # Input: param1 = target_faction, param2 = agent_role (SOF_AGENT_ROLE_*)
  # Output: reg0 = agent_troop_no (o 0 si no hay libres / sin oro)
  ("sof_diplomacy_do_deploy_agent",
  [
    (store_script_param, ":target_fac", 1),
    (store_script_param, ":role", 2),
    (val_clamp, ":role", SOF_AGENT_ROLE_ECONOMIC, 5),
    (assign, reg0, 0),

    (store_troop_gold, ":gold", "trp_player"),
    (assign, ":found", 0),
    (try_for_range, ":ag", "trp_sof_pool_agent_01", "trp_sof_pool_sworn_guard_01"),
      (eq, ":found", 0),
      (troop_slot_eq, ":ag", slot_sof_agent_state, SOF_AGENT_STATE_IDLE),
      (assign, ":found", ":ag"),
    (end_try),

    (try_begin),
      (eq, ":found", 0),
      (display_message, "@Todos los agentes de tu red (16) estan desplegados o comprometidos.", 0xFFD4953A),
    (else_try),
      (lt, ":gold", 800),
      (display_message, "@Necesitas 800d para infiltrar un agente en esta corte.", 0xFFC24B4B),
    (else_try),
      (troop_remove_gold, "trp_player", 800),
      (troop_set_slot, ":found", slot_sof_agent_state, SOF_AGENT_STATE_DEPLOYED),
      (troop_set_slot, ":found", slot_sof_agent_target_faction, ":target_fac"),
      (troop_set_slot, ":found", slot_sof_dynasty_education_focus, ":role"),
      (troop_set_slot, ":found", slot_sof_chapter_vote_weight, 75),

      # Elevar nivel personal de red de espionaje (slot_sof_spy_network_level = 485)
      (troop_get_slot, ":net_lvl", "trp_player", slot_sof_spy_network_level),
      (val_add, ":net_lvl", 1),
      (val_clamp, ":net_lvl", 0, 16),
      (troop_set_slot, "trp_player", slot_sof_spy_network_level, ":net_lvl"),

      (str_store_faction_name, s0, ":target_fac"),
      (assign, reg1, ":net_lvl"),
      (display_message, "@Agente infiltrado en {s0} (red activa: {reg1} agentes).", 0xFF3FA36C),
      (assign, reg0, ":found"),
    (end_try),
  ]),

  # script_sof_diplomacy_do_covert_operation
  # Ejecuta operaciones encubiertas contra target_faction:
  #   1 = Sabotaje de suministros de campaña
  #   2 = Secuestro de lord/princesa (cooldown 30-60d, alerta creciente, respeta asimetría Órdenes)
  #   3 = Fomentar traición en crisis (respeta inmunidad post-defección)
  #   4 = Rescate / chantaje de cautivo secuestrado
  # Input: param1 = target_faction, param2 = op_type (SOF_COVERT_*)
  # Output: reg0 = 1 éxito / 0 fallo o bloqueado
  ("sof_diplomacy_do_covert_operation",
  [
    (store_script_param, ":target_fac", 1),
    (store_script_param, ":op_type", 2),
    (store_current_day, ":today"),
    (store_troop_gold, ":gold", "trp_player"),
    (faction_get_slot, ":alert", ":target_fac", slot_sof_faction_counterintel_alert),
    (assign, reg0, 0),

    (try_begin),
      # --- 1. Sabotaje de suministros de campaña ---
      (eq, ":op_type", SOF_COVERT_SABOTAGE_SUPPLY),
      (try_begin),
        (lt, ":gold", 1200),
        (display_message, "@Necesitas 1200d para financiar sabotaje de suministros.", 0xFFC24B4B),
      (else_try),
        (troop_remove_gold, "trp_player", 1200),
        (store_random_in_range, ":roll", 0, 100),
        (store_sub, ":chance", 80, ":alert"),
        (val_clamp, ":chance", 20, 90),
        (try_begin),
          (lt, ":roll", ":chance"),
          (faction_set_slot, ":target_fac", slot_sof_faction_sabotage_supply_days, 14),
          (faction_get_slot, ":ex", ":target_fac", slot_sof_faction_war_exhaustion),
          (val_add, ":ex", 10),
          (val_clamp, ":ex", 0, 101),
          (faction_set_slot, ":target_fac", slot_sof_faction_war_exhaustion, ":ex"),
          (val_add, ":alert", 15),
          (val_clamp, ":alert", 0, 101),
          (faction_set_slot, ":target_fac", slot_sof_faction_counterintel_alert, ":alert"),
          (str_store_faction_name, s0, ":target_fac"),
          (display_message, "@Sabotaje exitoso en {s0}: suministros mermados 14 dias (+10% fatiga).", 0xFF3FA36C),
          (assign, reg0, 1),
        (else_try),
          (call_script, "script_change_player_honor", -3),
          (call_script, "script_change_player_relation_with_faction", ":target_fac", -8),
          (display_message, "@Sabotaje descubierto por la contrainteligencia (-3 honor, -8 relacion).", 0xFFC24B4B),
        (end_try),
      (end_try),

    (else_try),
      # --- 2. Secuestro encubierto de lord o princesa ---
      (eq, ":op_type", SOF_COVERT_KIDNAP_NOBLE),
      (faction_get_slot, ":cd_day", ":target_fac", slot_sof_faction_kidnap_cooldown_day),
      (faction_get_slot, ":cur_cap", ":target_fac", slot_sof_faction_kidnap_captive_trp),
      (try_begin),
        (lt, ":today", ":cd_day"),
        (store_sub, reg1, ":cd_day", ":today"),
        (display_message, "@Vigilancia maxima en este reino: cooldown de secuestro {reg1} dias.", 0xFFD4953A),
      (else_try),
        (gt, ":cur_cap", 0),
        (display_message, "@Ya retienes un cautivo de esta faccion: cobra rescate o chantaje primero.", 0xFFD4953A),
      (else_try),
        (lt, ":gold", 3500),
        (display_message, "@Necesitas 3500d para preparar una operacion de secuestro encubierto.", 0xFFC24B4B),
      (else_try),
        (troop_remove_gold, "trp_player", 3500),
        (store_random_in_range, ":cd_add", 30, 61),
        (store_add, ":next_cd", ":today", ":cd_add"),
        (faction_set_slot, ":target_fac", slot_sof_faction_kidnap_cooldown_day, ":next_cd"),

        # Alerta creciente y duro costo de honor
        (val_add, ":alert", 25),
        (val_clamp, ":alert", 0, 101),
        (faction_set_slot, ":target_fac", slot_sof_faction_counterintel_alert, ":alert"),
        (call_script, "script_change_player_honor", -10),
        (call_script, "script_change_player_relation_with_faction", ":target_fac", -15),

        (store_random_in_range, ":roll", 0, 100),
        (store_sub, ":chance", 75, ":alert"),
        (val_clamp, ":chance", 15, 80),
        (try_begin),
          (lt, ":roll", ":chance"),
          (faction_get_slot, ":leader", ":target_fac", 11),
          (faction_set_slot, ":target_fac", slot_sof_faction_kidnap_captive_trp, ":leader"),
          (str_store_faction_name, s0, ":target_fac"),
          (try_begin),
            (this_or_next|eq, ":target_fac", "fac_kingdom_4"),
            (eq, ":target_fac", "fac_kingdom_5"),
            (display_message, "@Comendador de {s0} secuestrado (sin princesas en Ordenes). Listo para rescate o tregua.", 0xFFD4953A),
          (else_try),
            (display_message, "@Noble / princesa de {s0} secuestrado (-10 honor). Puedes exigir rescate o hudna.", 0xFFD4953A),
          (end_try),
          (assign, reg0, 1),
        (else_try),
          # Fallo: captura de un agente desplegado si existe
          (assign, ":caught", 0),
          (try_for_range, ":ag", "trp_sof_pool_agent_01", "trp_sof_pool_sworn_guard_01"),
            (eq, ":caught", 0),
            (troop_slot_eq, ":ag", slot_sof_agent_state, SOF_AGENT_STATE_DEPLOYED),
            (troop_slot_eq, ":ag", slot_sof_agent_target_faction, ":target_fac"),
            (troop_set_slot, ":ag", slot_sof_agent_state, SOF_AGENT_STATE_CAPTURED),
            (assign, ":caught", 1),
          (end_try),
          (display_message, "@Secuestro frustrado: guardia en alerta, -10 honor y agente comprometido.", 0xFFC24B4B),
        (end_try),
      (end_try),

    (else_try),
      # --- 3. Fomentar traición en crisis (respeta inmunidad post-defección) ---
      (eq, ":op_type", SOF_COVERT_FOMENT_TREASON),
      (faction_get_slot, ":imm_day", ":target_fac", slot_sof_faction_defection_immunity_day),
      (faction_get_slot, ":exhaust", ":target_fac", slot_sof_faction_war_exhaustion),
      (try_begin),
        (lt, ":today", ":imm_day"),
        (display_message, "@La faccion tiene inmunidad post-defeccion activa para evitar colapso en cadena.", 0xFFD4953A),
      (else_try),
        (lt, ":exhaust", 35),
        (display_message, "@La fatiga de guerra rival (<35%) es demasiado baja para fomentar una traicion.", 0xFFD4953A),
      (else_try),
        (lt, ":gold", 3000),
        (display_message, "@Necesitas 3000d en sobornos para fomentar una traicion interna.", 0xFFC24B4B),
      (else_try),
        (troop_remove_gold, "trp_player", 3000),
        (store_add, ":new_imm", ":today", 45),
        (faction_set_slot, ":target_fac", slot_sof_faction_defection_immunity_day, ":new_imm"),
        (val_add, ":exhaust", 18),
        (val_clamp, ":exhaust", 0, 101),
        (faction_set_slot, ":target_fac", slot_sof_faction_war_exhaustion, ":exhaust"),
        (call_script, "script_change_player_honor", -5),
        (str_store_faction_name, s0, ":target_fac"),
        (display_message, "@Faccion interna sobornada en {s0}: +18% fatiga y crisis cortesana (inmunidad 45d).", 0xFF3FA36C),
        (assign, reg0, 1),
      (end_try),

    (else_try),
      # --- 4. Cobrar rescate / chantaje por cautivo secuestrado ---
      (eq, ":op_type", SOF_COVERT_RANSOM_CAPTIVE),
      (faction_get_slot, ":cur_cap", ":target_fac", slot_sof_faction_kidnap_captive_trp),
      (try_begin),
        (gt, ":cur_cap", 0),
        (faction_set_slot, ":target_fac", slot_sof_faction_kidnap_captive_trp, 0),
        (troop_add_gold, "trp_player", 6500),
        (store_add, ":hudna", ":today", 30),
        (faction_set_slot, ":target_fac", slot_sof_faction_hudna_until_day, ":hudna"),
        (str_store_faction_name, s0, ":target_fac"),
        (display_message, "@Rescate cobrado de {s0}: +6500d y tregua forzada de 30 dias.", 0xFF3FA36C),
        (assign, reg0, 1),
      (else_try),
        (display_message, "@No retienes ningun cautivo encubierto de esta faccion.", 0xFFD4953A),
      (end_try),
    (end_try),
  ]),

  # script_sof_diplomacy_do_masyaf_deal
  # Tratos con Masyaf / Hashashin (#19): inteligencia, inmunidad o "daga en la almohada".
  # Input: param1 = target_faction, param2 = deal_type (SOF_MASYAF_*)
  # Output: reg0 = 1 éxito / 0 error
  ("sof_diplomacy_do_masyaf_deal",
  [
    (store_script_param, ":target_fac", 1),
    (store_script_param, ":deal", 2),
    (store_current_day, ":today"),
    (store_troop_gold, ":gold", "trp_player"),
    (faction_get_slot, ":m_rel", "fac_player_supporters_faction", slot_sof_faction_masyaf_relation),
    (assign, reg0, 0),

    (try_begin),
      (eq, ":deal", SOF_MASYAF_INTEL),
      (try_begin),
        (ge, ":gold", 1500),
        (troop_remove_gold, "trp_player", 1500),
        (faction_set_slot, ":target_fac", slot_sof_faction_spy_econ_intel, 90),
        (faction_set_slot, ":target_fac", slot_sof_faction_spy_mil_intel, 90),
        (val_add, ":m_rel", 8),
        (val_clamp, ":m_rel", -100, 101),
        (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_masyaf_relation, ":m_rel"),
        (str_store_faction_name, s0, ":target_fac"),
        (display_message, "@Masyaf entrega inteligencia total sobre {s0} (Econ/Mil 90%, +8 rel Masyaf).", 0xFF3FA36C),
        (assign, reg0, 1),
      (else_try),
        (display_message, "@Masyaf exige 1500d por inteligencia diplomatica.", 0xFFC24B4B),
      (end_try),

    (else_try),
      (eq, ":deal", SOF_MASYAF_IMMUNITY),
      (try_begin),
        (ge, ":gold", 2500),
        (troop_remove_gold, "trp_player", 2500),
        (store_add, ":imm_until", ":today", 60),
        (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_hashashin_immunity_day, ":imm_until"),
        (val_add, ":m_rel", 10),
        (val_clamp, ":m_rel", -100, 101),
        (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_masyaf_relation, ":m_rel"),
        (display_message, "@Pacto de inmunidad sellado con el Viejo de la Montana por 60 dias.", 0xFF3FA36C),
        (assign, reg0, 1),
      (else_try),
        (display_message, "@Masyaf exige 2500d por inmunidad de 60 dias.", 0xFFC24B4B),
      (end_try),

    (else_try),
      # Daga en la almohada: fuerza retirada / tregua sin asesinato
      (eq, ":deal", SOF_MASYAF_PILLOW_DAGGER),
      (try_begin),
        (lt, ":m_rel", 10),
        (display_message, "@Necesitas relacion >= 10 con Masyaf para solicitar la Daga en la Almohada.", 0xFFD4953A),
      (else_try),
        (lt, ":gold", 4000),
        (display_message, "@Masyaf exige 4000d por la advertencia de la Daga en la Almohada.", 0xFFC24B4B),
      (else_try),
        (troop_remove_gold, "trp_player", 4000),
        (store_add, ":hudna", ":today", 40),
        (faction_set_slot, ":target_fac", slot_sof_faction_hudna_until_day, ":hudna"),
        (store_relation, ":rel", ":target_fac", "fac_player_supporters_faction"),
        (try_begin),
          (lt, ":rel", 0),
          (call_script, "script_diplomacy_start_peace_between_kingdoms", "fac_player_supporters_faction", ":target_fac", 0),
        (end_try),
        (str_store_faction_name, s0, ":target_fac"),
        (display_message, "@Daga en la almohada colocada en {s0}: el gobernante firma hudna de 40 dias sin derramar sangre.", 0xFF3FA36C),
        (assign, reg0, 1),
      (end_try),
    (end_try),
  ]),

  # -------------------------------------------------------------------------
  # 6. TICKS ESCALONADOS (24h y 168h — CERO try_for_parties)
  # -------------------------------------------------------------------------

  # script_sof_diplomacy_do_daily_tick
  # Ejecutado cada 24h: fatiga de guerra, contrainteligencia, progreso de agentes y eventos.
  ("sof_diplomacy_do_daily_tick",
  [
    (store_current_day, ":today"),

    # 1) Actualizar fatiga, sabotaje y alerta de contrainteligencia por reino
    (try_for_range, ":fac_no", "fac_kingdom_1", "fac_kingdoms_end"),
      (faction_get_slot, ":exhaust", ":fac_no", slot_sof_faction_war_exhaustion),
      (assign, ":in_war", 0),
      (try_for_range, ":other_fac", "fac_player_supporters_faction", "fac_kingdoms_end"),
        (neq, ":fac_no", ":other_fac"),
        (store_relation, ":r", ":fac_no", ":other_fac"),
        (lt, ":r", 0),
        (assign, ":in_war", 1),
      (end_try),

      (try_begin),
        (eq, ":in_war", 1),
        (val_add, ":exhaust", 1),
      (else_try),
        (val_sub, ":exhaust", 2),
      (end_try),
      (val_clamp, ":exhaust", 0, 101),
      (faction_set_slot, ":fac_no", slot_sof_faction_war_exhaustion, ":exhaust"),

      # Decaimiento lento de contrainteligencia
      (faction_get_slot, ":alert", ":fac_no", slot_sof_faction_counterintel_alert),
      (try_begin),
        (gt, ":alert", 10),
        (val_sub, ":alert", 1),
        (faction_set_slot, ":fac_no", slot_sof_faction_counterintel_alert, ":alert"),
      (end_try),

      # Cuenta atrás de sabotaje de suministros
      (faction_get_slot, ":sab", ":fac_no", slot_sof_faction_sabotage_supply_days),
      (try_begin),
        (gt, ":sab", 0),
        (val_sub, ":sab", 1),
        (faction_set_slot, ":fac_no", slot_sof_faction_sabotage_supply_days, ":sab"),
      (end_try),
    (end_try),

    # 2) Progreso diario de agentes desplegados (16 plazas acotadas)
    (try_for_range, ":ag_trp", "trp_sof_pool_agent_01", "trp_sof_pool_sworn_guard_01"),
      (troop_slot_eq, ":ag_trp", slot_sof_agent_state, SOF_AGENT_STATE_DEPLOYED),
      (troop_get_slot, ":tfac", ":ag_trp", slot_sof_agent_target_faction),
      (is_between, ":tfac", "fac_kingdom_1", "fac_kingdoms_end"),
      (troop_get_slot, ":role", ":ag_trp", slot_sof_dynasty_education_focus),
      (try_begin),
        (eq, ":role", SOF_AGENT_ROLE_ECONOMIC),
        (faction_get_slot, ":ei", ":tfac", slot_sof_faction_spy_econ_intel),
        (val_add, ":ei", 4),
        (val_clamp, ":ei", 0, 101),
        (faction_set_slot, ":tfac", slot_sof_faction_spy_econ_intel, ":ei"),
      (else_try),
        (eq, ":role", SOF_AGENT_ROLE_MILITARY),
        (faction_get_slot, ":mi", ":tfac", slot_sof_faction_spy_mil_intel),
        (val_add, ":mi", 4),
        (val_clamp, ":mi", 0, 101),
        (faction_set_slot, ":tfac", slot_sof_faction_spy_mil_intel, ":mi"),
      (else_try),
        (eq, ":role", SOF_AGENT_ROLE_COUNTERINTEL),
        (faction_get_slot, ":al", ":tfac", slot_sof_faction_counterintel_alert),
        (val_sub, ":al", 2),
        (val_clamp, ":al", 0, 101),
        (faction_set_slot, ":tfac", slot_sof_faction_counterintel_alert, ":al"),
      (end_try),
    (end_try),

    # 3) Expiración de evento activo del Levante
    (faction_get_slot, ":ev_id", "fac_player_supporters_faction", slot_sof_faction_levant_event_id),
    (try_begin),
      (gt, ":ev_id", SOF_EVENT_NONE),
      (faction_get_slot, ":ev_until", "fac_player_supporters_faction", slot_sof_faction_levant_event_until_day),
      (ge, ":today", ":ev_until"),
      (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_levant_event_id, SOF_EVENT_NONE),
    (end_try),
  ]),

  # script_sof_diplomacy_do_weekly_tick
  # Ejecutado cada 168h: envejecimiento de herederos, elecciones de Capítulo y eventos del Levante.
  ("sof_diplomacy_do_weekly_tick",
  [
    (store_current_day, ":today"),

    # 1) Envejecimiento gradual de herederos en campaña (+1 año cada ~12 semanas vía azar controlado)
    (try_for_range, ":heir_trp", "trp_sof_pool_heir_01", "trp_sof_pool_chapter_knight_01"),
      (troop_get_slot, ":parent", ":heir_trp", slot_sof_dynasty_parent_id),
      (gt, ":parent", 0),
      (store_random_in_range, ":age_roll", 0, 12),
      (try_begin),
        (eq, ":age_roll", 0),
        (troop_get_slot, ":age", ":heir_trp", slot_sof_dynasty_age),
        (val_add, ":age", 1),
        (troop_set_slot, ":heir_trp", slot_sof_dynasty_age, ":age"),
      (end_try),
    (end_try),

    # 2) Resolución periódica de Elección de Capítulo en Órdenes Militares (fac_kingdom_4, 5)
    (try_for_range, ":ord_fac", "fac_kingdom_4", "fac_kingdom_6"),
      (faction_get_slot, ":elec_day", ":ord_fac", slot_sof_faction_chapter_election_day),
      (ge, ":today", ":elec_day"),
      (store_add, ":next_elec", ":today", 60),
      (faction_set_slot, ":ord_fac", slot_sof_faction_chapter_election_day, ":next_elec"),
      (call_script, "script_sof_diplomacy_get_dynasty_or_chapter_status", ":ord_fac"),
      (assign, ":pv", reg1),
      (assign, ":tv", reg2),
      (store_mul, ":pv2", ":pv", 2),
      (try_begin),
        (gt, ":tv", 0),
        (ge, ":pv2", ":tv"),
        (call_script, "script_change_player_relation_with_faction", ":ord_fac", 10),
        (str_store_faction_name, s0, ":ord_fac"),
        (display_message, "@Capitulo de {s0}: tu faccion gana la eleccion de Comendadores (+10 relacion).", 0xFF3FA36C),
      (end_try),
    (end_try),

    # 3) Rotación de eventos históricos dinámicos del Levante (#39/#96/#97)
    (faction_get_slot, ":cur_ev", "fac_player_supporters_faction", slot_sof_faction_levant_event_id),
    (try_begin),
      (eq, ":cur_ev", SOF_EVENT_NONE),
      (store_random_in_range, ":ev_roll", 0, 100),
      (lt, ":ev_roll", 35),
      (store_random_in_range, ":new_ev", SOF_EVENT_CRUSADER_FLEET, 6),
      (store_add, ":until_d", ":today", 21),
      (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_levant_event_id, ":new_ev"),
      (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_levant_event_until_day, ":until_d"),
      (call_script, "script_sof_diplomacy_get_levant_event_status"),
      (display_message, "@Evento del Levante: {s0} - {s1}", 0xFFD4953A),
    (end_try),
  ]),
]


# ===========================================================================
# TRIGGERS ESCALONADOS (SOF_DIPLOMACY_SIMPLE_TRIGGERS / SOF_DIPLOMACY_TRIGGERS)
# ===========================================================================
SOF_DIPLOMACY_SIMPLE_TRIGGERS = [
  (24,
  [
    (call_script, "script_sof_diplomacy_do_daily_tick"),
  ]),

  (168,
  [
    (call_script, "script_sof_diplomacy_do_weekly_tick"),
  ]),
]

SOF_DIPLOMACY_TRIGGERS = []


# ===========================================================================
# MENÚS MÍNIMOS DE PRUEBA (SOF_DIPLOMACY_MENUS — sin presentaciones complejas)
# ===========================================================================
SOF_DIPLOMACY_MENUS = [

  ("sof_diplomacy_camp_hub", 0,
    "Diplomacia Viva, Dinastia e Intriga (Spec #9)^{s10}",
    "none",
    [
      (call_script, "script_sof_diplomacy_get_levant_event_status"),
      (str_store_string, s9, "@Evento: {s0} ({reg1}d) | Embajadas: {reg2} | Exiliados: {reg4}"),
      (call_script, "script_sof_diplomacy_get_intrigue_overview", "fac_kingdom_6"),
      (str_store_string, s8, "@{s0}^{s1}"),
      (call_script, "script_sof_diplomacy_get_dynasty_or_chapter_status", "fac_player_supporters_faction"),
      (str_store_string, s10, "@{s9}^{s0}: {s1}^{s8}"),
    ],
    [
      ("sof_dip_hudna_ayyubid", [], "Proponer_Hudna_40d_al_Sultanato_Ayubi.",
      [
        (call_script, "script_sof_diplomacy_do_propose_hudna", "fac_kingdom_6", 40),
        (jump_to_menu, "mnu_sof_diplomacy_camp_hub"),
      ]),

      ("sof_dip_sulh", [], "Mediar_arbitraje_Sulh_(Jerusalen_-_Ayubies).",
      [
        (call_script, "script_sof_diplomacy_do_sulh_arbitration", "fac_kingdom_1", "fac_kingdom_6"),
        (jump_to_menu, "mnu_sof_diplomacy_camp_hub"),
      ]),

      ("sof_dip_waqf", [], "Fundar_Patronazgo_Waqf_/_Hospital_en_Jerusalen_(1500d).",
      [
        (call_script, "script_sof_diplomacy_do_waqf_patronage", "fac_kingdom_1", 1),
        (jump_to_menu, "mnu_sof_diplomacy_camp_hub"),
      ]),

      ("sof_dip_embassy_byz", [], "Abrir_Embajada_Externa_con_Bizancio_(2500d).",
      [
        (call_script, "script_sof_diplomacy_do_external_embassy", SOF_EMBASSY_BYZANTIUM),
        (jump_to_menu, "mnu_sof_diplomacy_camp_hub"),
      ]),

      ("sof_dip_spawn_heir", [], "Registrar_heredero_dinastico_(reinos_seculares).",
      [
        (call_script, "script_sof_diplomacy_do_spawn_heir", 0),
        (jump_to_menu, "mnu_sof_diplomacy_camp_hub"),
      ]),

      ("sof_dip_chapter_templar", [], "Cabildear_voto_de_Capitulo_en_Templarios_(1500d).",
      [
        (call_script, "script_sof_diplomacy_do_chapter_vote_campaign", "fac_kingdom_4", 0),
        (jump_to_menu, "mnu_sof_diplomacy_camp_hub"),
      ]),

      ("sof_dip_deploy_agent", [], "Infiltrar_agente_de_espionaje_economico_en_Ayubies_(800d).",
      [
        (call_script, "script_sof_diplomacy_do_deploy_agent", "fac_kingdom_6", SOF_AGENT_ROLE_ECONOMIC),
        (jump_to_menu, "mnu_sof_diplomacy_camp_hub"),
      ]),

      ("sof_dip_masyaf_intel", [], "Trato_con_Masyaf:_comprar_inteligencia_(1500d).",
      [
        (call_script, "script_sof_diplomacy_do_masyaf_deal", "fac_kingdom_6", SOF_MASYAF_INTEL),
        (jump_to_menu, "mnu_sof_diplomacy_camp_hub"),
      ]),

      ("sof_dip_back", [], "Volver_al_campamento.",
      [
        (jump_to_menu, "mnu_camp"),
      ]),
    ],
  ),
]


# ===========================================================================
# DIÁLOGOS MÍNIMOS DE PRUEBA (SOF_DIPLOMACY_DIALOGS)
# ===========================================================================
SOF_DIPLOMACY_DIALOGS = [

  [anyone, "sof_diplomacy_lord_hub",
    [
      (store_faction_of_troop, ":fac", "$g_talk_troop"),
      (call_script, "script_sof_diplomacy_get_kingdom_status", ":fac"),
    ],
    "Hablemos de tratados y asuntos de estado. ({s3})",
    "sof_diplomacy_lord_options", []],

  [plyr|anyone, "sof_diplomacy_lord_options", [],
    "Propongo una tregua hudna formal de 35 dias.",
    "sof_diplomacy_lord_reply",
    [
      (store_faction_of_troop, ":fac", "$g_talk_troop"),
      (call_script, "script_sof_diplomacy_do_propose_hudna", ":fac", 35),
    ]],

  [plyr|anyone, "sof_diplomacy_lord_options", [],
    "Propongo una alianza formal basada en intereses comunes.",
    "sof_diplomacy_lord_reply",
    [
      (store_faction_of_troop, ":fac", "$g_talk_troop"),
      (call_script, "script_sof_diplomacy_do_negotiate_alliance", ":fac"),
    ]],

  [plyr|anyone, "sof_diplomacy_lord_options", [],
    "Ofrezco presentes culturales y embajada para fortalecer lazos (1200d).",
    "sof_diplomacy_lord_reply",
    [
      (store_faction_of_troop, ":fac", "$g_talk_troop"),
      (call_script, "script_sof_diplomacy_do_send_cultural_gift", ":fac", SOF_GIFT_FALCONS),
    ]],

  [plyr|anyone, "sof_diplomacy_lord_options", [],
    "Propongo intercambio de huespedes de honor Aman (40 dias).",
    "sof_diplomacy_lord_reply",
    [
      (store_faction_of_troop, ":fac", "$g_talk_troop"),
      (call_script, "script_sof_diplomacy_do_exchange_aman_hostage", ":fac"),
    ]],

  [anyone, "sof_diplomacy_lord_reply", [],
    "Nuestros escribanos dejaran constancia de lo acordado.",
    "lord_pretalk", []],

  [plyr|anyone, "sof_diplomacy_lord_options", [],
    "Volvamos a otros asuntos.",
    "lord_pretalk", []],
]
