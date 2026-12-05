# -*- coding: utf-8 -*-
"""Módulo de Casa, Corte Cultural, Guarniciones, Compañeros y Capitanes (Specs #7 y #8).

Contiene la lógica desacoplada de UI para:
  - Spec #7 (household-advisors-and-garrisons):
    * Ayudante de Campamento (Rango 1+): cofre portátil, forrajeo limpio y raciones.
    * Corte Cultural Evolutiva (Cruzada: Senescal/Condestable/Mariscal/Canciller/Chambelán
      vs. Islámica: Wazir/Atabeg/Hajib/Qadi/Muhtasib) respaldada por trp_sof_pool_advisor_01..12.
    * Poderes únicos por cargo con cooldown de 7 días.
    * Consejero proactivo (paz vs. guerra) con acciones Aprobar y Delegar.
    * Reclutadores regionales, guarniciones y patrullas con topes sanos por rango,
      bloqueo en Freelancer, mantenimiento real (slot 300 = trp_player) y guardia party_id > 0.
    * Audiencias de corte (Cour des Bourgeois / Mazalim), convivencia cultural (#38)
      y flujo pacífico de refugiados (#40).
  - Spec #8 (companions-and-captains):
    * Lealtad gradual de compañeros por favores, confianza, respeto y vínculo (410..412).
    * Nombramiento de Capitanes plebeyos con hueste propia (trp_sof_pool_captain_01..08
      o compañeros con vínculo >= 60), rol táctico, reparto de botín y guardia party_id > 0.
    * Ascenso a Barón / Comendador exclusivo de Rango 6 (Rey/Sultán/Gran Maestre) con
      estandarte único y fricción manejable con la nobleza tradicional.

Prohibido tocar src/module_presentations.py. Toda consulta y acción se expone
mediante script_sof_court_get_* y script_sof_court_do_* para la Pantalla 3 (Spec #10).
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
# SCRIPTS DE CORTE, GUARNICIONES Y CAPITANES (SOF_COURT_SCRIPTS)
# ===========================================================================
SOF_COURT_SCRIPTS = [

  # -------------------------------------------------------------------------
  # 1. INICIALIZACIÓN Y AUXILIARES INTERNOS
  # -------------------------------------------------------------------------

  # script_sof_court_do_init_world
  # Inicializa ayudante de campamento, corte cultural, consejeros, capitanes y
  # lealtad gradual inicial (no instantánea) de los 19 compañeros base.
  ("sof_court_do_init_world",
  [
    # Ayudante de campamento (disponible desde Rango 1)
    (troop_set_slot, "trp_player", slot_sof_camp_aide_active, 1),
    (troop_set_slot, "trp_player", slot_sof_camp_chest_gold, 0),
    (troop_set_slot, "trp_player", slot_sof_camp_ration_policy, SOF_RATION_NORMAL),

    # Cultura de corte inicial según facción del jugador
    (store_faction_of_troop, ":pfac", "trp_player"),
    (assign, ":culture", SOF_COURT_CULTURE_CRUSADER),
    (try_begin),
      (this_or_next|eq, ":pfac", "fac_kingdom_3"),
      (eq, ":pfac", "fac_kingdom_6"),
      (assign, ":culture", SOF_COURT_CULTURE_ISLAMIC),
    (end_try),

    # Inicializar slots exclusivos de facción (235..249) en fac_player_supporters_faction
    (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_seneschal, 0),
    (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_constable, 0),
    (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_marshal_office, 0),
    (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_chancellor, 0),
    (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_chapter_votes, 0),
    (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_chamberlain, 0),
    (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_court_culture, ":culture"),
    (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_advisor_rec_1, SOF_ADVISOR_REC_NONE),
    (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_advisor_rec_2, SOF_ADVISOR_REC_NONE),
    (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_active_recruiters, 0),
    (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_active_patrols, 0),
    (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_active_captains, 0),
    (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_audience_pending, SOF_AUDIENCE_NONE),
    (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_coexistence_policy, SOF_COEXIST_BALANCED),
    (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_office_power_cd_day, 0),

    # Inicializar pool de consejeros (trp_sof_pool_advisor_01..12)
    (try_for_range, ":adv_trp", "trp_sof_pool_advisor_01", "trp_sof_pool_captain_01"),
      (troop_set_slot, ":adv_trp", slot_sof_advisor_office, SOF_OFFICE_NONE),
      (troop_set_slot, ":adv_trp", slot_sof_advisor_culture, ":culture"),
      (troop_set_slot, ":adv_trp", slot_sof_advisor_wage, 120),
    (end_try),

    # Inicializar pool de capitanes plebeyos (trp_sof_pool_captain_01..08)
    (try_for_range, ":cap_trp", "trp_sof_pool_captain_01", "trp_sof_pool_heir_01"),
      (troop_set_slot, ":cap_trp", slot_sof_companion_trust, 40),
      (troop_set_slot, ":cap_trp", slot_sof_companion_respect, 40),
      (troop_set_slot, ":cap_trp", slot_sof_companion_bond, 45),
      (troop_set_slot, ":cap_trp", slot_sof_captain_role, SOF_CAPTAIN_ROLE_NONE),
      (troop_set_slot, ":cap_trp", slot_sof_captain_loot_share, 20),
      (troop_set_slot, ":cap_trp", slot_sof_captain_party_id, 0),
      (troop_set_slot, ":cap_trp", slot_sof_captain_origin_rank, SOF_CAPTAIN_ORIGIN_COMMONER),
      (troop_set_slot, ":cap_trp", slot_sof_companion_favors_done, 0),
      (troop_set_slot, ":cap_trp", slot_sof_companion_last_favor_day, -10),
    (end_try),

    # Inicializar lealtad gradual de compañeros base (trp_npc1..19): nunca instantánea
    (try_for_range, ":comp_trp", "trp_npc1", "trp_kingdom_1_lord"),
      (troop_set_slot, ":comp_trp", slot_sof_companion_trust, 15),
      (troop_set_slot, ":comp_trp", slot_sof_companion_respect, 15),
      (troop_set_slot, ":comp_trp", slot_sof_companion_bond, 15),
      (troop_set_slot, ":comp_trp", slot_sof_captain_role, SOF_CAPTAIN_ROLE_NONE),
      (troop_set_slot, ":comp_trp", slot_sof_captain_loot_share, 20),
      (troop_set_slot, ":comp_trp", slot_sof_captain_party_id, 0),
      (troop_set_slot, ":comp_trp", slot_sof_captain_origin_rank, SOF_CAPTAIN_ORIGIN_COMPANION),
      (troop_set_slot, ":comp_trp", slot_sof_companion_favors_done, 0),
      (troop_set_slot, ":comp_trp", slot_sof_companion_last_favor_day, -10),
    (end_try),

    (call_script, "script_sof_court_do_refresh_advisor"),
  ]),

  # -------------------------------------------------------------------------
  # 2. CONSULTAS API (script_sof_court_get_*) -> reg0..reg10, s0..s10
  # -------------------------------------------------------------------------

  # script_sof_court_get_camp_aide_status
  # Output:
  #   reg0 = ayudante activo (0/1)
  #   reg1 = oro en cofre de campamento
  #   reg2 = política raciones (0=Normal, 1=Generosa, 2=Racionada)
  #   reg3 = agua de campaña (slot 600)
  #   reg4 = forraje de campaña (slot 601)
  #   reg5 = rango actual del jugador (1..6)
  #   s0 = nombre política raciones
  #   s1 = resumen corto para UI
  ("sof_court_get_camp_aide_status",
  [
    (troop_get_slot, reg0, "trp_player", slot_sof_camp_aide_active),
    (troop_get_slot, reg1, "trp_player", slot_sof_camp_chest_gold),
    (troop_get_slot, reg2, "trp_player", slot_sof_camp_ration_policy),
    (party_get_slot, reg3, "p_main_party", slot_sof_party_water),
    (party_get_slot, reg4, "p_main_party", slot_sof_party_forage),
    (troop_get_slot, reg5, "trp_player", slot_sof_player_rank),
    (val_max, reg5, SOF_RANK_COMMONER),

    (try_begin),
      (eq, reg2, SOF_RATION_GENEROUS),
      (str_store_string, s0, "@Generosas (+moral, +consumo)"),
    (else_try),
      (eq, reg2, SOF_RATION_STRICT),
      (str_store_string, s0, "@Racionadas (-consumo, -moral)"),
    (else_try),
      (str_store_string, s0, "@Normales (equilibradas)"),
    (end_try),

    (str_store_string, s1, "@Cofre: {reg1}d | Raciones: {s0} | Agua: {reg3} | Forraje: {reg4}"),
  ]),

  # script_sof_court_get_court_summary
  # Output:
  #   reg0 = cultura de corte (0=Cruzada, 1=Islámica)
  #   reg1 = titular Senescal / Wazir
  #   reg2 = titular Condestable / Atabeg
  #   reg3 = titular Mariscal / Hajib
  #   reg4 = titular Canciller / Qadi
  #   reg5 = titular Chambelán / Muhtasib
  #   reg6 = poder de corte en cooldown (0=listo, 1=en espera)
  #   reg7 = política de convivencia (0..2)
  #   reg8 = audiencia pendiente (0..4)
  #   s0 = nombre cultura corte
  #   s1..s5 = etiqueta cultural de los 5 cargos
  #   s6 = etiqueta política convivencia
  ("sof_court_get_court_summary",
  [
    # Sincronizar cultura con la facción actual del jugador si pertenece a un reino
    (store_faction_of_troop, ":pfac", "trp_player"),
    (faction_get_slot, reg0, "fac_player_supporters_faction", slot_sof_faction_court_culture),
    (try_begin),
      (this_or_next|eq, ":pfac", "fac_kingdom_3"),
      (eq, ":pfac", "fac_kingdom_6"),
      (assign, reg0, SOF_COURT_CULTURE_ISLAMIC),
      (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_court_culture, reg0),
    (else_try),
      (is_between, ":pfac", "fac_kingdom_1", "fac_kingdoms_end"),
      (assign, reg0, SOF_COURT_CULTURE_CRUSADER),
      (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_court_culture, reg0),
    (end_try),

    (faction_get_slot, reg1, "fac_player_supporters_faction", slot_sof_faction_seneschal),
    (faction_get_slot, reg2, "fac_player_supporters_faction", slot_sof_faction_constable),
    (faction_get_slot, reg3, "fac_player_supporters_faction", slot_sof_faction_marshal_office),
    (faction_get_slot, reg4, "fac_player_supporters_faction", slot_sof_faction_chancellor),
    (faction_get_slot, reg5, "fac_player_supporters_faction", slot_sof_faction_chamberlain),

    (store_current_day, ":today"),
    (faction_get_slot, ":cd_day", "fac_player_supporters_faction", slot_sof_faction_office_power_cd_day),
    (assign, reg6, 0),
    (try_begin),
      (lt, ":today", ":cd_day"),
      (assign, reg6, 1),
    (end_try),

    (faction_get_slot, reg7, "fac_player_supporters_faction", slot_sof_faction_coexistence_policy),
    (faction_get_slot, reg8, "fac_player_supporters_faction", slot_sof_faction_audience_pending),

    (try_begin),
      (eq, reg0, SOF_COURT_CULTURE_ISLAMIC),
      (str_store_string, s0, "@Diwan Islamico"),
      (str_store_string, s1, "@Wazir (Tesoro y Rentas)"),
      (str_store_string, s2, "@Atabeg (Guarniciones y Leva)"),
      (str_store_string, s3, "@Hajib (Disciplina de Campana)"),
      (str_store_string, s4, "@Qadi (Justicia y Diplomacia)"),
      (str_store_string, s5, "@Muhtasib (Zocos y Convivencia)"),
    (else_try),
      (str_store_string, s0, "@Corte Cruzada de Outremer"),
      (str_store_string, s1, "@Senescal (Tesoro y Rentas)"),
      (str_store_string, s2, "@Condestable (Guarniciones y Leva)"),
      (str_store_string, s3, "@Mariscal (Disciplina de Campana)"),
      (str_store_string, s4, "@Canciller (Emisarios y Diplomacia)"),
      (str_store_string, s5, "@Chambelan (Mercados y Convivencia)"),
    (end_try),

    (try_begin),
      (eq, reg7, SOF_COEXIST_TOLERANT),
      (str_store_string, s6, "@Tolerancia (Jueces locales Qadi/Ra'is)"),
    (else_try),
      (eq, reg7, SOF_COEXIST_STRICT),
      (str_store_string, s6, "@Asimilacion estricta"),
    (else_try),
      (str_store_string, s6, "@Equilibrada"),
    (end_try),
  ]),

  # script_sof_court_get_advisor_recommendations
  # Output:
  #   reg0 = en guerra (0=paz, 1=guerra)
  #   reg1 = rec_1 ID
  #   reg2 = rec_2 ID
  #   reg3 = oro jugador
  #   reg4 = centro más necesitado (0 si ninguno)
  #   s0 = título consejero (Senescal / Wazir)
  #   s1 = descripción corta rec_1
  #   s2 = descripción corta rec_2
  ("sof_court_get_advisor_recommendations",
  [
    (call_script, "script_sof_court_do_refresh_advisor"),
    (faction_get_slot, ":culture", "fac_player_supporters_faction", slot_sof_faction_court_culture),
    (try_begin),
      (eq, ":culture", SOF_COURT_CULTURE_ISLAMIC),
      (str_store_string, s0, "@Wazir"),
    (else_try),
      (str_store_string, s0, "@Senescal"),
    (end_try),

    (assign, reg0, 0),
    (store_faction_of_troop, ":pfac", "trp_player"),
    (try_for_range, ":kfac", "fac_kingdom_1", "fac_kingdoms_end"),
      (neq, ":kfac", ":pfac"),
      (store_relation, ":rel", ":pfac", ":kfac"),
      (lt, ":rel", 0),
      (assign, reg0, 1),
    (end_try),

    (faction_get_slot, reg1, "fac_player_supporters_faction", slot_sof_faction_advisor_rec_1),
    (faction_get_slot, reg2, "fac_player_supporters_faction", slot_sof_faction_advisor_rec_2),
    (store_troop_gold, reg3, "trp_player"),

    # Localizar primer feudo propio con menor guarnición o aldea propia
    (assign, reg4, 0),
    (try_for_range, ":center", "p_town_1", "p_salt_mine"),
      (eq, reg4, 0),
      (party_slot_eq, ":center", 7, "trp_player"),
      (assign, reg4, ":center"),
    (end_try),

    # Traducir rec_1 a texto corto (s1)
    (assign, ":rec_id", reg1),
    (try_begin),
      (eq, ":rec_id", SOF_ADVISOR_REC_REINFORCE_GARRISON),
      (str_store_string, s1, "@Reforzar guarnicion debil (350d)"),
    (else_try),
      (eq, ":rec_id", SOF_ADVISOR_REC_SEND_RECRUITER),
      (str_store_string, s1, "@Enviar reclutador regional (250d)"),
    (else_try),
      (eq, ":rec_id", SOF_ADVISOR_REC_HOLD_AUDIENCE),
      (str_store_string, s1, "@Celebrar audiencia de corte pendiente"),
    (else_try),
      (eq, ":rec_id", SOF_ADVISOR_REC_COEXISTENCE_REFUGEES),
      (str_store_string, s1, "@Impulsar tolerancia y acogida de refugiados"),
    (else_try),
      (eq, ":rec_id", SOF_ADVISOR_REC_DEPLOY_PATROL),
      (str_store_string, s1, "@Desplegar patrulla fronteriza (400d)"),
    (else_try),
      (eq, ":rec_id", SOF_ADVISOR_REC_MOBILIZE_CAPTAIN),
      (str_store_string, s1, "@Movilizar capitan plebeyo de vanguardia"),
    (else_try),
      (eq, ":rec_id", SOF_ADVISOR_REC_RESUPPLY_CAMP),
      (str_store_string, s1, "@Forrajear agua y viveres para la campana"),
    (else_try),
      (eq, ":rec_id", SOF_ADVISOR_REC_USE_OFFICE_POWER),
      (str_store_string, s1, "@Activar poder de corte disponible"),
    (else_try),
      (str_store_string, s1, "@Sin urgencias inmediatas"),
    (end_try),

    # Traducir rec_2 a texto corto (s2)
    (assign, ":rec_id", reg2),
    (try_begin),
      (eq, ":rec_id", SOF_ADVISOR_REC_REINFORCE_GARRISON),
      (str_store_string, s2, "@Reforzar guarnicion debil (350d)"),
    (else_try),
      (eq, ":rec_id", SOF_ADVISOR_REC_SEND_RECRUITER),
      (str_store_string, s2, "@Enviar reclutador regional (250d)"),
    (else_try),
      (eq, ":rec_id", SOF_ADVISOR_REC_HOLD_AUDIENCE),
      (str_store_string, s2, "@Celebrar audiencia de corte pendiente"),
    (else_try),
      (eq, ":rec_id", SOF_ADVISOR_REC_COEXISTENCE_REFUGEES),
      (str_store_string, s2, "@Impulsar tolerancia y acogida de refugiados"),
    (else_try),
      (eq, ":rec_id", SOF_ADVISOR_REC_DEPLOY_PATROL),
      (str_store_string, s2, "@Desplegar patrulla fronteriza (400d)"),
    (else_try),
      (eq, ":rec_id", SOF_ADVISOR_REC_MOBILIZE_CAPTAIN),
      (str_store_string, s2, "@Movilizar capitan plebeyo de vanguardia"),
    (else_try),
      (eq, ":rec_id", SOF_ADVISOR_REC_RESUPPLY_CAMP),
      (str_store_string, s2, "@Forrajear agua y viveres para la campana"),
    (else_try),
      (eq, ":rec_id", SOF_ADVISOR_REC_USE_OFFICE_POWER),
      (str_store_string, s2, "@Activar poder de corte disponible"),
    (else_try),
      (str_store_string, s2, "@Mantener reservas y estabilidad"),
    (end_try),
  ]),

  # script_sof_court_get_garrison_and_patrol_status
  # Output:
  #   reg0 = reclutadores activos
  #   reg1 = tope reclutadores por rango
  #   reg2 = patrullas activas
  #   reg3 = tope patrullas por rango
  #   reg4 = capitanes activos
  #   reg5 = tope capitanes (3..5 según rango)
  #   reg6 = mantenimiento semanal estimado de corte/destacamentos
  #   reg7 = centros propios del jugador
  #   s0 = resumen compacto
  ("sof_court_get_garrison_and_patrol_status",
  [
    (troop_get_slot, ":rank", "trp_player", slot_sof_player_rank),
    (val_max, ":rank", SOF_RANK_COMMONER),

    (faction_get_slot, reg0, "fac_player_supporters_faction", slot_sof_faction_active_recruiters),
    (faction_get_slot, reg2, "fac_player_supporters_faction", slot_sof_faction_active_patrols),
    (faction_get_slot, reg4, "fac_player_supporters_faction", slot_sof_faction_active_captains),

    # Topes sanos por rango
    (assign, reg1, 0),
    (assign, reg3, 0),
    (assign, reg5, 0),
    (try_begin),
      (ge, ":rank", SOF_RANK_MONARCH),
      (assign, reg1, 3),
      (assign, reg3, 4),
      (assign, reg5, 5),
    (else_try),
      (eq, ":rank", SOF_RANK_ROYAL_OFFICER),
      (assign, reg1, 3),
      (assign, reg3, 3),
      (assign, reg5, 4),
    (else_try),
      (eq, ":rank", SOF_RANK_BARON),
      (assign, reg1, 2),
      (assign, reg3, 2),
      (assign, reg5, 3),
    (else_try),
      (eq, ":rank", SOF_RANK_FIEF_DE_BOURSE),
      (assign, reg1, 1),
      (assign, reg3, 1),
      (assign, reg5, 0),
    (else_try),
      (eq, ":rank", SOF_RANK_SERGEANT),
      (assign, reg1, 1),
    (end_try),

    # Contar centros propios
    (assign, reg7, 0),
    (try_for_range, ":center", "p_town_1", "p_salt_mine"),
      (party_slot_eq, ":center", 7, "trp_player"),
      (val_add, reg7, 1),
    (end_try),

    # Estimar mantenimiento semanal real de corte + patrullas + capitanes
    (assign, reg6, 0),
    (try_for_range, ":off_slot", slot_sof_faction_seneschal, slot_sof_faction_chamberlain + 1),
      (neq, ":off_slot", slot_sof_faction_chapter_votes),
      (faction_get_slot, ":holder", "fac_player_supporters_faction", ":off_slot"),
      (gt, ":holder", 0),
      (troop_get_slot, ":wage", ":holder", slot_sof_advisor_wage),
      (val_max, ":wage", 100),
      (val_add, reg6, ":wage"),
    (end_try),
    (store_mul, ":patrol_cost", reg2, 160),
    (store_mul, ":cap_cost", reg4, 240),
    (val_add, reg6, ":patrol_cost"),
    (val_add, reg6, ":cap_cost"),

    (str_store_string, s0, "@Reclutadores {reg0}/{reg1} | Patrullas {reg2}/{reg3} | Capitanes {reg4}/{reg5} | Mto: -{reg6}d/sem"),
  ]),

  # script_sof_court_get_audience_case
  # Output:
  #   reg0 = caso ID (0..4)
  #   reg1 = cultura corte (0/1)
  #   s0 = nombre del tribunal (Cour des Bourgeois / Mazalim)
  #   s1 = título del caso
  #   s2 = opción 1 (justa / tolerante)
  #   s3 = opción 2 (fiscal / estricta)
  #   s4 = opción 3 (mediación / caridad)
  ("sof_court_get_audience_case",
  [
    (faction_get_slot, reg0, "fac_player_supporters_faction", slot_sof_faction_audience_pending),
    (faction_get_slot, reg1, "fac_player_supporters_faction", slot_sof_faction_court_culture),

    (try_begin),
      (eq, reg1, SOF_COURT_CULTURE_ISLAMIC),
      (str_store_string, s0, "@Tribunal Mazalim"),
    (else_try),
      (str_store_string, s0, "@Cour des Bourgeois"),
    (end_try),

    (try_begin),
      (eq, reg0, SOF_AUDIENCE_IRRIGATION),
      (str_store_string, s1, "@Disputa por canales de riego entre aldeas"),
      (str_store_string, s2, "@Reparto equitativo del agua (+convivencia, +honor)"),
      (str_store_string, s3, "@Cobrar canon extraordinario de riego (+350d, -convivencia)"),
      (str_store_string, s4, "@Financiar reparacion de acequias (-200d, +refugiados, +honor)"),
    (else_try),
      (eq, reg0, SOF_AUDIENCE_MARKET_FRAUD),
      (str_store_string, s1, "@Fraude de pesos y medidas en el mercado/zoco"),
      (str_store_string, s2, "@Multa proporcional y restitucion (+180d, +honor)"),
      (str_store_string, s3, "@Confiscacion total para el tesoro (+450d, -convivencia)"),
      (str_store_string, s4, "@Amnistia bajo fianza gremial (+convivencia)"),
    (else_try),
      (eq, reg0, SOF_AUDIENCE_REFUGEES),
      (str_store_string, s1, "@Caravana de refugiados desplazados pide asilo"),
      (str_store_string, s2, "@Acoger y ceder tierras baldias (-150d, +refugiados, +honor)"),
      (str_store_string, s3, "@Exigir tributo de entrada (+300d, -honor)"),
      (str_store_string, s4, "@Asentarlos bajo proteccion de jueces locales (+convivencia, +refugiados)"),
    (else_try),
      (eq, reg0, SOF_AUDIENCE_SETTLER_FRICTION),
      (str_store_string, s1, "@Roce entre colonos nuevos y familias locales"),
      (str_store_string, s2, "@Nombrar jurado mixto (+convivencia, +honor)"),
      (str_store_string, s3, "@Imponer decreto estricto (+200d, -convivencia)"),
      (str_store_string, s4, "@Compensar danos del tesoro (-150d, +convivencia, +confianza)"),
    (else_try),
      (str_store_string, s1, "@Sin casos pendientes esta semana"),
      (str_store_string, s2, "@Ninguna"),
      (str_store_string, s3, "@Ninguna"),
      (str_store_string, s4, "@Ninguna"),
    (end_try),
  ]),

  # script_sof_court_get_companion_loyalty
  # Input: param1 = troop_id
  # Output:
  #   reg0 = trust (0..100)
  #   reg1 = respect (0..100)
  #   reg2 = bond (0..100)
  #   reg3 = favors_done
  #   reg4 = elegible capitan (0/1)
  #   reg5 = elegible baron/comendador (0/1)
  #   reg6 = captain_role (0..3)
  #   reg7 = captain_loot_share (10..40)
  #   reg8 = captain_party_id
  #   s0 = nombre tropa
  #   s1 = etiqueta estado vinculo
  ("sof_court_get_companion_loyalty",
  [
    (store_script_param, ":troop_id", 1),
    (troop_get_slot, reg0, ":troop_id", slot_sof_companion_trust),
    (troop_get_slot, reg1, ":troop_id", slot_sof_companion_respect),
    (troop_get_slot, reg2, ":troop_id", slot_sof_companion_bond),
    (troop_get_slot, reg3, ":troop_id", slot_sof_companion_favors_done),
    (troop_get_slot, reg6, ":troop_id", slot_sof_captain_role),
    (troop_get_slot, reg7, ":troop_id", slot_sof_captain_loot_share),
    (troop_get_slot, reg8, ":troop_id", slot_sof_captain_party_id),

    (troop_get_slot, ":rank", "trp_player", slot_sof_player_rank),
    (assign, reg4, 0),
    (try_begin),
      (ge, ":rank", SOF_RANK_BARON),
      (ge, reg2, 60),
      (eq, reg8, 0),
      (assign, reg4, 1),
    (end_try),

    (assign, reg5, 0),
    (try_begin),
      (ge, ":rank", SOF_RANK_MONARCH),
      (ge, reg2, 80),
      (assign, reg5, 1),
    (end_try),

    (str_store_troop_name, s0, ":troop_id"),
    (try_begin),
      (ge, reg2, 80),
      (str_store_string, s1, "@Hermandad Jurada (Apto Baron/Comendador)"),
    (else_try),
      (ge, reg2, 60),
      (str_store_string, s1, "@Lealtad Probada (Apto Capitan)"),
    (else_try),
      (ge, reg2, 35),
      (str_store_string, s1, "@Confianza Creciente"),
    (else_try),
      (str_store_string, s1, "@Reciente / Por Ganar"),
    (end_try),
  ]),

  # script_sof_court_get_captain_status
  # Input: param1 = captain_index (0..7 en pool trp_sof_pool_captain_01..08) o troop_id > 0
  # Output:
  #   reg0 = troop_id del capitán
  #   reg1 = party_id activo (0 si inactivo)
  #   reg2 = rol táctico (0..3)
  #   reg3 = reparto botín (%)
  #   reg4 = tamaño actual hueste (0 si inactivo)
  #   reg5 = origin_rank (0..2)
  #   s0 = nombre del capitán
  #   s1 = texto del rol táctico
  ("sof_court_get_captain_status",
  [
    (store_script_param, ":param", 1),
    (try_begin),
      (is_between, ":param", 0, 8),
      (store_add, ":cap_trp", "trp_sof_pool_captain_01", ":param"),
    (else_try),
      (assign, ":cap_trp", ":param"),
    (end_try),

    (assign, reg0, ":cap_trp"),
    (troop_get_slot, ":pid", ":cap_trp", slot_sof_captain_party_id),
    (assign, reg1, 0),
    (assign, reg4, 0),
    (try_begin),
      (gt, ":pid", 0),
      (party_is_active, ":pid"),
      (assign, reg1, ":pid"),
      (party_get_num_companions, reg4, ":pid"),
    (else_try),
      (gt, ":pid", 0),
      (troop_set_slot, ":cap_trp", slot_sof_captain_party_id, 0),
      (troop_set_slot, ":cap_trp", slot_sof_captain_role, SOF_CAPTAIN_ROLE_NONE),
    (end_try),

    (troop_get_slot, reg2, ":cap_trp", slot_sof_captain_role),
    (troop_get_slot, reg3, ":cap_trp", slot_sof_captain_loot_share),
    (troop_get_slot, reg5, ":cap_trp", slot_sof_captain_origin_rank),

    (str_store_troop_name, s0, ":cap_trp"),
    (try_begin),
      (eq, reg2, SOF_CAPTAIN_ROLE_PATROL),
      (str_store_string, s1, "@Patrulla y Escolta"),
    (else_try),
      (eq, reg2, SOF_CAPTAIN_ROLE_FORAGE),
      (str_store_string, s1, "@Forrajeo y Vanguardia"),
    (else_try),
      (eq, reg2, SOF_CAPTAIN_ROLE_RELIEF),
      (str_store_string, s1, "@Guarnicion Movil / Socorro"),
    (else_try),
      (str_store_string, s1, "@Sin mando activo"),
    (end_try),
  ]),

  # -------------------------------------------------------------------------
  # 3. ACCIONES API (script_sof_court_do_*)
  # -------------------------------------------------------------------------

  # script_sof_court_do_camp_aide_action
  # Input:
  #   param1 = action_type (1=activar, 2=depositar oro, 3=retirar oro, 4=forrajear limpio, 5=raciones)
  #   param2 = amount o policy (0..2)
  # Output: reg0 = 1 éxito / 0 fallo, s0 = mensaje
  ("sof_court_do_camp_aide_action",
  [
    (store_script_param, ":action", 1),
    (store_script_param, ":val", 2),
    (assign, reg0, 0),

    (try_begin),
      (eq, ":action", 1),
      (troop_set_slot, "trp_player", slot_sof_camp_aide_active, 1),
      (assign, reg0, 1),
      (str_store_string, s0, "@Ayudante de Campamento asignado a tu tienda."),
    (else_try),
      (eq, ":action", 2),
      (val_max, ":val", 100),
      (store_troop_gold, ":gold", "trp_player"),
      (try_begin),
        (ge, ":gold", ":val"),
        (troop_remove_gold, "trp_player", ":val"),
        (troop_get_slot, ":chest", "trp_player", slot_sof_camp_chest_gold),
        (val_add, ":chest", ":val"),
        (troop_set_slot, "trp_player", slot_sof_camp_chest_gold, ":chest"),
        (assign, reg0, 1),
        (assign, reg1, ":val"),
        (str_store_string, s0, "@Depositados {reg1}d en el cofre de campamento."),
      (else_try),
        (str_store_string, s0, "@No tienes suficiente oro para depositar."),
      (end_try),
    (else_try),
      (eq, ":action", 3),
      (val_max, ":val", 100),
      (troop_get_slot, ":chest", "trp_player", slot_sof_camp_chest_gold),
      (try_begin),
        (ge, ":chest", ":val"),
        (val_sub, ":chest", ":val"),
        (troop_set_slot, "trp_player", slot_sof_camp_chest_gold, ":chest"),
        (troop_add_gold, "trp_player", ":val"),
        (assign, reg0, 1),
        (assign, reg1, ":val"),
        (str_store_string, s0, "@Retirados {reg1}d del cofre de campamento."),
      (else_try),
        (str_store_string, s0, "@El cofre de campamento no tiene suficientes fondos."),
      (end_try),
    (else_try),
      (eq, ":action", 4),
      # Forrajeo limpio: suma agua y forraje sin saquear aldeas
      (party_get_slot, ":water", "p_main_party", slot_sof_party_water),
      (party_get_slot, ":forage", "p_main_party", slot_sof_party_forage),
      (val_add, ":water", 20),
      (val_add, ":forage", 25),
      (val_clamp, ":water", 0, 100),
      (val_clamp, ":forage", 0, 100),
      (party_set_slot, "p_main_party", slot_sof_party_water, ":water"),
      (party_set_slot, "p_main_party", slot_sof_party_forage, ":forage"),
      (assign, reg0, 1),
      (str_store_string, s0, "@Tu ayudante organiza forrajeo limpio: +20 agua, +25 forraje."),
    (else_try),
      (eq, ":action", 5),
      (val_clamp, ":val", SOF_RATION_NORMAL, SOF_RATION_STRICT + 1),
      (troop_set_slot, "trp_player", slot_sof_camp_ration_policy, ":val"),
      (assign, reg0, 1),
      (str_store_string, s0, "@Politica de raciones del campamento actualizada."),
    (end_try),
    (display_message, "@{s0}", 0xE6D5A7),
  ]),

  # script_sof_court_do_appoint_office
  # Input:
  #   param1 = office_id (1..5)
  #   param2 = troop_id (0 = asignar automáticamente desde trp_sof_pool_advisor_01..12)
  # Output: reg0 = 1 éxito / 0 fallo, reg1 = troop_id nombrado, s0 = mensaje
  ("sof_court_do_appoint_office",
  [
    (store_script_param, ":office_id", 1),
    (store_script_param, ":troop_id", 2),
    (assign, reg0, 0),
    (assign, reg1, 0),

    (try_begin),
      (is_between, ":office_id", SOF_OFFICE_SENESCHAL_WAZIR, SOF_OFFICE_CHAMBERLAIN_MUHTASIB + 1),
      (faction_get_slot, ":culture", "fac_player_supporters_faction", slot_sof_faction_court_culture),

      # Si troop_id == 0, elegir un consejero del pool cultural
      (try_begin),
        (le, ":troop_id", 0),
        (store_sub, ":idx", ":office_id", 1),
        (try_begin),
          (eq, ":culture", SOF_COURT_CULTURE_ISLAMIC),
          (val_add, ":idx", 5),
        (end_try),
        (store_add, ":troop_id", "trp_sof_pool_advisor_01", ":idx"),
      (end_try),

      # Nombrar y fijar salario real
      (troop_set_slot, ":troop_id", slot_sof_advisor_office, ":office_id"),
      (troop_set_slot, ":troop_id", slot_sof_advisor_culture, ":culture"),
      (troop_set_slot, ":troop_id", slot_sof_advisor_wage, 120),

      (try_begin),
        (eq, ":office_id", SOF_OFFICE_SENESCHAL_WAZIR),
        (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_seneschal, ":troop_id"),
      (else_try),
        (eq, ":office_id", SOF_OFFICE_CONSTABLE_ATABEG),
        (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_constable, ":troop_id"),
      (else_try),
        (eq, ":office_id", SOF_OFFICE_MARSHAL_HAJIB),
        (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_marshal_office, ":troop_id"),
      (else_try),
        (eq, ":office_id", SOF_OFFICE_CHANCELLOR_QADI),
        (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_chancellor, ":troop_id"),
      (else_try),
        (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_chamberlain, ":troop_id"),
      (end_try),

      (assign, reg0, 1),
      (assign, reg1, ":troop_id"),
      (str_store_string, s0, "@Cargo de corte cubierto (estipendio: 120d/sem)."),
      (display_message, "@{s0}", 0x88FFAA),
    (else_try),
      (str_store_string, s0, "@Cargo de corte invalido."),
    (end_try),
  ]),

  # script_sof_court_do_use_office_power
  # Input: param1 = office_id (1..5)
  # Output: reg0 = 1 éxito / 0 fallo, s0 = resultado
  ("sof_court_do_use_office_power",
  [
    (store_script_param, ":office_id", 1),
    (assign, reg0, 0),
    (store_current_day, ":today"),
    (faction_get_slot, ":cd_day", "fac_player_supporters_faction", slot_sof_faction_office_power_cd_day),

    # Verificar que el cargo tiene titular
    (assign, ":holder", 0),
    (try_begin),
      (eq, ":office_id", SOF_OFFICE_SENESCHAL_WAZIR),
      (faction_get_slot, ":holder", "fac_player_supporters_faction", slot_sof_faction_seneschal),
    (else_try),
      (eq, ":office_id", SOF_OFFICE_CONSTABLE_ATABEG),
      (faction_get_slot, ":holder", "fac_player_supporters_faction", slot_sof_faction_constable),
    (else_try),
      (eq, ":office_id", SOF_OFFICE_MARSHAL_HAJIB),
      (faction_get_slot, ":holder", "fac_player_supporters_faction", slot_sof_faction_marshal_office),
    (else_try),
      (eq, ":office_id", SOF_OFFICE_CHANCELLOR_QADI),
      (faction_get_slot, ":holder", "fac_player_supporters_faction", slot_sof_faction_chancellor),
    (else_try),
      (eq, ":office_id", SOF_OFFICE_CHAMBERLAIN_MUHTASIB),
      (faction_get_slot, ":holder", "fac_player_supporters_faction", slot_sof_faction_chamberlain),
    (end_try),

    (try_begin),
      (le, ":holder", 0),
      (str_store_string, s0, "@Debes nombrar primero un titular para ese cargo de corte."),
    (else_try),
      (lt, ":today", ":cd_day"),
      (store_sub, reg1, ":cd_day", ":today"),
      (str_store_string, s0, "@El consejo necesita {reg1} dias antes de otro decreto real."),
    (else_try),
      # Ejecutar poder único del cargo
      (try_begin),
        (eq, ":office_id", SOF_OFFICE_SENESCHAL_WAZIR),
        # Auditoría fiscal limpia (+300d base + 120d por feudo propio, tope 1200d)
        (assign, ":fiefs", 0),
        (try_for_range, ":c", "p_town_1", "p_salt_mine"),
          (party_slot_eq, ":c", 7, "trp_player"),
          (val_add, ":fiefs", 1),
        (end_try),
        (store_mul, ":bonus", ":fiefs", 120),
        (val_add, ":bonus", 300),
        (val_min, ":bonus", 1200),
        (troop_add_gold, "trp_player", ":bonus"),
        (assign, reg1, ":bonus"),
        (str_store_string, s0, "@Auditoria fiscal completada: +{reg1}d limpios de aduanas y rentas."),
      (else_try),
        (eq, ":office_id", SOF_OFFICE_CONSTABLE_ATABEG),
        # Entrenamiento de guarniciones/milicias (+15 milicia en aldeas propias, o +6 soldados a la hueste por 250d)
        (assign, ":upgraded", 0),
        (try_for_range, ":v", "p_village_1", "p_salt_mine"),
          (party_slot_eq, ":v", 7, "trp_player"),
          (party_get_slot, ":mil", ":v", slot_sof_village_militia_strength),
          (val_add, ":mil", 15),
          (val_min, ":mil", 100),
          (party_set_slot, ":v", slot_sof_village_militia_strength, ":mil"),
          (val_add, ":upgraded", 1),
        (end_try),
        (try_begin),
          (eq, ":upgraded", 0),
          (party_add_members, "p_main_party", "trp_watchman", 5),
          (str_store_string, s0, "@Leva de instruccion: +5 guardias veteranos se suman a tu hueste."),
        (else_try),
          (str_store_string, s0, "@Leva y adiestramiento completados: +15 milicia en tus aldeas."),
        (end_try),
      (else_try),
        (eq, ":office_id", SOF_OFFICE_MARSHAL_HAJIB),
        # Revista de campaña: +12 moral y +25 forraje/agua
        (party_get_morale, ":morale", "p_main_party"),
        (val_add, ":morale", 12),
        (val_clamp, ":morale", 0, 100),
        (party_set_morale, "p_main_party", ":morale"),
        (party_get_slot, ":water", "p_main_party", slot_sof_party_water),
        (val_add, ":water", 25),
        (val_min, ":water", 100),
        (party_set_slot, "p_main_party", slot_sof_party_water, ":water"),
        (str_store_string, s0, "@Revista de campana: +12 moral y +25 reservas de agua."),
      (else_try),
        (eq, ":office_id", SOF_OFFICE_CHANCELLOR_QADI),
        # Decreto diplomático: +2 honor, +10 renombre, +2 relación con el líder de tu reino
        (call_script, "script_change_player_honor", 2),
        (call_script, "script_change_troop_renown", "trp_player", 10),
        (str_store_string, s0, "@Decreto diplomatico enviado: +2 honor y +10 renombre en corte."),
      (else_try),
        # Chambelán / Muhtasib: inspección de mercados (+10 convivencia en feudos propios)
        (try_for_range, ":v", "p_village_1", "p_salt_mine"),
          (party_slot_eq, ":v", 7, "trp_player"),
          (party_get_slot, ":coex", ":v", slot_sof_village_coexistence),
          (val_add, ":coex", 10),
          (val_min, ":coex", 100),
          (party_set_slot, ":v", slot_sof_village_coexistence, ":coex"),
        (end_try),
        (str_store_string, s0, "@Inspeccion de zocos y pesas: +10 convivencia en tus feudos."),
      (end_try),

      (store_add, ":next_cd", ":today", 7),
      (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_office_power_cd_day, ":next_cd"),
      (assign, reg0, 1),
    (end_try),
    (display_message, "@{s0}", 0x88FFAA),
  ]),

  # script_sof_court_do_refresh_advisor
  # Evalúa estado de guerra/paz, suministros, audiencias y destacamentos para
  # escribir 2 recomendaciones priorizadas en slot_sof_faction_advisor_rec_1 y 2.
  ("sof_court_do_refresh_advisor",
  [
    (assign, ":at_war", 0),
    (store_faction_of_troop, ":pfac", "trp_player"),
    (try_for_range, ":kfac", "fac_kingdom_1", "fac_kingdoms_end"),
      (neq, ":kfac", ":pfac"),
      (store_relation, ":rel", ":pfac", ":kfac"),
      (lt, ":rel", 0),
      (assign, ":at_war", 1),
    (end_try),

    (faction_get_slot, ":aud", "fac_player_supporters_faction", slot_sof_faction_audience_pending),
    (party_get_slot, ":water", "p_main_party", slot_sof_party_water),
    (troop_get_slot, ":rank", "trp_player", slot_sof_player_rank),
    (faction_get_slot, ":patrols", "fac_player_supporters_faction", slot_sof_faction_active_patrols),
    (faction_get_slot, ":caps", "fac_player_supporters_faction", slot_sof_faction_active_captains),

    (assign, ":rec1", SOF_ADVISOR_REC_RESUPPLY_CAMP),
    (assign, ":rec2", SOF_ADVISOR_REC_SEND_RECRUITER),

    (try_begin),
      (eq, ":at_war", 1),
      # En guerra: priorizar suministros, patrullas, capitanes y poder de corte
      (try_begin),
        (lt, ":water", 45),
        (assign, ":rec1", SOF_ADVISOR_REC_RESUPPLY_CAMP),
      (else_try),
        (ge, ":rank", SOF_RANK_FIEF_DE_BOURSE),
        (eq, ":patrols", 0),
        (assign, ":rec1", SOF_ADVISOR_REC_DEPLOY_PATROL),
      (else_try),
        (assign, ":rec1", SOF_ADVISOR_REC_USE_OFFICE_POWER),
      (end_try),

      (try_begin),
        (ge, ":rank", SOF_RANK_BARON),
        (eq, ":caps", 0),
        (assign, ":rec2", SOF_ADVISOR_REC_MOBILIZE_CAPTAIN),
      (else_try),
        (assign, ":rec2", SOF_ADVISOR_REC_REINFORCE_GARRISON),
      (end_try),
    (else_try),
      # En paz: priorizar audiencias, convivencia/refugiados, reclutadores y guarnición
      (try_begin),
        (gt, ":aud", SOF_AUDIENCE_NONE),
        (assign, ":rec1", SOF_ADVISOR_REC_HOLD_AUDIENCE),
      (else_try),
        (ge, ":rank", SOF_RANK_BARON),
        (assign, ":rec1", SOF_ADVISOR_REC_COEXISTENCE_REFUGEES),
      (else_try),
        (assign, ":rec1", SOF_ADVISOR_REC_RESUPPLY_CAMP),
      (end_try),

      (try_begin),
        (ge, ":rank", SOF_RANK_SERGEANT),
        (assign, ":rec2", SOF_ADVISOR_REC_SEND_RECRUITER),
      (else_try),
        (assign, ":rec2", SOF_ADVISOR_REC_REINFORCE_GARRISON),
      (end_try),
    (end_try),

    (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_advisor_rec_1, ":rec1"),
    (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_advisor_rec_2, ":rec2"),
  ]),

  # script_sof_court_do_execute_advisor_rec
  # Input:
  #   param1 = rec_slot (1 o 2)
  #   param2 = delegate_flag (0=Aprobar directo, 1=Delegar al consejero)
  # Output: reg0 = 1 éxito / 0 fallo, s0 = resultado
  ("sof_court_do_execute_advisor_rec",
  [
    (store_script_param, ":slot_idx", 1),
    (store_script_param, ":delegate", 2),
    (assign, reg0, 0),

    (try_begin),
      (eq, ":slot_idx", 2),
      (faction_get_slot, ":rec_id", "fac_player_supporters_faction", slot_sof_faction_advisor_rec_2),
    (else_try),
      (faction_get_slot, ":rec_id", "fac_player_supporters_faction", slot_sof_faction_advisor_rec_1),
    (end_try),

    # Si delega, cobra una pequeña tasa administrativa (50d) si tiene oro
    (try_begin),
      (eq, ":delegate", 1),
      (store_troop_gold, ":g", "trp_player"),
      (ge, ":g", 50),
      (troop_remove_gold, "trp_player", 50),
    (end_try),

    (try_begin),
      (eq, ":rec_id", SOF_ADVISOR_REC_RESUPPLY_CAMP),
      (call_script, "script_sof_court_do_camp_aide_action", 4, 0),
    (else_try),
      (eq, ":rec_id", SOF_ADVISOR_REC_HOLD_AUDIENCE),
      (call_script, "script_sof_court_do_resolve_audience", 1),
    (else_try),
      (eq, ":rec_id", SOF_ADVISOR_REC_COEXISTENCE_REFUGEES),
      (call_script, "script_sof_court_do_set_coexistence_policy", SOF_COEXIST_TOLERANT),
    (else_try),
      (eq, ":rec_id", SOF_ADVISOR_REC_SEND_RECRUITER),
      (call_script, "script_sof_court_do_dispatch_recruiter", "p_main_party", 15),
    (else_try),
      (eq, ":rec_id", SOF_ADVISOR_REC_DEPLOY_PATROL),
      (call_script, "script_sof_court_do_spawn_patrol", "p_main_party", 1),
    (else_try),
      (eq, ":rec_id", SOF_ADVISOR_REC_MOBILIZE_CAPTAIN),
      (call_script, "script_sof_court_do_appoint_captain", 0, SOF_CAPTAIN_ROLE_PATROL, 20),
    (else_try),
      (eq, ":rec_id", SOF_ADVISOR_REC_USE_OFFICE_POWER),
      (call_script, "script_sof_court_do_use_office_power", SOF_OFFICE_SENESCHAL_WAZIR),
    (else_try),
      (eq, ":rec_id", SOF_ADVISOR_REC_REINFORCE_GARRISON),
      (store_troop_gold, ":gold", "trp_player"),
      (try_begin),
        (ge, ":gold", 350),
        (troop_remove_gold, "trp_player", 350),
        (party_add_members, "p_main_party", "trp_caravan_guard", 6),
        (assign, reg0, 1),
        (str_store_string, s0, "@Refuerzo reclutado por orden del consejo (+6 guardias, -350d)."),
        (display_message, "@{s0}", 0x88FFAA),
      (else_try),
        (str_store_string, s0, "@Necesitas 350d para ejecutar este refuerzo."),
        (display_message, "@{s0}", 0xFF8888),
      (end_try),
    (else_try),
      (str_store_string, s0, "@No hay ninguna recomendacion activa en esta ranura."),
    (end_try),

    (call_script, "script_sof_court_do_refresh_advisor"),
  ]),

  # script_sof_court_do_dispatch_recruiter
  # Input: param1 = origin_party (centro o p_main_party), param2 = recruit_count (10..30)
  # Output: reg0 = 1 éxito / 0 fallo, reg1 = party_id reclutador, s0 = mensaje
  ("sof_court_do_dispatch_recruiter",
  [
    (store_script_param, ":origin", 1),
    (store_script_param, ":count", 2),
    (assign, reg0, 0),
    (assign, reg1, 0),
    (val_clamp, ":count", 10, 31),
    (store_mul, ":cost", ":count", 15),
    (val_add, ":cost", 100),

    (call_script, "script_sof_court_get_garrison_and_patrol_status"),
    (assign, ":active_rec", reg0),
    (assign, ":max_rec", reg1),
    (assign, reg0, 0),
    (assign, reg1, 0),

    (try_begin),
      (eq, "$freelancer_state", 1),
      (str_store_string, s0, "@No puedes enviar reclutadores propios mientras estas alistado en Freelancer."),
    (else_try),
      (le, ":max_rec", 0),
      (str_store_string, s0, "@Necesitas al menos Rango 2 (Sargento) para enviar reclutadores."),
    (else_try),
      (ge, ":active_rec", ":max_rec"),
      (str_store_string, s0, "@Has alcanzado el tope sano de reclutadores activos para tu rango."),
    (else_try),
      (store_troop_gold, ":gold", "trp_player"),
      (lt, ":gold", ":cost"),
      (assign, reg2, ":cost"),
      (str_store_string, s0, "@Necesitas {reg2}d para equipar y enviar al reclutador."),
    (else_try),
      (try_begin),
        (le, ":origin", 0),
        (assign, ":origin", "p_main_party"),
      (end_try),
      (troop_remove_gold, "trp_player", ":cost"),
      (set_spawn_radius, 2),
      (spawn_around_party, ":origin", "pt_dplmc_recruiter"),
      (assign, ":rec_party", reg0),
      (assign, reg0, 0),
      (try_begin),
        (gt, ":rec_party", 0),
        (party_is_active, ":rec_party"),
        (store_faction_of_troop, ":pfac", "trp_player"),
        (party_set_faction, ":rec_party", ":pfac"),
        (party_set_slot, ":rec_party", 300, "trp_player"),
        (party_set_name, ":rec_party", "@Reclutador Regional"),
        (party_add_members, ":rec_party", "trp_watchman", 4),
        (party_set_ai_behavior, ":rec_party", ai_bhvr_patrol_party),
        (party_set_ai_object, ":rec_party", ":origin"),
        (val_add, ":active_rec", 1),
        (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_active_recruiters, ":active_rec"),
        (assign, reg0, 1),
        (assign, reg1, ":rec_party"),
        (assign, reg2, ":cost"),
        (str_store_string, s0, "@Reclutador regional enviado (-{reg2}d)."),
      (else_try),
        (troop_add_gold, "trp_player", ":cost"),
        (str_store_string, s0, "@No se pudo desplegar el reclutador en esta posicion."),
      (end_try),
    (end_try),
    (display_message, "@{s0}", 0xE6D5A7),
  ]),

  # script_sof_court_do_spawn_patrol
  # Input: param1 = origin_party (centro o p_main_party), param2 = size_tier (1=ligera, 2=pesada)
  # Output: reg0 = 1 éxito / 0 fallo, reg1 = party_id patrulla, s0 = mensaje
  ("sof_court_do_spawn_patrol",
  [
    (store_script_param, ":origin", 1),
    (store_script_param, ":tier", 2),
    (assign, reg0, 0),
    (assign, reg1, 0),
    (val_clamp, ":tier", 1, 3),
    (store_mul, ":cost", ":tier", 400),

    (call_script, "script_sof_court_get_garrison_and_patrol_status"),
    (assign, ":active_pat", reg2),
    (assign, ":max_pat", reg3),
    (assign, reg0, 0),
    (assign, reg1, 0),

    (try_begin),
      (eq, "$freelancer_state", 1),
      (str_store_string, s0, "@Bloqueado: no puedes mantener patrullas propias estando en Freelancer."),
    (else_try),
      (le, ":max_pat", 0),
      (str_store_string, s0, "@Necesitas al menos Rango 3 (Fief de Bourse / Iqta) para desplegar patrullas."),
    (else_try),
      (ge, ":active_pat", ":max_pat"),
      (str_store_string, s0, "@Has alcanzado el tope sano de patrullas activas para tu rango."),
    (else_try),
      (store_troop_gold, ":gold", "trp_player"),
      (lt, ":gold", ":cost"),
      (assign, reg2, ":cost"),
      (str_store_string, s0, "@Necesitas {reg2}d para costear esta patrulla."),
    (else_try),
      (try_begin),
        (le, ":origin", 0),
        (assign, ":origin", "p_main_party"),
      (end_try),
      (troop_remove_gold, "trp_player", ":cost"),
      (set_spawn_radius, 2),
      (spawn_around_party, ":origin", "pt_patrol_party"),
      (assign, ":pat_party", reg0),
      (assign, reg0, 0),
      (try_begin),
        (gt, ":pat_party", 0),
        (party_is_active, ":pat_party"),
        (store_faction_of_troop, ":pfac", "trp_player"),
        (party_set_faction, ":pat_party", ":pfac"),
        # Slot 300 = trp_player para cobro real de salario en prsnt_budget_report
        (party_set_slot, ":pat_party", 300, "trp_player"),
        (party_set_name, ":pat_party", "@Patrulla de la Casa"),
        (store_mul, ":guards", ":tier", 10),
        (party_add_members, ":pat_party", "trp_caravan_guard", ":guards"),
        (party_add_members, ":pat_party", "trp_mercenary_swordsman", 4),
        (party_set_ai_behavior, ":pat_party", ai_bhvr_patrol_party),
        (party_set_ai_object, ":pat_party", ":origin"),
        (val_add, ":active_pat", 1),
        (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_active_patrols, ":active_pat"),
        (assign, reg0, 1),
        (assign, reg1, ":pat_party"),
        (assign, reg2, ":cost"),
        (str_store_string, s0, "@Patrulla desplegada (-{reg2}d; mantenimiento cargado al presupuesto)."),
      (else_try),
        (troop_add_gold, "trp_player", ":cost"),
        (str_store_string, s0, "@No se pudo crear la patrulla en esta ubicacion."),
      (end_try),
    (end_try),
    (display_message, "@{s0}", 0x88FFAA),
  ]),

  # script_sof_court_do_resolve_audience
  # Input: param1 = choice (1=justa/tolerante, 2=fiscal/estricta, 3=mediación/caridad)
  # Output: reg0 = 1 éxito / 0 fallo, s0 = resultado
  ("sof_court_do_resolve_audience",
  [
    (store_script_param, ":choice", 1),
    (assign, reg0, 0),
    (faction_get_slot, ":case_id", "fac_player_supporters_faction", slot_sof_faction_audience_pending),

    (try_begin),
      (le, ":case_id", SOF_AUDIENCE_NONE),
      (str_store_string, s0, "@No hay ninguna audiencia de corte pendiente."),
    (else_try),
      (assign, ":coex_delta", 0),
      (assign, ":ref_delta", 0),

      (try_begin),
        (eq, ":choice", 1),
        # Opción justa/tolerante
        (call_script, "script_change_player_honor", 2),
        (assign, ":coex_delta", 8),
        (try_begin),
          (eq, ":case_id", SOF_AUDIENCE_MARKET_FRAUD),
          (troop_add_gold, "trp_player", 180),
        (else_try),
          (eq, ":case_id", SOF_AUDIENCE_REFUGEES),
          (store_troop_gold, ":g", "trp_player"),
          (try_begin),
            (ge, ":g", 150),
            (troop_remove_gold, "trp_player", 150),
          (end_try),
          (assign, ":ref_delta", 15),
        (end_try),
        (str_store_string, s0, "@Fallo justo dictado en audiencia (+honor, +convivencia)."),
      (else_try),
        (eq, ":choice", 2),
        # Opción fiscal/estricta
        (troop_add_gold, "trp_player", 350),
        (assign, ":coex_delta", -10),
        (try_begin),
          (eq, ":case_id", SOF_AUDIENCE_REFUGEES),
          (call_script, "script_change_player_honor", -1),
        (end_try),
        (str_store_string, s0, "@Fallo estricto dictado (+350d al tesoro, -convivencia)."),
      (else_try),
        # Opción 3: mediación/caridad
        (store_troop_gold, ":g", "trp_player"),
        (try_begin),
          (ge, ":g", 150),
          (troop_remove_gold, "trp_player", 150),
        (end_try),
        (call_script, "script_change_player_honor", 1),
        (assign, ":coex_delta", 6),
        (assign, ":ref_delta", 10),
        (str_store_string, s0, "@Mediacion aprobada: mejora la convivencia y atrae pobladores."),
      (end_try),

      # Aplicar delta a aldeas propias del jugador
      (try_for_range, ":v", "p_village_1", "p_salt_mine"),
        (party_slot_eq, ":v", 7, "trp_player"),
        (party_get_slot, ":coex", ":v", slot_sof_village_coexistence),
        (val_add, ":coex", ":coex_delta"),
        (val_clamp, ":coex", 0, 100),
        (party_set_slot, ":v", slot_sof_village_coexistence, ":coex"),
        (party_get_slot, ":ref", ":v", slot_sof_village_refugee_count),
        (val_add, ":ref", ":ref_delta"),
        (val_clamp, ":ref", 0, 200),
        (party_set_slot, ":v", slot_sof_village_refugee_count, ":ref"),
      (end_try),

      (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_audience_pending, SOF_AUDIENCE_NONE),
      (assign, reg0, 1),
    (end_try),
    (display_message, "@{s0}", 0x88FFAA),
  ]),

  # script_sof_court_do_set_coexistence_policy
  # Input: param1 = policy (0=Equilibrada, 1=Tolerancia Qadi/Ra'is, 2=Asimilación estricta)
  # Output: reg0 = 1, s0 = mensaje
  ("sof_court_do_set_coexistence_policy",
  [
    (store_script_param, ":policy", 1),
    (val_clamp, ":policy", SOF_COEXIST_BALANCED, SOF_COEXIST_STRICT + 1),
    (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_coexistence_policy, ":policy"),
    (assign, reg0, 1),
    (try_begin),
      (eq, ":policy", SOF_COEXIST_TOLERANT),
      (str_store_string, s0, "@Politica de convivencia: Tolerancia y jueces locales (atrae refugiados y comercio)."),
    (else_try),
      (eq, ":policy", SOF_COEXIST_STRICT),
      (str_store_string, s0, "@Politica de convivencia: Asimilacion estricta (+impuestos locales, riesgo de friccion)."),
    (else_try),
      (str_store_string, s0, "@Politica de convivencia: Equilibrada."),
    (end_try),
    (display_message, "@{s0}", 0xE6D5A7),
  ]),

  # -------------------------------------------------------------------------
  # 4. SPEC #8: LEALTAD GRADUAL, CAPITANES PLEBEYOS Y ASCENSO A BARÓN
  # -------------------------------------------------------------------------

  # script_sof_court_do_companion_favor
  # Input:
  #   param1 = troop_id (compañero)
  #   param2 = favor_type (1=reparto justo/regalo 200d, 2=reconocimiento tras victoria, 3=favor personal)
  # Output: reg0 = 1 éxito / 0 en cooldown, reg1 = nuevo vínculo (0..100), s0 = mensaje
  ("sof_court_do_companion_favor",
  [
    (store_script_param, ":comp_trp", 1),
    (store_script_param, ":favor_type", 2),
    (assign, reg0, 0),
    (troop_get_slot, reg1, ":comp_trp", slot_sof_companion_bond),
    (store_current_day, ":today"),
    (troop_get_slot, ":last_day", ":comp_trp", slot_sof_companion_last_favor_day),
    (store_sub, ":elapsed", ":today", ":last_day"),

    (try_begin),
      (lt, ":elapsed", 5),
      (store_sub, reg2, 5, ":elapsed"),
      (str_store_string, s0, "@La confianza se construye poco a poco: espera {reg2} dias para otro favor personal."),
    (else_try),
      (assign, ":trust_gain", 6),
      (assign, ":respect_gain", 5),
      (assign, ":can_do", 1),

      (try_begin),
        (eq, ":favor_type", 1),
        (store_troop_gold, ":gold", "trp_player"),
        (try_begin),
          (ge, ":gold", 200),
          (troop_remove_gold, "trp_player", 200),
          (assign, ":trust_gain", 9),
          (assign, ":respect_gain", 4),
        (else_try),
          (assign, ":can_do", 0),
          (str_store_string, s0, "@Necesitas 200d para entregar una recompensa digna."),
        (end_try),
      (else_try),
        (eq, ":favor_type", 2),
        (assign, ":trust_gain", 5),
        (assign, ":respect_gain", 10),
      (else_try),
        (assign, ":trust_gain", 8),
        (assign, ":respect_gain", 8),
      (end_try),

      (try_begin),
        (eq, ":can_do", 1),
        (troop_get_slot, ":trust", ":comp_trp", slot_sof_companion_trust),
        (troop_get_slot, ":respect", ":comp_trp", slot_sof_companion_respect),
        (val_add, ":trust", ":trust_gain"),
        (val_add, ":respect", ":respect_gain"),
        (val_clamp, ":trust", 0, 100),
        (val_clamp, ":respect", 0, 100),
        (store_add, ":bond", ":trust", ":respect"),
        (val_div, ":bond", 2),

        (troop_set_slot, ":comp_trp", slot_sof_companion_trust, ":trust"),
        (troop_set_slot, ":comp_trp", slot_sof_companion_respect, ":respect"),
        (troop_set_slot, ":comp_trp", slot_sof_companion_bond, ":bond"),
        (troop_get_slot, ":favors", ":comp_trp", slot_sof_companion_favors_done),
        (val_add, ":favors", 1),
        (troop_set_slot, ":comp_trp", slot_sof_companion_favors_done, ":favors"),
        (troop_set_slot, ":comp_trp", slot_sof_companion_last_favor_day, ":today"),

        (assign, reg0, 1),
        (assign, reg1, ":bond"),
        (str_store_troop_name, s1, ":comp_trp"),
        (str_store_string, s0, "@Vinculo con {s1} fortalecido (Vinculo actual: {reg1}%)."),
      (end_try),
    (end_try),
    (display_message, "@{s0}", 0x88FFAA),
  ]),

  # script_sof_court_do_appoint_captain
  # Input:
  #   param1 = troop_id (compañero con bond >= 60, o 0 para elegir libre del pool trp_sof_pool_captain_01..08)
  #   param2 = role (1=Patrulla, 2=Forrajeo/Vanguardia, 3=Socorro Móvil)
  #   param3 = loot_share (10..40)
  # Output: reg0 = 1 éxito / 0 fallo, reg1 = party_id creado, reg2 = troop_id capitán, s0 = mensaje
  ("sof_court_do_appoint_captain",
  [
    (store_script_param, ":cap_trp", 1),
    (store_script_param, ":role", 2),
    (store_script_param, ":loot_share", 3),
    (assign, reg0, 0),
    (assign, reg1, 0),
    (assign, reg2, 0),

    (val_clamp, ":role", SOF_CAPTAIN_ROLE_PATROL, SOF_CAPTAIN_ROLE_RELIEF + 1),
    (val_clamp, ":loot_share", 10, 41),

    (call_script, "script_sof_court_get_garrison_and_patrol_status"),
    (assign, ":active_caps", reg4),
    (assign, ":max_caps", reg5),
    (assign, reg0, 0),
    (assign, reg1, 0),

    (troop_get_slot, ":rank", "trp_player", slot_sof_player_rank),

    (try_begin),
      (eq, "$freelancer_state", 1),
      (str_store_string, s0, "@Bloqueado: no puedes nombrar capitanes independientes durante Freelancer."),
    (else_try),
      (lt, ":rank", SOF_RANK_BARON),
      (str_store_string, s0, "@Necesitas Rango 4 (Baron / Senor de Feudo) para nombrar Capitanes con hueste propia."),
    (else_try),
      (ge, ":active_caps", ":max_caps"),
      (str_store_string, s0, "@Has alcanzado el tope sano de capitanes activos para tu rango."),
    (else_try),
      (store_troop_gold, ":gold", "trp_player"),
      (lt, ":gold", 500),
      (str_store_string, s0, "@Necesitas 500d para equipar la compania de tu capitan."),
    (else_try),
      # Si cap_trp == 0, buscar un capitán plebeyo libre en trp_sof_pool_captain_01..08
      (assign, ":is_companion", 0),
      (try_begin),
        (le, ":cap_trp", 0),
        (try_for_range, ":cand", "trp_sof_pool_captain_01", "trp_sof_pool_heir_01"),
          (le, ":cap_trp", 0),
          (troop_slot_eq, ":cand", slot_sof_captain_party_id, 0),
          (assign, ":cap_trp", ":cand"),
        (end_try),
      (else_try),
        (is_between, ":cap_trp", "trp_npc1", "trp_kingdom_1_lord"),
        (assign, ":is_companion", 1),
      (end_try),

      (try_begin),
        (le, ":cap_trp", 0),
        (str_store_string, s0, "@No hay capitanes disponibles en el registro."),
      (else_try),
        (eq, ":is_companion", 1),
        (troop_get_slot, ":bond", ":cap_trp", slot_sof_companion_bond),
        (lt, ":bond", 60),
        (assign, reg3, ":bond"),
        (str_store_string, s0, "@Este companero necesita al menos 60% de Vinculo para mandar una hueste (actual: {reg3}%)."),
      (else_try),
        (troop_get_slot, ":old_pid", ":cap_trp", slot_sof_captain_party_id),
        (gt, ":old_pid", 0),
        (party_is_active, ":old_pid"),
        (str_store_string, s0, "@Ese capitan ya comanda una hueste activa en el mapa."),
      (else_try),
        (troop_remove_gold, "trp_player", 500),
        (set_spawn_radius, 2),
        (spawn_around_party, "p_main_party", "pt_sof_pool_party_01"),
        (assign, ":cap_party", reg0),
        (assign, reg0, 0),
        (try_begin),
          (gt, ":cap_party", 0),
          (party_is_active, ":cap_party"),
          (try_begin),
            (eq, ":is_companion", 1),
            (main_party_has_troop, ":cap_trp"),
            (remove_member_from_party, ":cap_trp", "p_main_party"),
          (end_try),
          (party_add_leader, ":cap_party", ":cap_trp"),
          (party_add_members, ":cap_party", "trp_mercenary_swordsman", 12),
          (party_add_members, ":cap_party", "trp_caravan_guard", 8),
          (store_faction_of_troop, ":pfac", "trp_player"),
          (party_set_faction, ":cap_party", ":pfac"),
          # Slot 300 = trp_player para salario real en presupuesto
          (party_set_slot, ":cap_party", 300, "trp_player"),
          (str_store_troop_name, s2, ":cap_trp"),
          (party_set_name, ":cap_party", "@Compania del Capitan {s2}"),
          (try_begin),
            (eq, ":role", SOF_CAPTAIN_ROLE_FORAGE),
            (party_set_ai_behavior, ":cap_party", ai_bhvr_escort_party),
            (party_set_ai_object, ":cap_party", "p_main_party"),
          (else_try),
            (party_set_ai_behavior, ":cap_party", ai_bhvr_patrol_party),
            (party_set_ai_object, ":cap_party", "p_main_party"),
          (end_try),

          (troop_set_slot, ":cap_trp", slot_sof_captain_party_id, ":cap_party"),
          (troop_set_slot, ":cap_trp", slot_sof_captain_role, ":role"),
          (troop_set_slot, ":cap_trp", slot_sof_captain_loot_share, ":loot_share"),
          (val_add, ":active_caps", 1),
          (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_active_captains, ":active_caps"),

          (assign, reg0, 1),
          (assign, reg1, ":cap_party"),
          (assign, reg2, ":cap_trp"),
          (assign, reg3, ":loot_share"),
          (str_store_string, s0, "@Capitan {s2} nombrado con hueste propia (botin {reg3}%, -500d)."),
        (else_try),
          (troop_add_gold, "trp_player", 500),
          (str_store_string, s0, "@No se pudo formar la compania en esta posicion."),
        (end_try),
      (end_try),
    (end_try),
    (display_message, "@{s0}", 0x88FFAA),
  ]),

  # script_sof_court_do_dismiss_captain
  # Input: param1 = troop_id del capitán
  # Output: reg0 = 1 disuelto / 0 no estaba activo, s0 = mensaje
  ("sof_court_do_dismiss_captain",
  [
    (store_script_param, ":cap_trp", 1),
    (assign, reg0, 0),
    (troop_get_slot, ":pid", ":cap_trp", slot_sof_captain_party_id),

    (try_begin),
      (gt, ":pid", 0),
      (try_begin),
        (party_is_active, ":pid"),
        (remove_party, ":pid"),
      (end_try),
      (troop_set_slot, ":cap_trp", slot_sof_captain_party_id, 0),
      (troop_set_slot, ":cap_trp", slot_sof_captain_role, SOF_CAPTAIN_ROLE_NONE),
      (faction_get_slot, ":active_caps", "fac_player_supporters_faction", slot_sof_faction_active_captains),
      (val_sub, ":active_caps", 1),
      (val_max, ":active_caps", 0),
      (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_active_captains, ":active_caps"),
      (assign, reg0, 1),
      (str_store_troop_name, s1, ":cap_trp"),
      (str_store_string, s0, "@Hueste del Capitan {s1} licenciada de forma segura."),
    (else_try),
      (str_store_string, s0, "@Ese capitan no tiene ninguna hueste activa."),
    (end_try),
    (display_message, "@{s0}", 0xE6D5A7),
  ]),

  # script_sof_court_do_elevate_to_baron
  # Input: param1 = troop_id (compañero o capitán), param2 = center_id (feudo propio)
  # Output: reg0 = 1 éxito / 0 fallo, s0 = mensaje
  ("sof_court_do_elevate_to_baron",
  [
    (store_script_param, ":cand_trp", 1),
    (store_script_param, ":center_id", 2),
    (assign, reg0, 0),

    (troop_get_slot, ":rank", "trp_player", slot_sof_player_rank),
    (troop_get_slot, ":bond", ":cand_trp", slot_sof_companion_bond),
    (troop_get_slot, ":origin", ":cand_trp", slot_sof_captain_origin_rank),

    (try_begin),
      (lt, ":rank", SOF_RANK_MONARCH),
      (neg|faction_slot_eq, "$players_kingdom", 11, "trp_player"),
      (str_store_string, s0, "@Solo un Rey, Sultan o Gran Maestre (Rango 6) puede elevar a Baron o Comendador."),
    (else_try),
      (lt, ":bond", 80),
      (neq, ":origin", SOF_CAPTAIN_ORIGIN_COMMONER),
      (assign, reg1, ":bond"),
      (str_store_string, s0, "@Se requiere al menos 80% de Vinculo para elevar a este companero (actual: {reg1}%)."),
    (else_try),
      (neg|is_between, ":center_id", "p_town_1", "p_salt_mine"),
      (str_store_string, s0, "@Selecciona un feudo valido para conceder la baronia."),
    (else_try),
      (neg|party_slot_eq, ":center_id", 7, "trp_player"),
      (str_store_string, s0, "@Solo puedes conceder feudos que te pertenezcan directamente."),
    (else_try),
      # Disolver partida de capitán previa si tenía una activa
      (troop_get_slot, ":old_pid", ":cand_trp", slot_sof_captain_party_id),
      (try_begin),
        (gt, ":old_pid", 0),
        (call_script, "script_sof_court_do_dismiss_captain", ":cand_trp"),
      (end_try),

      # Si estaba en la hueste del jugador, retirarlo antes de investirlo
      (try_begin),
        (main_party_has_troop, ":cand_trp"),
        (remove_member_from_party, ":cand_trp", "p_main_party"),
      (end_try),

      # Asignar estandarte único (corrigiendo el bug de val_add 0)
      (val_add, "$g_companions_banner_id", 1),
      (assign, ":b_idx", 136),
      (val_sub, ":b_idx", 129),
      (val_sub, ":b_idx", "$g_companions_banner_id"),
      (val_max, ":b_idx", 0),
      (store_add, ":banner_spr", "spr_banner_a", ":b_idx"),
      (troop_set_slot, ":cand_trp", 13, ":banner_spr"),
      (troop_set_slot, ":cand_trp", 2, 2),
      (troop_set_slot, ":cand_trp", 82, 6),
      (troop_set_faction, ":cand_trp", "fac_player_supporters_faction"),
      (call_script, "script_give_center_to_lord", ":center_id", ":cand_trp", 0),
      (troop_set_slot, ":cand_trp", slot_sof_captain_origin_rank, SOF_CAPTAIN_ORIGIN_BARON),

      # Fricción manejable con la nobleza tradicional de la facción (-2 relación)
      (try_for_range, ":lord", "trp_knight_1_1", "trp_kingdom_1_pretender"),
        (store_faction_of_troop, ":lfac", ":lord"),
        (eq, ":lfac", "fac_player_supporters_faction"),
        (call_script, "script_troop_change_relation_with_troop", "trp_player", ":lord", -2),
      (end_try),

      (assign, reg0, 1),
      (str_store_troop_name, s1, ":cand_trp"),
      (str_store_party_name, s2, ":center_id"),
      (str_store_string, s0, "@{s1} ha sido elevado a Baron/Comendador de {s2} con estandarte propio."),
    (end_try),
    (display_message, "@{s0}", 0x88FFAA),
  ]),

  # -------------------------------------------------------------------------
  # 5. TICKS ESCALONADOS (24h y 168h — sin try_for_parties frecuentes)
  # -------------------------------------------------------------------------

  # script_sof_court_do_daily_tick (24h)
  ("sof_court_do_daily_tick",
  [
    # 1. Efecto diario de la política de raciones del Ayudante de Campamento
    (troop_get_slot, ":aide", "trp_player", slot_sof_camp_aide_active),
    (try_begin),
      (eq, ":aide", 1),
      (troop_get_slot, ":ration", "trp_player", slot_sof_camp_ration_policy),
      (party_get_morale, ":morale", "p_main_party"),
      (party_get_slot, ":forage", "p_main_party", slot_sof_party_forage),
      (try_begin),
        (eq, ":ration", SOF_RATION_GENEROUS),
        (val_add, ":morale", 2),
        (val_sub, ":forage", 4),
      (else_try),
        (eq, ":ration", SOF_RATION_STRICT),
        (val_sub, ":morale", 2),
        (val_add, ":forage", 3),
      (end_try),
      (val_clamp, ":morale", 0, 100),
      (val_clamp, ":forage", 0, 100),
      (party_set_morale, "p_main_party", ":morale"),
      (party_set_slot, "p_main_party", slot_sof_party_forage, ":forage"),
    (end_try),

    # 2. Auditar partidas activas de capitanes con guardia (gt, ":pid", 0)
    (assign, ":alive_caps", 0),
    (try_for_range, ":cap_trp", "trp_sof_pool_captain_01", "trp_sof_pool_heir_01"),
      (troop_get_slot, ":pid", ":cap_trp", slot_sof_captain_party_id),
      (try_begin),
        (gt, ":pid", 0),
        (party_is_active, ":pid"),
        (val_add, ":alive_caps", 1),
      (else_try),
        (gt, ":pid", 0),
        (troop_set_slot, ":cap_trp", slot_sof_captain_party_id, 0),
        (troop_set_slot, ":cap_trp", slot_sof_captain_role, SOF_CAPTAIN_ROLE_NONE),
      (end_try),
    (end_try),
    (try_for_range, ":comp_trp", "trp_npc1", "trp_kingdom_1_lord"),
      (troop_get_slot, ":pid", ":comp_trp", slot_sof_captain_party_id),
      (try_begin),
        (gt, ":pid", 0),
        (party_is_active, ":pid"),
        (val_add, ":alive_caps", 1),
      (else_try),
        (gt, ":pid", 0),
        (troop_set_slot, ":comp_trp", slot_sof_captain_party_id, 0),
        (troop_set_slot, ":comp_trp", slot_sof_captain_role, SOF_CAPTAIN_ROLE_NONE),
      (end_try),
    (end_try),
    (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_active_captains, ":alive_caps"),

    # 3. Refrescar recomendaciones proactivas del consejero
    (call_script, "script_sof_court_do_refresh_advisor"),
  ]),

  # script_sof_court_do_weekly_tick (168h)
  ("sof_court_do_weekly_tick",
  [
    # 1. Cobrar salarios semanales reales de los 5 consejeros de corte
    (assign, ":court_wages", 0),
    (try_for_range, ":off_slot", slot_sof_faction_seneschal, slot_sof_faction_chamberlain + 1),
      (neq, ":off_slot", slot_sof_faction_chapter_votes),
      (faction_get_slot, ":holder", "fac_player_supporters_faction", ":off_slot"),
      (gt, ":holder", 0),
      (troop_get_slot, ":wage", ":holder", slot_sof_advisor_wage),
      (val_max, ":wage", 100),
      (val_add, ":court_wages", ":wage"),
    (end_try),
    (try_begin),
      (gt, ":court_wages", 0),
      (store_troop_gold, ":pgold", "trp_player"),
      (try_begin),
        (ge, ":pgold", ":court_wages"),
        (troop_remove_gold, "trp_player", ":court_wages"),
        (assign, reg1, ":court_wages"),
        (display_message, "@Estipendios semanales de tu Corte Cultural: -{reg1}d.", 0xE6D5A7),
      (else_try),
        (troop_get_slot, ":chest", "trp_player", slot_sof_camp_chest_gold),
        (ge, ":chest", ":court_wages"),
        (val_sub, ":chest", ":court_wages"),
        (troop_set_slot, "trp_player", slot_sof_camp_chest_gold, ":chest"),
        (assign, reg1, ":court_wages"),
        (display_message, "@Estipendios de Corte cubiertos desde el cofre de campamento: -{reg1}d.", 0xE6D5A7),
      (end_try),
    (end_try),

    # 2. Convivencia cultural (#38) y flujo pacífico de refugiados (#40) en aldeas propias
    (faction_get_slot, ":policy", "fac_player_supporters_faction", slot_sof_faction_coexistence_policy),
    (assign, ":owned_fiefs", 0),
    (try_for_range, ":v", "p_village_1", "p_salt_mine"),
      (party_slot_eq, ":v", 7, "trp_player"),
      (val_add, ":owned_fiefs", 1),
      (party_get_slot, ":coex", ":v", slot_sof_village_coexistence),
      (party_get_slot, ":ref", ":v", slot_sof_village_refugee_count),
      (party_get_slot, ":raid_until", ":v", slot_sof_village_raid_pause_until_day),
      (store_current_day, ":today"),

      (try_begin),
        (eq, ":policy", SOF_COEXIST_TOLERANT),
        (val_add, ":coex", 4),
        (try_begin),
          (ge, ":today", ":raid_until"),
          (val_add, ":ref", 8),
        (end_try),
      (else_try),
        (eq, ":policy", SOF_COEXIST_STRICT),
        (val_sub, ":coex", 4),
      (else_try),
        (val_add, ":coex", 1),
        (try_begin),
          (ge, ":today", ":raid_until"),
          (ge, ":coex", 60),
          (val_add, ":ref", 3),
        (end_try),
      (end_try),
      (val_clamp, ":coex", 0, 100),
      (val_clamp, ":ref", 0, 200),
      (party_set_slot, ":v", slot_sof_village_coexistence, ":coex"),
      (party_set_slot, ":v", slot_sof_village_refugee_count, ":ref"),
    (end_try),

    # 3. Generar nueva audiencia de corte semanal si no hay ninguna pendiente y tiene feudo o Rango >= 4
    (troop_get_slot, ":rank", "trp_player", slot_sof_player_rank),
    (faction_get_slot, ":pending_aud", "fac_player_supporters_faction", slot_sof_faction_audience_pending),
    (try_begin),
      (eq, ":pending_aud", SOF_AUDIENCE_NONE),
      (this_or_next|gt, ":owned_fiefs", 0),
      (ge, ":rank", SOF_RANK_BARON),
      (store_random_in_range, ":new_case", SOF_AUDIENCE_IRRIGATION, SOF_AUDIENCE_SETTLER_FRICTION + 1),
      (faction_set_slot, "fac_player_supporters_faction", slot_sof_faction_audience_pending, ":new_case"),
      (display_message, "@Tu tribunal de corte tiene una nueva audiencia pendiente.", 0x88FFAA),
    (end_try),

    # 4. Progresión semanal gradual de vínculo con compañeros activos en la hueste
    (troop_get_slot, ":cmd_trust", "trp_player", slot_sof_commander_trust),
    (try_for_range, ":comp_trp", "trp_npc1", "trp_kingdom_1_lord"),
      (main_party_has_troop, ":comp_trp"),
      (troop_get_slot, ":trust", ":comp_trp", slot_sof_companion_trust),
      (troop_get_slot, ":respect", ":comp_trp", slot_sof_companion_respect),
      (val_add, ":trust", 2),
      (try_begin),
        (ge, ":cmd_trust", 40),
        (val_add, ":respect", 3),
      (else_try),
        (val_add, ":respect", 1),
      (end_try),
      (val_clamp, ":trust", 0, 100),
      (val_clamp, ":respect", 0, 100),
      (store_add, ":bond", ":trust", ":respect"),
      (val_div, ":bond", 2),
      (troop_set_slot, ":comp_trp", slot_sof_companion_trust, ":trust"),
      (troop_set_slot, ":comp_trp", slot_sof_companion_respect, ":respect"),
      (troop_set_slot, ":comp_trp", slot_sof_companion_bond, ":bond"),
    (end_try),
  ]),
]


# ===========================================================================
# TRIGGERS ESCALONADOS (SOF_COURT_SIMPLE_TRIGGERS / SOF_COURT_TRIGGERS)
# ===========================================================================
SOF_COURT_SIMPLE_TRIGGERS = [
  (24,
  [
    (call_script, "script_sof_court_do_daily_tick"),
  ]),

  (168,
  [
    (call_script, "script_sof_court_do_weekly_tick"),
  ]),
]

SOF_COURT_TRIGGERS = []


# ===========================================================================
# MENÚS MÍNIMOS DE PRUEBA (SOF_COURT_MENUS — sin presentaciones complejas)
# ===========================================================================
SOF_COURT_MENUS = [

  ("sof_court_camp_hub", 0,
    "Corte Cultural, Guarniciones y Capitanes (Specs #7 y #8)^{s10}^{s11}",
    "none",
    [
      (call_script, "script_sof_court_get_camp_aide_status"),
      (str_store_string, s10, "@Ayudante de Campamento: {s1}"),
      (call_script, "script_sof_court_get_garrison_and_patrol_status"),
      (str_store_string, s11, "@Destacamentos: {s0}"),
    ],
    [
      ("sof_c_aide_deposit", [], "Cofre_de_campamento:_Depositar_500d.",
      [
        (call_script, "script_sof_court_do_camp_aide_action", 2, 500),
        (jump_to_menu, "mnu_sof_court_camp_hub"),
      ]),

      ("sof_c_aide_withdraw", [], "Cofre_de_campamento:_Retirar_500d.",
      [
        (call_script, "script_sof_court_do_camp_aide_action", 3, 500),
        (jump_to_menu, "mnu_sof_court_camp_hub"),
      ]),

      ("sof_c_aide_forage", [], "Ayudante:_Forrajeo_limpio_(+20_agua,_+25_forraje).",
      [
        (call_script, "script_sof_court_do_camp_aide_action", 4, 0),
        (jump_to_menu, "mnu_sof_court_camp_hub"),
      ]),

      ("sof_c_aide_rations", [], "Cambiar_raciones:_Generosas_(+moral).",
      [
        (call_script, "script_sof_court_do_camp_aide_action", 5, SOF_RATION_GENEROUS),
        (jump_to_menu, "mnu_sof_court_camp_hub"),
      ]),

      ("sof_c_open_advisors", [], "Corte_Real_y_Consejero_Proactivo_(cargos_y_poderes).",
      [
        (jump_to_menu, "mnu_sof_court_advisors"),
      ]),

      ("sof_c_open_garrisons", [], "Reclutadores,_Patrullas_y_Capitanes_Plebeyos.",
      [
        (jump_to_menu, "mnu_sof_court_garrisons"),
      ]),

      ("sof_c_open_audience", [], "Audiencias_de_Corte_y_Convivencia_Cultural.",
      [
        (jump_to_menu, "mnu_sof_court_audience"),
      ]),

      ("sof_c_back_camp", [], "Volver_al_campamento.",
      [
        (jump_to_menu, "mnu_camp"),
      ]),
    ],
  ),

  ("sof_court_advisors", 0,
    "Corte Real: {s0}^1) {s1} | 2) {s2}^3) {s3} | 4) {s4} | 5) {s5}^Consejero proactivo:^ - Rec 1: {s8}^ - Rec 2: {s9}",
    "none",
    [
      (call_script, "script_sof_court_get_advisor_recommendations"),
      (str_store_string, s8, "@{s1}"),
      (str_store_string, s9, "@{s2}"),
      (call_script, "script_sof_court_get_court_summary"),
    ],
    [
      ("sof_ca_appoint_1", [], "Nombrar_Senescal_/_Wazir_(pool_consejeros).",
      [
        (call_script, "script_sof_court_do_appoint_office", SOF_OFFICE_SENESCHAL_WAZIR, 0),
        (jump_to_menu, "mnu_sof_court_advisors"),
      ]),

      ("sof_ca_appoint_2", [], "Nombrar_Condestable_/_Atabeg_(pool_consejeros).",
      [
        (call_script, "script_sof_court_do_appoint_office", SOF_OFFICE_CONSTABLE_ATABEG, 0),
        (jump_to_menu, "mnu_sof_court_advisors"),
      ]),

      ("sof_ca_appoint_3", [], "Nombrar_Mariscal_/_Hajib_(pool_consejeros).",
      [
        (call_script, "script_sof_court_do_appoint_office", SOF_OFFICE_MARSHAL_HAJIB, 0),
        (jump_to_menu, "mnu_sof_court_advisors"),
      ]),

      ("sof_ca_appoint_4", [], "Nombrar_Canciller_/_Qadi_(pool_consejeros).",
      [
        (call_script, "script_sof_court_do_appoint_office", SOF_OFFICE_CHANCELLOR_QADI, 0),
        (jump_to_menu, "mnu_sof_court_advisors"),
      ]),

      ("sof_ca_appoint_5", [], "Nombrar_Chambelan_/_Muhtasib_(pool_consejeros).",
      [
        (call_script, "script_sof_court_do_appoint_office", SOF_OFFICE_CHAMBERLAIN_MUHTASIB, 0),
        (jump_to_menu, "mnu_sof_court_advisors"),
      ]),

      ("sof_ca_power_1", [], "Usar_poder_de_Senescal_/_Wazir_(auditoria_fiscal).",
      [
        (call_script, "script_sof_court_do_use_office_power", SOF_OFFICE_SENESCHAL_WAZIR),
        (jump_to_menu, "mnu_sof_court_advisors"),
      ]),

      ("sof_ca_rec1_approve", [], "Consejero:_Aprobar_Recomendacion_1.",
      [
        (call_script, "script_sof_court_do_execute_advisor_rec", 1, 0),
        (jump_to_menu, "mnu_sof_court_advisors"),
      ]),

      ("sof_ca_rec1_delegate", [], "Consejero:_Delegar_Recomendacion_1_(50d).",
      [
        (call_script, "script_sof_court_do_execute_advisor_rec", 1, 1),
        (jump_to_menu, "mnu_sof_court_advisors"),
      ]),

      ("sof_ca_back", [], "Volver.",
      [
        (jump_to_menu, "mnu_sof_court_camp_hub"),
      ]),
    ],
  ),

  ("sof_court_garrisons", 0,
    "Guarniciones, Patrullas y Capitanes^{s0}",
    "none",
    [
      (call_script, "script_sof_court_get_garrison_and_patrol_status"),
    ],
    [
      ("sof_cg_recruiter", [], "Enviar_reclutador_regional_(15_reclutas).",
      [
        (call_script, "script_sof_court_do_dispatch_recruiter", "p_main_party", 15),
        (jump_to_menu, "mnu_sof_court_garrisons"),
      ]),

      ("sof_cg_patrol", [], "Desplegar_patrulla_ligera_de_la_Casa_(400d).",
      [
        (call_script, "script_sof_court_do_spawn_patrol", "p_main_party", 1),
        (jump_to_menu, "mnu_sof_court_garrisons"),
      ]),

      ("sof_cg_captain_patrol", [], "Nombrar_Capitan_plebeyo_de_Patrulla_(Rango_4+,_500d).",
      [
        (call_script, "script_sof_court_do_appoint_captain", 0, SOF_CAPTAIN_ROLE_PATROL, 20),
        (jump_to_menu, "mnu_sof_court_garrisons"),
      ]),

      ("sof_cg_captain_forage", [], "Nombrar_Capitan_plebeyo_de_Vanguardia_(Rango_4+,_500d).",
      [
        (call_script, "script_sof_court_do_appoint_captain", 0, SOF_CAPTAIN_ROLE_FORAGE, 25),
        (jump_to_menu, "mnu_sof_court_garrisons"),
      ]),

      ("sof_cg_back", [], "Volver.",
      [
        (jump_to_menu, "mnu_sof_court_camp_hub"),
      ]),
    ],
  ),

  ("sof_court_audience", 0,
    "{s0}^Caso actual: {s1}^Politica de convivencia: {s6}",
    "none",
    [
      (call_script, "script_sof_court_get_court_summary"),
      (call_script, "script_sof_court_get_audience_case"),
    ],
    [
      ("sof_aud_opt1",
      [
        (faction_slot_ge, "fac_player_supporters_faction", slot_sof_faction_audience_pending, 1),
      ],
      "Fallo_1:_{s2}",
      [
        (call_script, "script_sof_court_do_resolve_audience", 1),
        (jump_to_menu, "mnu_sof_court_audience"),
      ]),

      ("sof_aud_opt2",
      [
        (faction_slot_ge, "fac_player_supporters_faction", slot_sof_faction_audience_pending, 1),
      ],
      "Fallo_2:_{s3}",
      [
        (call_script, "script_sof_court_do_resolve_audience", 2),
        (jump_to_menu, "mnu_sof_court_audience"),
      ]),

      ("sof_aud_opt3",
      [
        (faction_slot_ge, "fac_player_supporters_faction", slot_sof_faction_audience_pending, 1),
      ],
      "Fallo_3:_{s4}",
      [
        (call_script, "script_sof_court_do_resolve_audience", 3),
        (jump_to_menu, "mnu_sof_court_audience"),
      ]),

      ("sof_coex_tolerant", [], "Politica:_Tolerancia_(jueces_locales_Qadi/Ra'is).",
      [
        (call_script, "script_sof_court_do_set_coexistence_policy", SOF_COEXIST_TOLERANT),
        (jump_to_menu, "mnu_sof_court_audience"),
      ]),

      ("sof_coex_balanced", [], "Politica:_Convivencia_equilibrada.",
      [
        (call_script, "script_sof_court_do_set_coexistence_policy", SOF_COEXIST_BALANCED),
        (jump_to_menu, "mnu_sof_court_audience"),
      ]),

      ("sof_coex_strict", [], "Politica:_Asimilacion_estricta.",
      [
        (call_script, "script_sof_court_do_set_coexistence_policy", SOF_COEXIST_STRICT),
        (jump_to_menu, "mnu_sof_court_audience"),
      ]),

      ("sof_aud_back", [], "Volver.",
      [
        (jump_to_menu, "mnu_sof_court_camp_hub"),
      ]),
    ],
  ),
]


# ===========================================================================
# DIÁLOGOS MÍNIMOS DE PRUEBA PARA COMPAÑEROS Y CAPITANES (SOF_COURT_DIALOGS)
# ===========================================================================
SOF_COURT_DIALOGS = [

  [plyr|anyone, "member_question_2",
    [
      (is_between, "$g_talk_troop", "trp_npc1", "trp_kingdom_1_lord"),
    ],
    "Hablemos de tu lealtad, favores y mando de capitan (Spec #8).",
    "sof_court_companion_hub", []],

  [anyone, "sof_court_companion_hub",
    [
      (call_script, "script_sof_court_get_companion_loyalty", "$g_talk_troop"),
    ],
    "Mi lealtad se mide con hechos, senor. (Confianza: {reg0}%, Respeto: {reg1}%, Vinculo: {reg2}% — {s1})",
    "sof_court_companion_options", []],

  [plyr|anyone, "sof_court_companion_options", [],
    "Quiero recompensar tu lealtad con 200 denares del botin.",
    "sof_court_companion_reply",
    [
      (call_script, "script_sof_court_do_companion_favor", "$g_talk_troop", 1),
    ]],

  [plyr|anyone, "sof_court_companion_options", [],
    "Quiero nombrarte Capitan con hueste propia (requiere Rango 4+, Vinculo >= 60%, 500d).",
    "sof_court_companion_reply",
    [
      (call_script, "script_sof_court_do_appoint_captain", "$g_talk_troop", SOF_CAPTAIN_ROLE_PATROL, 20),
    ]],

  [anyone, "sof_court_companion_reply", [],
    "{s0}",
    "do_member_trade", []],

  [plyr|anyone, "sof_court_companion_options", [],
    "Hablaremos mas tarde.",
    "do_member_trade", []],
]
