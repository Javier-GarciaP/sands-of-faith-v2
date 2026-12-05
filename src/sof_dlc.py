# -*- coding: utf-8 -*-
"""Módulo del DLC Sangre, Honor y Legado de Outremer (Spec #12 — #151–#170).

Implementa las 20 mecánicas épicas del DLC de forma 100 % desacoplada de UI:
  #151 Guardia Juramentada (trp_sof_pool_sworn_guard_01..12) + 3 cofres de Loadout
       (trp_sof_pool_loadout_chest_01..03).
  #152 Eventos heroicos en vivo (defensa del rey, duelo en brecha, carga desesperada).
  #153 Pacto secreto de traición al toque de cuerno (slot_sof_horn_betrayal_pact_*).
  #154 6 Grandes Reliquias Sagradas físicas (itm_sof_pool_relic_01..06).
  #155 Rivalidad Caballeresca Enemigo Digno (slot_sof_worthy_enemy_score).
  #156 Brulotes navales incendiarios (pt_sof_pool_fire_ship, slot_sof_naval_fire_ships).
  #157 Guerra psicológica en asedios (slot_sof_siege_psywar_morale).
  #158 Rescate de aldeas en vivo (scn_sof_pool_village_rescue).
  #159 Juicio por Combate formal (mt_duel_with_lord).
  #160 Votos solemnes de Cruzada / Nadr (slot_sof_solemn_vow_*).
  #161 Emboscadas nocturnas Fida'i (scn_sof_pool_fidai_tent).
  #162 Infiltración urbana real (disfraz, soborno, sabotaje, extracción).
  #163 Medicina de campaña, heridas persistentes y Orden de San Lázaro.
  #164 Motines pos-asedio y disciplina de saqueo.
  #165 Armas/Armaduras de Linaje (itm_sof_pool_lineage_01..16).
  #166 Fundación de Orden Militar / Hermandad Ribat propia (trp_sof_pool_order_troop_01..12).
  #167 Cetrería y banquetes diplomáticos de tregua (Hudna).
  #168 Gran Torneo Internacional Furusiya / Justas de Tierra Santa.
  #169 Sucesión dinástica jugable (abdicación voluntaria + caída mortal).
  #170 5 Maravillas Históricas de Tierra Santa (Acre, Jerusalén, Damasco, Alejandría, Krak).

Prohibido tocar src/module_presentations.py.
Toda consulta y acción se expone mediante script_sof_dlc_get_* y script_sof_dlc_do_*
devolviendo resultados en reg0..reg10 y textos en s0..s10 para Specs #10 y #13.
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
# SCRIPTS DEL DLC SANGRE, HONOR Y LEGADO (SOF_DLC_SCRIPTS)
# ===========================================================================
SOF_DLC_SCRIPTS = [

  # -------------------------------------------------------------------------
  # 1. INICIALIZACIÓN DEL MUNDO DLC (Spec #12)
  # -------------------------------------------------------------------------

  # script_sof_dlc_do_init_world
  # Inicializa slots del DLC, las 5 Maravillas Históricas y el ciclo Furusiya.
  ("sof_dlc_do_init_world",
  [
    (assign, ":pf", "fac_player_supporters_faction"),
    (store_current_day, ":day"),

    # #151 Guardia Juramentada y Loadout inicial
    (troop_set_slot, "trp_player", slot_sof_sworn_guard_slot, 0),
    (troop_set_slot, "trp_player", slot_sof_sworn_guard_doctrine, SOF_SWORN_DOCTRINE_PROTECT),
    (troop_set_slot, "trp_player", slot_sof_sworn_guard_heraldry, 1),
    (troop_set_slot, "trp_player", slot_sof_active_loadout_index, SOF_LOADOUT_HEAVY_FIELD),

    # #152 Eventos heroicos en vivo
    (troop_set_slot, "trp_player", slot_sof_heroic_event_cd_day, 0),
    (faction_set_slot, ":pf", slot_sof_faction_heroic_event_type, SOF_HEROIC_EVENT_NONE),
    (faction_set_slot, ":pf", slot_sof_faction_heroic_event_bonus, 0),

    # #153 Pacto secreto al toque de cuerno
    (troop_set_slot, "trp_player", slot_sof_horn_betrayal_pact_faction, 0),
    (troop_set_slot, "trp_player", slot_sof_horn_betrayal_pact_price, 0),

    # #154 Grandes Reliquias Sagradas
    (party_set_slot, "p_main_party", slot_sof_relic_held_id, SOF_RELIC_NONE),
    (faction_set_slot, ":pf", slot_sof_faction_holy_war_relic, SOF_RELIC_NONE),

    # #156 Brulotes navales
    (party_set_slot, "p_main_party", slot_sof_naval_fire_ships, 0),

    # #159 Juicio por Combate
    (faction_set_slot, ":pf", slot_sof_faction_trial_combat_target, 0),

    # #160 Votos solemnes
    (troop_set_slot, "trp_player", slot_sof_solemn_vow_type, SOF_VOW_NONE),
    (troop_set_slot, "trp_player", slot_sof_solemn_vow_deadline, 0),
    (troop_set_slot, "trp_player", slot_sof_solemn_vow_target, 0),

    # #161 Fida'i, #162 Infiltración, #164 Motín pos-asedio
    (faction_set_slot, ":pf", slot_sof_faction_fidai_threat_level, 0),
    (faction_set_slot, ":pf", slot_sof_faction_infiltration_center, 0),
    (faction_set_slot, ":pf", slot_sof_faction_infiltration_cover, SOF_INFIL_COVER_NONE),
    (faction_set_slot, ":pf", slot_sof_faction_mutiny_risk, 0),

    # #163 Medicina de campaña y San Lázaro
    (troop_set_slot, "trp_player", slot_sof_wound_state, SOF_WOUND_NONE),
    (troop_set_slot, "trp_player", slot_sof_wound_recovery_days, 0),
    (troop_set_slot, "trp_player", slot_sof_st_lazarus_vow, 0),

    # #165 Arma de Linaje
    (troop_set_slot, "trp_player", slot_sof_lineage_weapon_item, 0),
    (troop_set_slot, "trp_player", slot_sof_lineage_weapon_kills, 0),
    (troop_set_slot, "trp_player", slot_sof_lineage_forge_ready_day, 0),
    (troop_set_slot, "trp_player", slot_sof_lineage_forge_tier, 0),

    # #166 Orden Militar / Hermandad Ribat propia
    (troop_set_slot, "trp_player", slot_sof_own_order_rank, 0),
    (faction_set_slot, ":pf", slot_sof_faction_own_order_charter, 0),
    (faction_set_slot, ":pf", slot_sof_faction_own_order_doctrine, SOF_ORDER_RULE_NONE),
    (faction_set_slot, ":pf", slot_sof_faction_own_order_center, 0),
    (faction_set_slot, ":pf", slot_sof_faction_own_order_strength, 0),

    # #167 Banquetes y #168 Torneo Furusiya bianual
    (faction_set_slot, ":pf", slot_sof_faction_banquet_cd_day, 0),
    (store_add, ":next_furusiya", ":day", 90),
    (faction_set_slot, ":pf", slot_sof_faction_furusiya_next_day, ":next_furusiya"),
    (troop_set_slot, "trp_player", slot_sof_furusiya_champion_rank, 0),

    # #169 Sucesión dinástica jugable
    (troop_set_slot, "trp_player", slot_sof_heir_designated, "trp_sof_pool_heir_01"),
    (troop_set_slot, "trp_player", slot_sof_succession_generation, 1),

    # #170 5 Maravillas Históricas de Tierra Santa
    (faction_set_slot, ":pf", slot_sof_faction_wonder_bonus_flags, 0),
    (party_set_slot, "p_town_4", slot_sof_center_wonder_id, SOF_WONDER_ACRE_CHAIN_HARBOR),
    (party_set_slot, "p_town_4", slot_sof_center_wonder_progress, 0),
    (party_set_slot, "p_town_6", slot_sof_center_wonder_id, SOF_WONDER_JERUSALEM_HOSPITAL),
    (party_set_slot, "p_town_6", slot_sof_center_wonder_progress, 0),
    (party_set_slot, "p_town_19", slot_sof_center_wonder_id, SOF_WONDER_DAMASCUS_BIMARISTAN),
    (party_set_slot, "p_town_19", slot_sof_center_wonder_progress, 0),
    (party_set_slot, "p_town_18", slot_sof_center_wonder_id, SOF_WONDER_ALEXANDRIA_PHAROS),
    (party_set_slot, "p_town_18", slot_sof_center_wonder_progress, 0),
    (party_set_slot, "p_castle_11", slot_sof_center_wonder_id, SOF_WONDER_KRAK_TRIPLE_WALL),
    (party_set_slot, "p_castle_11", slot_sof_center_wonder_progress, 0),
  ]),

  # -------------------------------------------------------------------------
  # 2. CONSULTAS API (script_sof_dlc_get_*)
  # -------------------------------------------------------------------------

  # script_sof_dlc_get_overview
  # Resumen ejecutivo del DLC para Pantallas 2, 3 y 5 (Spec #10/#13).
  # Output:
  #   reg0 = guardia_count (0..12)
  #   reg1 = relic_held (0..6)
  #   reg2 = solemn_vow_type (0..4)
  #   reg3 = wound_state (0..4)
  #   reg4 = own_order_charter (0/1)
  #   reg5 = wonders_completed (0..5)
  #   reg6 = succession_generation (1+)
  #   reg7 = active_loadout (1..3)
  #   s0   = resumen compacto
  ("sof_dlc_get_overview",
  [
    (assign, ":pf", "fac_player_supporters_faction"),
    (troop_get_slot, ":guard_n", "trp_player", slot_sof_sworn_guard_slot),
    (party_get_slot, ":relic", "p_main_party", slot_sof_relic_held_id),
    (troop_get_slot, ":vow", "trp_player", slot_sof_solemn_vow_type),
    (troop_get_slot, ":wound", "trp_player", slot_sof_wound_state),
    (faction_get_slot, ":order", ":pf", slot_sof_faction_own_order_charter),
    (troop_get_slot, ":gen", "trp_player", slot_sof_succession_generation),
    (try_begin),
      (le, ":gen", 0),
      (assign, ":gen", 1),
    (end_try),
    (troop_get_slot, ":loadout", "trp_player", slot_sof_active_loadout_index),
    (try_begin),
      (le, ":loadout", 0),
      (assign, ":loadout", SOF_LOADOUT_HEAVY_FIELD),
    (end_try),

    (faction_get_slot, ":wflags", ":pf", slot_sof_faction_wonder_bonus_flags),
    (assign, ":wcount", 0),
    (try_begin),
      (store_and, ":t", ":wflags", SOF_WONDER_BIT_ACRE),
      (gt, ":t", 0),
      (val_add, ":wcount", 1),
    (end_try),
    (try_begin),
      (store_and, ":t", ":wflags", SOF_WONDER_BIT_JERUSALEM),
      (gt, ":t", 0),
      (val_add, ":wcount", 1),
    (end_try),
    (try_begin),
      (store_and, ":t", ":wflags", SOF_WONDER_BIT_DAMASCUS),
      (gt, ":t", 0),
      (val_add, ":wcount", 1),
    (end_try),
    (try_begin),
      (store_and, ":t", ":wflags", SOF_WONDER_BIT_ALEXANDRIA),
      (gt, ":t", 0),
      (val_add, ":wcount", 1),
    (end_try),
    (try_begin),
      (store_and, ":t", ":wflags", SOF_WONDER_BIT_KRAK),
      (gt, ":t", 0),
      (val_add, ":wcount", 1),
    (end_try),

    (assign, reg0, ":guard_n"),
    (assign, reg1, ":relic"),
    (assign, reg2, ":vow"),
    (assign, reg3, ":wound"),
    (assign, reg4, ":order"),
    (assign, reg5, ":wcount"),
    (assign, reg6, ":gen"),
    (assign, reg7, ":loadout"),
    (str_store_string, s0, "@Guardia {reg0}/12 | Reliquia #{reg1} | Maravillas {reg5}/5 | Gen.{reg6}"),
  ]),

  # script_sof_dlc_get_sworn_guard_status
  # Consulta estado de la Guardia Juramentada (#151).
  # Output:
  #   reg0 = guard_count (0..12)
  #   reg1 = doctrine (1=Proteger, 2=Vengar)
  #   reg2 = heraldry (1..4)
  #   reg3 = active_loadout (1..3)
  #   s0   = descripción doctrina
  #   s1   = resumen compacto
  ("sof_dlc_get_sworn_guard_status",
  [
    (troop_get_slot, ":cnt", "trp_player", slot_sof_sworn_guard_slot),
    (troop_get_slot, ":doc", "trp_player", slot_sof_sworn_guard_doctrine),
    (troop_get_slot, ":her", "trp_player", slot_sof_sworn_guard_heraldry),
    (troop_get_slot, ":ld", "trp_player", slot_sof_active_loadout_index),
    (try_begin),
      (eq, ":doc", SOF_SWORN_DOCTRINE_AVENGE),
      (str_store_string, s0, "@Vengarme si caigo"),
    (else_try),
      (assign, ":doc", SOF_SWORN_DOCTRINE_PROTECT),
      (str_store_string, s0, "@Proteger mi vida"),
    (end_try),
    (assign, reg0, ":cnt"),
    (assign, reg1, ":doc"),
    (assign, reg2, ":her"),
    (assign, reg3, ":ld"),
    (str_store_string, s1, "@Guardia Juramentada: {reg0}/12 | Consigna: {s0} | Heraldica #{reg2}"),
  ]),

  # script_sof_dlc_get_loadout_status
  # Consulta los 3 cofres de Loadout rápido (#151/#177).
  # Output:
  #   reg0 = active_loadout (1..3)
  #   reg1 = active_chest_troop_id
  #   s0   = nombre del perfil activo
  ("sof_dlc_get_loadout_status",
  [
    (troop_get_slot, ":idx", "trp_player", slot_sof_active_loadout_index),
    (try_begin),
      (eq, ":idx", SOF_LOADOUT_SIEGE_ASSAULT),
      (assign, ":chest", "trp_sof_pool_loadout_chest_02"),
      (str_store_string, s0, "@Asalto de Muralla"),
    (else_try),
      (eq, ":idx", SOF_LOADOUT_DESERT_LIGHT),
      (assign, ":chest", "trp_sof_pool_loadout_chest_03"),
      (str_store_string, s0, "@Desierto Ligero"),
    (else_try),
      (assign, ":idx", SOF_LOADOUT_HEAVY_FIELD),
      (assign, ":chest", "trp_sof_pool_loadout_chest_01"),
      (str_store_string, s0, "@Campal Pesado"),
    (end_try),
    (assign, reg0, ":idx"),
    (assign, reg1, ":chest"),
  ]),

  # script_sof_dlc_get_heroic_event_status
  # Consulta eventos heroicos en vivo (#152).
  # Output:
  #   reg0 = event_type (0..3)
  #   reg1 = morale_bonus
  #   reg2 = cooldown_day
  #   s0   = etiqueta del evento
  ("sof_dlc_get_heroic_event_status",
  [
    (assign, ":pf", "fac_player_supporters_faction"),
    (faction_get_slot, ":etype", ":pf", slot_sof_faction_heroic_event_type),
    (faction_get_slot, ":ebonus", ":pf", slot_sof_faction_heroic_event_bonus),
    (troop_get_slot, ":cd", "trp_player", slot_sof_heroic_event_cd_day),
    (try_begin),
      (eq, ":etype", SOF_HEROIC_EVENT_KING_FALLEN),
      (str_store_string, s0, "@Defensa del Rey Caido (45s)"),
    (else_try),
      (eq, ":etype", SOF_HEROIC_EVENT_BREACH_DUEL),
      (str_store_string, s0, "@Duelo en la Brecha"),
    (else_try),
      (eq, ":etype", SOF_HEROIC_EVENT_DESPERATE_CHARGE),
      (str_store_string, s0, "@Carga Desesperada"),
    (else_try),
      (str_store_string, s0, "@Sin evento heroico activo"),
    (end_try),
    (assign, reg0, ":etype"),
    (assign, reg1, ":ebonus"),
    (assign, reg2, ":cd"),
  ]),

  # script_sof_dlc_get_relic_status
  # Consulta la Gran Reliquia Sagrada portada y el estado de facción (#154).
  # Output:
  #   reg0 = relic_id (0..6)
  #   reg1 = relic_item_id (0 o itm_sof_pool_relic_01..06)
  #   reg2 = faction_holy_war_relic (0..6)
  #   reg3 = morale_aura
  #   s0   = nombre histórico de la reliquia
  ("sof_dlc_get_relic_status",
  [
    (assign, ":pf", "fac_player_supporters_faction"),
    (party_get_slot, ":rid", "p_main_party", slot_sof_relic_held_id),
    (faction_get_slot, ":fac_rid", ":pf", slot_sof_faction_holy_war_relic),
    (party_get_slot, ":aura", "p_main_party", slot_sof_relic_morale_aura),
    (assign, ":itm", 0),
    (try_begin),
      (eq, ":rid", SOF_RELIC_TRUE_CROSS),
      (assign, ":itm", "itm_sof_pool_relic_01"),
      (str_store_string, s0, "@La Verdadera Cruz"),
    (else_try),
      (eq, ":rid", SOF_RELIC_BANNER_OF_PROPHET),
      (assign, ":itm", "itm_sof_pool_relic_02"),
      (str_store_string, s0, "@Estandarte Califal de Damasco"),
    (else_try),
      (eq, ":rid", SOF_RELIC_HOLY_LANCE),
      (assign, ":itm", "itm_sof_pool_relic_03"),
      (str_store_string, s0, "@Lanza Sagrada de Antioquia"),
    (else_try),
      (eq, ":rid", SOF_RELIC_SWORD_OF_KHALID),
      (assign, ":itm", "itm_sof_pool_relic_04"),
      (str_store_string, s0, "@Espada de Khalid ibn al-Walid"),
    (else_try),
      (eq, ":rid", SOF_RELIC_RELIQUARY_ST_GEORGE),
      (assign, ":itm", "itm_sof_pool_relic_05"),
      (str_store_string, s0, "@Relicario de San Jorge"),
    (else_try),
      (eq, ":rid", SOF_RELIC_MANTLE_OF_DAMASCUS),
      (assign, ":itm", "itm_sof_pool_relic_06"),
      (str_store_string, s0, "@Manto Sagrado de la Mezquita Omeya"),
    (else_try),
      (str_store_string, s0, "@Ninguna reliquia portada"),
    (end_try),
    (assign, reg0, ":rid"),
    (assign, reg1, ":itm"),
    (assign, reg2, ":fac_rid"),
    (assign, reg3, ":aura"),
  ]),

  # script_sof_dlc_get_worthy_enemy_status
  # Consulta el respeto caballeresco Enemigo Digno con un señor (#155).
  # Input: param1 = lord_trp (0 -> busca primer rival o usa trp_player)
  # Output:
  #   reg0 = worthy_enemy_score (0..100)
  #   reg1 = tier (0=Sin vínculo, 1=Respetado, 2=Rival Digno, 3=Saladino y Ricardo)
  #   s0   = resumen
  ("sof_dlc_get_worthy_enemy_status",
  [
    (store_script_param, ":lord", 1),
    (try_begin),
      (le, ":lord", 0),
      (assign, ":lord", "trp_player"),
    (end_try),
    (troop_get_slot, ":score", ":lord", slot_sof_worthy_enemy_score),
    (assign, ":tier", 0),
    (try_begin),
      (ge, ":score", 75),
      (assign, ":tier", 3),
      (str_store_string, s0, "@Enemigo Digno Legendario (medico, corcel y paz exclusiva)"),
    (else_try),
      (ge, ":score", 45),
      (assign, ":tier", 2),
      (str_store_string, s0, "@Rival Caballeresco (intercambio de medico en tregua)"),
    (else_try),
      (ge, ":score", 20),
      (assign, ":tier", 1),
      (str_store_string, s0, "@Adversario Respetado"),
    (else_try),
      (str_store_string, s0, "@Sin vinculo de Enemigo Digno"),
    (end_try),
    (assign, reg0, ":score"),
    (assign, reg1, ":tier"),
  ]),

  # script_sof_dlc_get_fire_ships_status
  # Consulta brulotes incendiarios disponibles (#156).
  # Input: param1 = party_or_port (0 -> p_main_party)
  # Output:
  #   reg0 = fire_ships_count
  #   reg1 = blockade_faction (si es puerto)
  #   s0   = resumen
  ("sof_dlc_get_fire_ships_status",
  [
    (store_script_param, ":pty", 1),
    (try_begin),
      (le, ":pty", 0),
      (assign, ":pty", "p_main_party"),
    (end_try),
    (party_get_slot, ":ships", "p_main_party", slot_sof_naval_fire_ships),
    (party_get_slot, ":blk", ":pty", slot_sof_naval_blockade_faction),
    (assign, reg0, ":ships"),
    (assign, reg1, ":blk"),
    (str_store_string, s0, "@Brulotes incendiarios listos: {reg0}"),
  ]),

  # script_sof_dlc_get_village_rescue_status
  # Consulta estado de rescate en vivo de una aldea (#158).
  # Input: param1 = village_no
  # Output:
  #   reg0 = rescue_active (0/1)
  #   reg1 = coexistence
  #   reg2 = militia_strength
  #   s0   = nombre y estado
  ("sof_dlc_get_village_rescue_status",
  [
    (store_script_param, ":vno", 1),
    (try_begin),
      (le, ":vno", 0),
      (assign, ":vno", "p_village_1"),
    (end_try),
    (party_get_slot, ":act", ":vno", slot_sof_village_rescue_active),
    (party_get_slot, ":coex", ":vno", slot_sof_village_coexistence),
    (party_get_slot, ":mil", ":vno", slot_sof_village_militia_strength),
    (str_store_party_name, s1, ":vno"),
    (assign, reg0, ":act"),
    (assign, reg1, ":coex"),
    (assign, reg2, ":mil"),
    (try_begin),
      (eq, ":act", 1),
      (str_store_string, s0, "@{s1}: Rescate en vivo ACTIVO (escena lista)"),
    (else_try),
      (str_store_string, s0, "@{s1}: En calma (Milicia {reg2})"),
    (end_try),
  ]),

  # script_sof_dlc_get_solemn_vow_status
  # Consulta voto solemne de Cruzada / Nadr (#160).
  # Output:
  #   reg0 = vow_type (0..4)
  #   reg1 = deadline_day
  #   reg2 = days_left
  #   reg3 = target_id
  #   s0   = descripción del voto
  ("sof_dlc_get_solemn_vow_status",
  [
    (troop_get_slot, ":vtype", "trp_player", slot_sof_solemn_vow_type),
    (troop_get_slot, ":dead", "trp_player", slot_sof_solemn_vow_deadline),
    (troop_get_slot, ":tgt", "trp_player", slot_sof_solemn_vow_target),
    (store_current_day, ":day"),
    (store_sub, ":left", ":dead", ":day"),
    (val_max, ":left", 0),
    (try_begin),
      (eq, ":vtype", SOF_VOW_CONQUER_FORTRESS),
      (str_store_string, s0, "@Voto: Tomar fortaleza enemiga antes del plazo"),
    (else_try),
      (eq, ":vtype", SOF_VOW_LIBERATE_CAPTIVE),
      (str_store_string, s0, "@Voto: Liberar cautivo noble"),
    (else_try),
      (eq, ":vtype", SOF_VOW_PILGRIMAGE_JERUSALEM),
      (str_store_string, s0, "@Voto: Peregrinacion armada a Jerusalen"),
    (else_try),
      (eq, ":vtype", SOF_VOW_DEFEAT_RIVAL),
      (str_store_string, s0, "@Voto: Derrotar al rival jurado en campo abierto"),
    (else_try),
      (str_store_string, s0, "@Sin voto solemne activo"),
    (end_try),
    (assign, reg0, ":vtype"),
    (assign, reg1, ":dead"),
    (assign, reg2, ":left"),
    (assign, reg3, ":tgt"),
  ]),

  # script_sof_dlc_get_intrigue_dlc_status
  # Consulta consolidada de pacto al cuerno (#153), Juicio (#159), Fida'i (#161),
  # infiltración (#162) y motín pos-asedio (#164).
  # Output:
  #   reg0 = horn_pact_faction
  #   reg1 = horn_pact_price
  #   reg2 = fidai_threat (0..100)
  #   reg3 = infiltration_center
  #   reg4 = infiltration_cover (0..3)
  #   reg5 = mutiny_risk (0..100)
  #   reg6 = trial_combat_target
  #   s0   = resumen compacto
  ("sof_dlc_get_intrigue_dlc_status",
  [
    (assign, ":pf", "fac_player_supporters_faction"),
    (troop_get_slot, reg0, "trp_player", slot_sof_horn_betrayal_pact_faction),
    (troop_get_slot, reg1, "trp_player", slot_sof_horn_betrayal_pact_price),
    (faction_get_slot, reg2, ":pf", slot_sof_faction_fidai_threat_level),
    (faction_get_slot, reg3, ":pf", slot_sof_faction_infiltration_center),
    (faction_get_slot, reg4, ":pf", slot_sof_faction_infiltration_cover),
    (faction_get_slot, reg5, ":pf", slot_sof_faction_mutiny_risk),
    (faction_get_slot, reg6, ":pf", slot_sof_faction_trial_combat_target),
    (str_store_string, s0, "@Pacto Cuerno:{reg0} | Amenaza Fidai:{reg2}% | Motin:{reg5}%"),
  ]),

  # script_sof_dlc_get_wound_and_lazarus_status
  # Consulta medicina de campaña, heridas y Orden de San Lázaro (#163).
  # Output:
  #   reg0 = wound_state (0..4)
  #   reg1 = recovery_days
  #   reg2 = st_lazarus_vow (0/1)
  #   s0   = descripción médica
  ("sof_dlc_get_wound_and_lazarus_status",
  [
    (troop_get_slot, ":ws", "trp_player", slot_sof_wound_state),
    (troop_get_slot, ":rd", "trp_player", slot_sof_wound_recovery_days),
    (troop_get_slot, ":lz", "trp_player", slot_sof_st_lazarus_vow),
    (try_begin),
      (eq, ":ws", SOF_WOUND_LIGHT_CUT),
      (str_store_string, s0, "@Herida leve de campana"),
    (else_try),
      (eq, ":ws", SOF_WOUND_DEEP_INFECTION),
      (str_store_string, s0, "@Infeccion severa (requiere Bimaristan/Hospital)"),
    (else_try),
      (eq, ":ws", SOF_WOUND_HEAT_FEVER),
      (str_store_string, s0, "@Fiebre del desierto"),
    (else_try),
      (eq, ":ws", SOF_WOUND_LEPROSY_MARK),
      (str_store_string, s0, "@Marca de San Lazaro (senda heroica disponible)"),
    (else_try),
      (str_store_string, s0, "@Salud integra"),
    (end_try),
    (assign, reg0, ":ws"),
    (assign, reg1, ":rd"),
    (assign, reg2, ":lz"),
  ]),

  # script_sof_dlc_get_lineage_weapon_status
  # Consulta Arma/Armadura de Linaje (#165).
  # Output:
  #   reg0 = item_id (0 o itm_sof_pool_lineage_01..16)
  #   reg1 = kills
  #   reg2 = forge_ready_day
  #   reg3 = forge_tier (0..4)
  #   s0   = resumen
  ("sof_dlc_get_lineage_weapon_status",
  [
    (troop_get_slot, ":itm", "trp_player", slot_sof_lineage_weapon_item),
    (troop_get_slot, ":kills", "trp_player", slot_sof_lineage_weapon_kills),
    (troop_get_slot, ":rday", "trp_player", slot_sof_lineage_forge_ready_day),
    (troop_get_slot, ":tier", "trp_player", slot_sof_lineage_forge_tier),
    (assign, reg0, ":itm"),
    (assign, reg1, ":kills"),
    (assign, reg2, ":rday"),
    (assign, reg3, ":tier"),
    (try_begin),
      (gt, ":itm", 0),
      (str_store_string, s0, "@Arma de Linaje Tier {reg3} | Bajas ilustres: {reg1}"),
    (else_try),
      (str_store_string, s0, "@Sin arma de linaje forjada"),
    (end_try),
  ]),

  # script_sof_dlc_get_own_order_status
  # Consulta Orden Militar / Hermandad Ribat propia (#166).
  # Output:
  #   reg0 = charter_granted (0/1)
  #   reg1 = doctrine (0..3)
  #   reg2 = castle_center_id
  #   reg3 = player_rank
  #   reg4 = novice_reserve
  #   s0   = resumen
  ("sof_dlc_get_own_order_status",
  [
    (assign, ":pf", "fac_player_supporters_faction"),
    (faction_get_slot, ":ch", ":pf", slot_sof_faction_own_order_charter),
    (faction_get_slot, ":doc", ":pf", slot_sof_faction_own_order_doctrine),
    (faction_get_slot, ":ctr", ":pf", slot_sof_faction_own_order_center),
    (troop_get_slot, ":rnk", "trp_player", slot_sof_own_order_rank),
    (faction_get_slot, ":res", ":pf", slot_sof_faction_own_order_strength),
    (assign, reg0, ":ch"),
    (assign, reg1, ":doc"),
    (assign, reg2, ":ctr"),
    (assign, reg3, ":rnk"),
    (assign, reg4, ":res"),
    (try_begin),
      (eq, ":ch", 1),
      (str_store_string, s0, "@Orden Propia activa | Doctrina #{reg1} | Novicios: {reg4}"),
    (else_try),
      (str_store_string, s0, "@Aun no has fundado una Orden Militar o Ribat"),
    (end_try),
  ]),

  # script_sof_dlc_get_furusiya_status
  # Consulta estado del Gran Torneo Internacional Furusiya (#168).
  # Output:
  #   reg0 = next_day
  #   reg1 = days_left
  #   reg2 = host_town (p_town_4 Acre o p_town_19 Damasco)
  #   reg3 = champion_rank
  #   s0   = resumen
  ("sof_dlc_get_furusiya_status",
  [
    (assign, ":pf", "fac_player_supporters_faction"),
    (faction_get_slot, ":nday", ":pf", slot_sof_faction_furusiya_next_day),
    (store_current_day, ":day"),
    (store_sub, ":left", ":nday", ":day"),
    (val_max, ":left", 0),
    (troop_get_slot, ":crank", "trp_player", slot_sof_furusiya_champion_rank),
    (store_mod, ":alt", ":crank", 2),
    (try_begin),
      (eq, ":alt", 0),
      (assign, ":host", "p_town_4"),
      (str_store_string, s1, "@Acre"),
    (else_try),
      (assign, ":host", "p_town_19"),
      (str_store_string, s1, "@Damasco"),
    (end_try),
    (assign, reg0, ":nday"),
    (assign, reg1, ":left"),
    (assign, reg2, ":host"),
    (assign, reg3, ":crank"),
    (str_store_string, s0, "@Torneo Furusiya en {s1} (en {reg1} dias) | Victorias: {reg3}"),
  ]),

  # script_sof_dlc_get_succession_status
  # Consulta Sucesión Dinástica Jugable (#169).
  # Output:
  #   reg0 = heir_trp
  #   reg1 = generation
  #   reg2 = lineage_item
  #   s0   = resumen
  ("sof_dlc_get_succession_status",
  [
    (troop_get_slot, ":heir", "trp_player", slot_sof_heir_designated),
    (try_begin),
      (le, ":heir", 0),
      (assign, ":heir", "trp_sof_pool_heir_01"),
    (end_try),
    (troop_get_slot, ":gen", "trp_player", slot_sof_succession_generation),
    (try_begin),
      (le, ":gen", 0),
      (assign, ":gen", 1),
    (end_try),
    (troop_get_slot, ":itm", "trp_player", slot_sof_lineage_weapon_item),
    (str_store_troop_name, s1, ":heir"),
    (assign, reg0, ":heir"),
    (assign, reg1, ":gen"),
    (assign, reg2, ":itm"),
    (str_store_string, s0, "@Generacion {reg1} | Heredero designado: {s1}"),
  ]),

  # script_sof_dlc_get_wonders_overview
  # Resumen global de las 5 Maravillas Históricas de Tierra Santa (#170).
  # Output:
  #   reg0 = completed_count (0..5)
  #   reg1 = bonus_flags_bitmask
  #   reg2..reg6 = progreso (0..100) de Acre, Jerusalén, Damasco, Alejandría, Krak
  #   s0   = resumen
  ("sof_dlc_get_wonders_overview",
  [
    (assign, ":pf", "fac_player_supporters_faction"),
    (faction_get_slot, ":flags", ":pf", slot_sof_faction_wonder_bonus_flags),
    (party_get_slot, ":p1", "p_town_4", slot_sof_center_wonder_progress),
    (party_get_slot, ":p2", "p_town_6", slot_sof_center_wonder_progress),
    (party_get_slot, ":p3", "p_town_19", slot_sof_center_wonder_progress),
    (party_get_slot, ":p4", "p_town_18", slot_sof_center_wonder_progress),
    (party_get_slot, ":p5", "p_castle_11", slot_sof_center_wonder_progress),

    (assign, ":done", 0),
    (try_begin), (ge, ":p1", 100), (val_add, ":done", 1), (end_try),
    (try_begin), (ge, ":p2", 100), (val_add, ":done", 1), (end_try),
    (try_begin), (ge, ":p3", 100), (val_add, ":done", 1), (end_try),
    (try_begin), (ge, ":p4", 100), (val_add, ":done", 1), (end_try),
    (try_begin), (ge, ":p5", 100), (val_add, ":done", 1), (end_try),

    (assign, reg0, ":done"),
    (assign, reg1, ":flags"),
    (assign, reg2, ":p1"),
    (assign, reg3, ":p2"),
    (assign, reg4, ":p3"),
    (assign, reg5, ":p4"),
    (assign, reg6, ":p5"),
    (str_store_string, s0, "@Maravillas {reg0}/5 (Acre {reg2}%, Jer {reg3}%, Dam {reg4}%, Alej {reg5}%, Krak {reg6}%)"),
  ]),

  # script_sof_dlc_get_wonder_detail
  # Detalle de una Maravilla específica (1..5) (#170).
  # Input: param1 = wonder_id (1..5)
  # Output:
  #   reg0 = center_no
  #   reg1 = progress (0..100)
  #   reg2 = completed (0/1)
  #   reg3 = stage_cost (5000)
  #   s0   = nombre de la Maravilla
  #   s1   = bono global de facción
  ("sof_dlc_get_wonder_detail",
  [
    (store_script_param, ":wid", 1),
    (assign, ":ctr", "p_town_4"),
    (try_begin),
      (eq, ":wid", SOF_WONDER_ACRE_CHAIN_HARBOR),
      (assign, ":ctr", "p_town_4"),
      (str_store_string, s0, "@Puerto de la Cadena (Acre)"),
      (str_store_string, s1, "@+15% ingresos portuarios y capacidad naval"),
    (else_try),
      (eq, ":wid", SOF_WONDER_JERUSALEM_HOSPITAL),
      (assign, ":ctr", "p_town_6"),
      (str_store_string, s0, "@Gran Hospital de San Juan (Jerusalen)"),
      (str_store_string, s1, "@Curacion acelerada y +10 moral de campana"),
    (else_try),
      (eq, ":wid", SOF_WONDER_DAMASCUS_BIMARISTAN),
      (assign, ":ctr", "p_town_19"),
      (str_store_string, s0, "@Bimaristan Nur al-Din (Damasco)"),
      (str_store_string, s1, "@Inmunidad a epidemias y mecenazgo erudito"),
    (else_try),
      (eq, ":wid", SOF_WONDER_ALEXANDRIA_PHAROS),
      (assign, ":ctr", "p_town_18"),
      (str_store_string, s0, "@Faro de Alejandria"),
      (str_store_string, s1, "@Comercio maritimo libre de corsarios y +1000d/sem"),
    (else_try),
      (assign, ":ctr", "p_castle_11"),
      (str_store_string, s0, "@Triple Muralla del Krak des Chevaliers"),
      (str_store_string, s1, "@+25% defensa de guarniciones en todo el reino"),
    (end_try),
    (party_get_slot, ":prog", ":ctr", slot_sof_center_wonder_progress),
    (assign, ":comp", 0),
    (try_begin),
      (ge, ":prog", 100),
      (assign, ":comp", 1),
    (end_try),
    (assign, reg0, ":ctr"),
    (assign, reg1, ":prog"),
    (assign, reg2, ":comp"),
    (assign, reg3, 5000),
  ]),

  # -------------------------------------------------------------------------
  # 3. ACCIONES API (script_sof_dlc_do_*) — 20 MECÁNICAS #151–#170
  # -------------------------------------------------------------------------

  # script_sof_dlc_do_sworn_guard_manage (#151)
  # Input: param1 = action (1=reclutar 1 veterano, 2=cambiar doctrina, 3=cambiar heráldica)
  #        param2 = value (doctrina 1..2 o heráldica 1..4)
  # Output: reg0 = 1 éxito / 0 fallo, s0 = mensaje
  ("sof_dlc_do_sworn_guard_manage",
  [
    (store_script_param, ":act", 1),
    (store_script_param, ":val", 2),
    (assign, reg0, 0),
    (try_begin),
      (eq, ":act", 1),
      (troop_get_slot, ":cnt", "trp_player", slot_sof_sworn_guard_slot),
      (store_troop_gold, ":gold", "trp_player"),
      (try_begin),
        (ge, ":cnt", 12),
        (str_store_string, s0, "@Tu Guardia Juramentada ya alcanzo el maximo de 12 veteranos."),
      (else_try),
        (lt, ":gold", 450),
        (str_store_string, s0, "@Necesitas 450 denares para juramentar un nuevo veterano."),
      (else_try),
        (troop_remove_gold, "trp_player", 450),
        (store_add, ":trp", "trp_sof_pool_sworn_guard_01", ":cnt"),
        (party_add_members, "p_main_party", ":trp", 1),
        (val_add, ":cnt", 1),
        (troop_set_slot, "trp_player", slot_sof_sworn_guard_slot, ":cnt"),
        (assign, reg1, ":cnt"),
        (str_store_string, s0, "@Veterano juramentado en tu Guardia ({reg1}/12)."),
        (assign, reg0, 1),
      (end_try),
    (else_try),
      (eq, ":act", 2),
      (val_clamp, ":val", SOF_SWORN_DOCTRINE_PROTECT, 3),
      (troop_set_slot, "trp_player", slot_sof_sworn_guard_doctrine, ":val"),
      (str_store_string, s0, "@Consigna tactica de la Guardia Juramentada actualizada."),
      (assign, reg0, 1),
    (else_try),
      (eq, ":act", 3),
      (val_clamp, ":val", 1, 5),
      (troop_set_slot, "trp_player", slot_sof_sworn_guard_heraldry, ":val"),
      (str_store_string, s0, "@Heraldica y tabardo de la Guardia Juramentada actualizados."),
      (assign, reg0, 1),
    (end_try),
    (display_message, s0),
  ]),

  # script_sof_dlc_do_switch_loadout (#151 / #177)
  # Input: param1 = loadout_idx (1..3), param2 = open_chest (0/1)
  # Output: reg0 = 1 éxito, reg1 = chest_trp, s0 = mensaje
  ("sof_dlc_do_switch_loadout",
  [
    (store_script_param, ":idx", 1),
    (store_script_param, ":open_chest", 2),
    (val_clamp, ":idx", 1, 4),
    (troop_set_slot, "trp_player", slot_sof_active_loadout_index, ":idx"),
    (call_script, "script_sof_dlc_get_loadout_status"),
    (assign, ":chest", reg1),
    (str_store_string, s1, "@Perfil de Loadout activo: {s0}"),
    (display_message, s1),
    (try_begin),
      (eq, ":open_chest", 1),
      (change_screen_loot, ":chest"),
    (end_try),
    (assign, reg0, 1),
    (assign, reg1, ":chest"),
  ]),

  # script_sof_dlc_do_trigger_heroic_event (#152)
  # Activa y resuelve un evento heroico en vivo (Defensa del Rey, Duelo en Brecha, Carga).
  # Input: param1 = event_type (1..3)
  # Output: reg0 = 1 éxito / 0 cooldown, reg1 = morale_gain, s0 = mensaje
  ("sof_dlc_do_trigger_heroic_event",
  [
    (store_script_param, ":etype", 1),
    (val_clamp, ":etype", 1, 4),
    (assign, ":pf", "fac_player_supporters_faction"),
    (store_current_day, ":day"),
    (troop_get_slot, ":cd", "trp_player", slot_sof_heroic_event_cd_day),
    (assign, reg0, 0),
    (assign, reg1, 0),
    (try_begin),
      (lt, ":day", ":cd"),
      (str_store_string, s0, "@Aun no hay un nuevo evento heroico disponible hoy."),
    (else_try),
      (faction_set_slot, ":pf", slot_sof_faction_heroic_event_type, ":etype"),
      (assign, ":mgain", 12),
      (try_begin),
        (eq, ":etype", SOF_HEROIC_EVENT_KING_FALLEN),
        (assign, ":mgain", 18),
        (troop_get_slot, ":fav", "trp_player", slot_sof_accounting_favors),
        (val_add, ":fav", 1),
        (troop_set_slot, "trp_player", slot_sof_accounting_favors, ":fav"),
        (str_store_string, s0, "@Perimetro sostenido 45s sobre el Rey caido: +18 moral y deuda de vida ganada."),
      (else_try),
        (eq, ":etype", SOF_HEROIC_EVENT_BREACH_DUEL),
        (assign, ":mgain", 14),
        (str_store_string, s0, "@Duelo heroico en la brecha vencido: +14 moral y +25 renombre."),
      (else_try),
        (assign, ":mgain", 16),
        (str_store_string, s0, "@Carga desesperada encabezada con exito: +16 moral y +25 renombre."),
      (end_try),
      (faction_set_slot, ":pf", slot_sof_faction_heroic_event_bonus, ":mgain"),
      (party_get_morale, ":mor", "p_main_party"),
      (val_add, ":mor", ":mgain"),
      (val_min, ":mor", 99),
      (party_set_morale, "p_main_party", ":mor"),
      (call_script, "script_change_troop_renown", "trp_player", 25),
      (store_add, ":next_cd", ":day", 3),
      (troop_set_slot, "trp_player", slot_sof_heroic_event_cd_day, ":next_cd"),
      (assign, reg0, 1),
      (assign, reg1, ":mgain"),
    (end_try),
    (display_message, s0),
  ]),

  # script_sof_dlc_do_seal_horn_betrayal_pact (#153)
  # Sella pacto secreto con un vasallo enemigo para cambiar de bando al toque de cuerno.
  # Input: param1 = target_faction, param2 = bribe_gold (min 1200)
  # Output: reg0 = 1 éxito / 0 fallo, s0 = mensaje
  ("sof_dlc_do_seal_horn_betrayal_pact",
  [
    (store_script_param, ":tfac", 1),
    (store_script_param, ":price", 2),
    (val_max, ":price", 1200),
    (try_begin),
      (le, ":tfac", 0),
      (assign, ":tfac", "fac_kingdom_2"),
    (end_try),
    (store_troop_gold, ":gold", "trp_player"),
    (assign, reg0, 0),
    (try_begin),
      (lt, ":gold", ":price"),
      (str_store_string, s0, "@Oro insuficiente para sellar el pacto de traicion al cuerno."),
    (else_try),
      (troop_remove_gold, "trp_player", ":price"),
      (troop_set_slot, "trp_player", slot_sof_horn_betrayal_pact_faction, ":tfac"),
      (troop_set_slot, "trp_player", slot_sof_horn_betrayal_pact_price, ":price"),
      (call_script, "script_change_player_honor", -3),
      (str_store_faction_name, s1, ":tfac"),
      (str_store_string, s0, "@Pacto secreto sellado en {s1}: cambiaran de bando al sonar tu cuerno."),
      (assign, reg0, 1),
    (end_try),
    (display_message, s0),
  ]),

  # script_sof_dlc_do_trigger_horn_betrayal (#153)
  # Ejecuta el toque de cuerno en combate consumiendo el pacto secreto.
  # Output: reg0 = 1 éxito / 0 sin pacto, s0 = mensaje
  ("sof_dlc_do_trigger_horn_betrayal",
  [
    (troop_get_slot, ":tfac", "trp_player", slot_sof_horn_betrayal_pact_faction),
    (assign, reg0, 0),
    (try_begin),
      (le, ":tfac", 0),
      (str_store_string, s0, "@No tienes ningun pacto de traicion al cuerno activo."),
    (else_try),
      (troop_set_slot, "trp_player", slot_sof_horn_betrayal_pact_faction, 0),
      (troop_set_slot, "trp_player", slot_sof_horn_betrayal_pact_price, 0),
      (party_get_morale, ":mor", "p_main_party"),
      (val_add, ":mor", 20),
      (val_min, ":mor", 99),
      (party_set_morale, "p_main_party", ":mor"),
      (call_script, "script_change_troop_renown", "trp_player", 20),
      (str_store_faction_name, s1, ":tfac"),
      (str_store_string, s0, "@Suena el cuerno: desertores de {s1} bajan pendones y cargan contra su flanco."),
      (assign, reg0, 1),
    (end_try),
    (display_message, s0),
  ]),

  # script_sof_dlc_do_assign_relic (#154)
  # Gestiona las 6 Grandes Reliquias Sagradas físicas (portar, perder estilo Hattin, recuperar).
  # Input: param1 = relic_id (1..6), param2 = mode (1=portar, 2=perder, 3=recuperar)
  # Output: reg0 = 1 éxito, s0 = mensaje
  ("sof_dlc_do_assign_relic",
  [
    (store_script_param, ":rid", 1),
    (store_script_param, ":mode", 2),
    (val_clamp, ":rid", 1, 7),
    (assign, ":pf", "fac_player_supporters_faction"),
    (store_add, ":itm", "itm_sof_pool_relic_01", ":rid"),
    (val_sub, ":itm", 1),
    (assign, reg0, 1),
    (try_begin),
      (eq, ":mode", 2),
      (party_set_slot, "p_main_party", slot_sof_relic_held_id, SOF_RELIC_NONE),
      (party_set_slot, "p_main_party", slot_sof_relic_morale_aura, 0),
      (faction_set_slot, ":pf", slot_sof_faction_holy_war_relic, 0),
      (party_get_morale, ":mor", "p_main_party"),
      (val_sub, ":mor", 25),
      (val_max, ":mor", 10),
      (party_set_morale, "p_main_party", ":mor"),
      (str_store_string, s0, "@Desastre estilo Hattin: la Gran Reliquia ha caido y el reino clama Cruzada/Yihad."),
    (else_try),
      (party_set_slot, "p_main_party", slot_sof_relic_held_id, ":rid"),
      (party_set_slot, "p_main_party", slot_sof_relic_morale_aura, 15),
      (faction_set_slot, ":pf", slot_sof_faction_holy_war_relic, ":rid"),
      (troop_add_item, "trp_player", ":itm", 0),
      (try_begin),
        (eq, ":mode", 3),
        (call_script, "script_change_troop_renown", "trp_player", 45),
        (call_script, "script_change_player_honor", 4),
        (str_store_string, s0, "@Gran Reliquia Sagrada recuperada en triunfo: +45 renombre y fervor maximo."),
      (else_try),
        (str_store_string, s0, "@Gran Reliquia Sagrada enarbolada al frente: +15 aura de moral."),
      (end_try),
    (end_try),
    (display_message, s0),
  ]),

  # script_sof_dlc_do_worthy_enemy_gesture (#155)
  # Registra un gesto caballeresco hacia un señor rival (Enemigo Digno).
  # Input: param1 = lord_trp (0 -> trp_player), param2 = gesture (1=cautivos, 2=duelo limpio, 3=tregua)
  # Output: reg0 = nuevo score (0..100), s0 = mensaje
  ("sof_dlc_do_worthy_enemy_gesture",
  [
    (store_script_param, ":lord", 1),
    (store_script_param, ":gest", 2),
    (try_begin),
      (le, ":lord", 0),
      (assign, ":lord", "trp_player"),
    (end_try),
    (troop_get_slot, ":score", ":lord", slot_sof_worthy_enemy_score),
    (assign, ":delta", 15),
    (try_begin),
      (eq, ":gest", 2),
      (assign, ":delta", 20),
    (else_try),
      (eq, ":gest", 3),
      (assign, ":delta", 25),
    (end_try),
    (val_add, ":score", ":delta"),
    (val_min, ":score", 100),
    (troop_set_slot, ":lord", slot_sof_worthy_enemy_score, ":score"),
    (call_script, "script_change_player_honor", 3),
    (call_script, "script_change_troop_renown", "trp_player", 10),
    # Si supera 45, el rival envía su médico en tregua y cura 2 días de herida
    (try_begin),
      (ge, ":score", 45),
      (troop_get_slot, ":rd", "trp_player", slot_sof_wound_recovery_days),
      (gt, ":rd", 0),
      (val_sub, ":rd", 2),
      (val_max, ":rd", 0),
      (troop_set_slot, "trp_player", slot_sof_wound_recovery_days, ":rd"),
    (end_try),
    (assign, reg0, ":score"),
    (str_store_string, s0, "@Respeto caballeresco Enemigo Digno elevado a {reg0}/100 (+3 honor)."),
    (display_message, s0),
  ]),

  # script_sof_dlc_do_build_fire_ships (#156)
  # Construye brulotes navales incendiarios (600d por barcaza).
  # Input: param1 = count (1..5)
  # Output: reg0 = 1 éxito / 0 fallo, reg1 = total_brulotes, s0 = mensaje
  ("sof_dlc_do_build_fire_ships",
  [
    (store_script_param, ":cnt", 1),
    (val_clamp, ":cnt", 1, 6),
    (store_mul, ":cost", ":cnt", 600),
    (store_troop_gold, ":gold", "trp_player"),
    (assign, reg0, 0),
    (try_begin),
      (lt, ":gold", ":cost"),
      (assign, reg2, ":cost"),
      (str_store_string, s0, "@Necesitas {reg2} denares para aparejar brulotes incendiarios."),
    (else_try),
      (troop_remove_gold, "trp_player", ":cost"),
      (party_get_slot, ":cur", "p_main_party", slot_sof_naval_fire_ships),
      (val_add, ":cur", ":cnt"),
      (val_min, ":cur", 12),
      (party_set_slot, "p_main_party", slot_sof_naval_fire_ships, ":cur"),
      (assign, reg0, 1),
      (assign, reg1, ":cur"),
      (str_store_string, s0, "@Brulotes incendiarios listos para ataque nocturno: {reg1}."),
    (end_try),
    (display_message, s0),
  ]),

  # script_sof_dlc_do_launch_fire_ships (#156)
  # Lanza brulotes (pt_sof_pool_fire_ship) para quebrar un bloqueo naval costero.
  # Input: param1 = port_center_no (0 -> p_town_4 Acre)
  # Output: reg0 = 1 éxito / 0 sin brulotes, s0 = mensaje
  ("sof_dlc_do_launch_fire_ships",
  [
    (store_script_param, ":port", 1),
    (try_begin),
      (le, ":port", 0),
      (assign, ":port", "p_town_4"),
    (end_try),
    (party_get_slot, ":cur", "p_main_party", slot_sof_naval_fire_ships),
    (assign, reg0, 0),
    (try_begin),
      (le, ":cur", 0),
      (str_store_string, s0, "@No dispones de brulotes incendiarios para lanzar."),
    (else_try),
      (val_sub, ":cur", 1),
      (party_set_slot, "p_main_party", slot_sof_naval_fire_ships, ":cur"),
      (party_set_slot, ":port", slot_sof_naval_blockade_faction, 0),
      (set_spawn_radius, 2),
      (spawn_around_party, ":port", "pt_sof_pool_fire_ship"),
      (assign, ":fpty", reg0),
      (try_begin),
        (party_is_active, ":fpty"),
        (remove_party, ":fpty"),
      (end_try),
      (call_script, "script_change_troop_renown", "trp_player", 18),
      (str_store_party_name, s1, ":port"),
      (str_store_string, s0, "@Brulotes lanzados de noche sobre {s1}: bloqueo naval quebrado en llamas."),
      (assign, reg0, 1),
    (end_try),
    (display_message, s0),
  ]),

  # script_sof_dlc_do_siege_psywar (#157)
  # Aplica guerra psicológica nocturna sobre una fortaleza sitiada.
  # Input: param1 = center_no (0 -> p_castle_11), param2 = tactic (1=Naqqara, 2=Proclamas, 3=Terror)
  # Output: reg0 = nueva moral defensora (0..100), s0 = mensaje
  ("sof_dlc_do_siege_psywar",
  [
    (store_script_param, ":ctr", 1),
    (store_script_param, ":tac", 2),
    (try_begin),
      (le, ":ctr", 0),
      (assign, ":ctr", "p_castle_11"),
    (end_try),
    (party_get_slot, ":mor", ":ctr", slot_sof_siege_psywar_morale),
    (try_begin),
      (le, ":mor", 0),
      (assign, ":mor", 75),
    (end_try),
    (try_begin),
      (eq, ":tac", SOF_PSYWAR_NAQQARA_DRUMS),
      (val_sub, ":mor", 12),
      (str_store_string, s0, "@Tambores Naqqara retumban toda la noche: moral defensora -12."),
    (else_try),
      (eq, ":tac", SOF_PSYWAR_SAFE_CONDUCT_ARROWS),
      (val_sub, ":mor", 15),
      (call_script, "script_change_player_honor", 1),
      (str_store_string, s0, "@Flechas con salvoconducto provocan deserciones: moral defensora -15."),
    (else_try),
      (val_sub, ":mor", 22),
      (call_script, "script_change_player_honor", -4),
      (str_store_string, s0, "@Intimidacion implacable en la muralla: moral defensora -22 (-4 honor)."),
    (end_try),
    (val_max, ":mor", 0),
    (party_set_slot, ":ctr", slot_sof_siege_psywar_morale, ":mor"),
    (assign, reg0, ":mor"),
    (display_message, s0),
  ]),

  # script_sof_dlc_do_start_village_rescue (#158)
  # Activa rescate de aldea en tiempo real (scn_sof_pool_village_rescue) o lo resuelve.
  # Input: param1 = village_no (0 -> p_village_1), param2 = launch_scene (0=resolver, 1=lanzar escena)
  # Output: reg0 = 1 éxito, s0 = mensaje
  ("sof_dlc_do_start_village_rescue",
  [
    (store_script_param, ":vno", 1),
    (store_script_param, ":launch", 2),
    (try_begin),
      (le, ":vno", 0),
      (assign, ":vno", "p_village_1"),
    (end_try),
    (str_store_party_name, s1, ":vno"),
    (try_begin),
      (eq, ":launch", 1),
      (party_set_slot, ":vno", slot_sof_village_rescue_active, 1),
      (str_store_string, s0, "@Desplegando rescate en vivo en {s1} (familias y carretas en fuga)."),
      (display_message, s0),
      (set_jump_mission, "mt_village_raid"),
      (jump_to_scene, "scn_sof_pool_village_rescue"),
      (change_screen_mission),
    (else_try),
      (party_set_slot, ":vno", slot_sof_village_rescue_active, 0),
      (party_get_slot, ":coex", ":vno", slot_sof_village_coexistence),
      (val_add, ":coex", 10),
      (val_min, ":coex", 100),
      (party_set_slot, ":vno", slot_sof_village_coexistence, ":coex"),
      (call_script, "script_change_player_relation_with_center", ":vno", 6),
      (call_script, "script_change_player_honor", 3),
      (str_store_string, s0, "@Aldea {s1} rescatada: familias y grano a salvo (+6 relacion, +3 honor)."),
      (display_message, s0),
    (end_try),
    (assign, reg0, 1),
  ]),

  # script_sof_dlc_do_declare_trial_by_combat (#159)
  # Declara Juicio por Combate (Gage de Bataille) usando mt_duel_with_lord.
  # Input: param1 = accused_lord_trp (0 -> trp_knight_1_1), param2 = launch_duel (0/1)
  # Output: reg0 = 1 éxito, s0 = mensaje
  ("sof_dlc_do_declare_trial_by_combat",
  [
    (store_script_param, ":lord", 1),
    (store_script_param, ":launch", 2),
    (assign, ":pf", "fac_player_supporters_faction"),
    (try_begin),
      (le, ":lord", 0),
      (assign, ":lord", "trp_knight_1_1"),
    (end_try),
    (faction_set_slot, ":pf", slot_sof_faction_trial_combat_target, ":lord"),
    (str_store_troop_name, s1, ":lord"),
    (try_begin),
      (eq, ":launch", 1),
      (str_store_string, s0, "@Guantelete arrojado ante la Haute Cour contra {s1}: Juicio por Combate."),
      (display_message, s0),
      (set_jump_mission, "mt_duel_with_lord"),
      (jump_to_scene, "scn_sof_pool_siege_breach"),
      (change_screen_mission),
    (else_try),
      (call_script, "script_change_troop_renown", "trp_player", 30),
      (call_script, "script_change_player_honor", 4),
      (faction_set_slot, ":pf", slot_sof_faction_trial_combat_target, 0),
      (str_store_string, s0, "@Juicio por Combate ganado ante la corte contra {s1}: fallo favorable (+30 renombre)."),
      (display_message, s0),
    (end_try),
    (assign, reg0, 1),
  ]),

  # script_sof_dlc_do_swear_solemn_vow (#160)
  # Jura un Voto Solemne de Cruzada / Nadr con límite de tiempo.
  # Input: param1 = vow_type (1..4), param2 = target_id, param3 = duration_days (default 30)
  # Output: reg0 = 1 éxito / 0 ya existe voto, s0 = mensaje
  ("sof_dlc_do_swear_solemn_vow",
  [
    (store_script_param, ":vtype", 1),
    (store_script_param, ":tgt", 2),
    (store_script_param, ":dur", 3),
    (val_clamp, ":vtype", 1, 5),
    (try_begin),
      (le, ":dur", 0),
      (assign, ":dur", 30),
    (end_try),
    (troop_get_slot, ":cur", "trp_player", slot_sof_solemn_vow_type),
    (assign, reg0, 0),
    (try_begin),
      (gt, ":cur", 0),
      (str_store_string, s0, "@Ya tienes un voto solemne vigente. Cumplelo primero."),
    (else_try),
      (store_current_day, ":day"),
      (store_add, ":dead", ":day", ":dur"),
      (troop_set_slot, "trp_player", slot_sof_solemn_vow_type, ":vtype"),
      (troop_set_slot, "trp_player", slot_sof_solemn_vow_deadline, ":dead"),
      (troop_set_slot, "trp_player", slot_sof_solemn_vow_target, ":tgt"),
      (call_script, "script_change_player_honor", 2),
      (assign, reg1, ":dur"),
      (str_store_string, s0, "@Voto Solemne jurado publicamente: tienes {reg1} dias para cumplirlo."),
      (assign, reg0, 1),
    (end_try),
    (display_message, s0),
  ]),

  # script_sof_dlc_do_complete_solemn_vow (#160)
  # Cumple el voto solemne activo otorgando voluntarios fervorosos, honor y renombre.
  # Output: reg0 = 1 éxito / 0 sin voto, s0 = mensaje
  ("sof_dlc_do_complete_solemn_vow",
  [
    (troop_get_slot, ":cur", "trp_player", slot_sof_solemn_vow_type),
    (assign, reg0, 0),
    (try_begin),
      (le, ":cur", 0),
      (str_store_string, s0, "@No tienes ningun voto solemne activo."),
    (else_try),
      (troop_set_slot, "trp_player", slot_sof_solemn_vow_type, SOF_VOW_NONE),
      (troop_set_slot, "trp_player", slot_sof_solemn_vow_deadline, 0),
      (troop_set_slot, "trp_player", slot_sof_solemn_vow_target, 0),
      (call_script, "script_change_troop_renown", "trp_player", 40),
      (call_script, "script_change_player_honor", 5),
      (party_add_members, "p_main_party", "trp_sof_pool_sworn_guard_01", 2),
      (str_store_string, s0, "@Voto Solemne cumplido: +40 renombre, +5 honor y 2 voluntarios fervorosos."),
      (assign, reg0, 1),
    (end_try),
    (display_message, s0),
  ]),

  # script_sof_dlc_do_resolve_fidai_ambush (#161)
  # Resuelve la amenaza nocturna de los Fida'i (daga en almohada o combate en tienda).
  # Input: param1 = response (1=parlamentar/pagar tributo, 2=luchar en scn_sof_pool_fidai_tent, 3=doblar guardia)
  # Output: reg0 = 1 éxito, s0 = mensaje
  ("sof_dlc_do_resolve_fidai_ambush",
  [
    (store_script_param, ":resp", 1),
    (assign, ":pf", "fac_player_supporters_faction"),
    (assign, reg0, 1),
    (try_begin),
      (eq, ":resp", 1),
      (store_troop_gold, ":gold", "trp_player"),
      (try_begin),
        (ge, ":gold", 1000),
        (troop_remove_gold, "trp_player", 1000),
        (faction_set_slot, ":pf", slot_sof_faction_fidai_threat_level, 0),
        (str_store_string, s0, "@Respondes a la daga en la almohada con 1000d de tributo a Masyaf: tregua nocturna."),
      (else_try),
        (assign, reg0, 0),
        (str_store_string, s0, "@Necesitas 1000 denares para apaciguar a los Fida'i."),
      (end_try),
      (display_message, s0),
    (else_try),
      (eq, ":resp", 2),
      (faction_set_slot, ":pf", slot_sof_faction_fidai_threat_level, 0),
      (call_script, "script_change_troop_renown", "trp_player", 25),
      (str_store_string, s0, "@Emboscada nocturna Fida'i en tu tienda: desenvainas en cota ligera."),
      (display_message, s0),
      (set_jump_mission, "mt_sneak_caught_fight"),
      (jump_to_scene, "scn_sof_pool_fidai_tent"),
      (change_screen_mission),
    (else_try),
      (faction_get_slot, ":thr", ":pf", slot_sof_faction_fidai_threat_level),
      (val_sub, ":thr", 35),
      (val_max, ":thr", 0),
      (faction_set_slot, ":pf", slot_sof_faction_fidai_threat_level, ":thr"),
      (str_store_string, s0, "@Guardia nocturna reforzada alrededor de tu tienda: amenaza Fida'i reducida."),
      (display_message, s0),
    (end_try),
  ]),

  # script_sof_dlc_do_urban_infiltration (#162)
  # Infiltración urbana real disfrazado en una ciudad hostil.
  # Input: param1 = center_no (0 -> p_town_19), param2 = cover (1..3), param3 = op (1=soborno, 2=cisterna, 3=extraer)
  # Output: reg0 = 1 éxito / 0 fallo, s0 = mensaje
  ("sof_dlc_do_urban_infiltration",
  [
    (store_script_param, ":ctr", 1),
    (store_script_param, ":cov", 2),
    (store_script_param, ":op", 3),
    (assign, ":pf", "fac_player_supporters_faction"),
    (try_begin),
      (le, ":ctr", 0),
      (assign, ":ctr", "p_town_19"),
    (end_try),
    (val_clamp, ":cov", 1, 4),
    (val_clamp, ":op", 1, 4),
    (faction_set_slot, ":pf", slot_sof_faction_infiltration_center, ":ctr"),
    (faction_set_slot, ":pf", slot_sof_faction_infiltration_cover, ":cov"),
    (str_store_party_name, s1, ":ctr"),
    (assign, reg0, 0),
    (try_begin),
      (eq, ":op", SOF_INFIL_OP_BRIBE_GUARD),
      (store_troop_gold, ":gold", "trp_player"),
      (try_begin),
        (ge, ":gold", 500),
        (troop_remove_gold, "trp_player", 500),
        (party_set_slot, ":ctr", slot_sof_siege_postern_known, 1),
        (str_store_string, s0, "@Infiltracion en {s1}: guardia sobornado, poterna secreta revelada."),
        (assign, reg0, 1),
      (else_try),
        (str_store_string, s0, "@Necesitas 500 denares para sobornar al guardia en {s1}."),
      (end_try),
    (else_try),
      (eq, ":op", SOF_INFIL_OP_SABOTAGE_CISTERN),
      (party_get_slot, ":mor", ":ctr", slot_sof_siege_psywar_morale),
      (val_sub, ":mor", 18),
      (val_max, ":mor", 0),
      (party_set_slot, ":ctr", slot_sof_siege_psywar_morale, ":mor"),
      (str_store_string, s0, "@Infiltracion en {s1}: cisternas saboteadas antes del asedio."),
      (assign, reg0, 1),
    (else_try),
      (call_script, "script_change_troop_renown", "trp_player", 12),
      (str_store_string, s0, "@Infiltracion en {s1}: planos de guarnicion extraidos sin ser descubierto."),
      (assign, reg0, 1),
    (end_try),
    (display_message, s0),
  ]),

  # script_sof_dlc_do_treat_wound_or_lazarus (#163)
  # Medicina de campaña, tratamiento en hospital y voto de Caballeros de San Lázaro.
  # Input: param1 = action (1=registrar herida, 2=tratar en hospital, 3=jurar San Lázaro)
  #        param2 = wound_type (1..4 si action==1)
  # Output: reg0 = 1 éxito / 0 fallo, s0 = mensaje
  ("sof_dlc_do_treat_wound_or_lazarus",
  [
    (store_script_param, ":act", 1),
    (store_script_param, ":wtype", 2),
    (assign, reg0, 0),
    (try_begin),
      (eq, ":act", 1),
      (val_clamp, ":wtype", 1, 5),
      (troop_set_slot, "trp_player", slot_sof_wound_state, ":wtype"),
      (troop_set_slot, "trp_player", slot_sof_wound_recovery_days, 7),
      (str_store_string, s0, "@Has sufrido una secuela de campana (7 dias de recuperacion)."),
      (assign, reg0, 1),
    (else_try),
      (eq, ":act", 2),
      (store_troop_gold, ":gold", "trp_player"),
      (try_begin),
        (lt, ":gold", 350),
        (str_store_string, s0, "@Necesitas 350 denares para tratamiento en el Bimaristan / Hospital."),
      (else_try),
        (troop_remove_gold, "trp_player", 350),
        (troop_set_slot, "trp_player", slot_sof_wound_state, SOF_WOUND_NONE),
        (troop_set_slot, "trp_player", slot_sof_wound_recovery_days, 0),
        (str_store_string, s0, "@Medicos del Levante curan tus heridas de campana por completo."),
        (assign, reg0, 1),
      (end_try),
    (else_try),
      (eq, ":act", 3),
      (troop_set_slot, "trp_player", slot_sof_st_lazarus_vow, 1),
      (troop_set_slot, "trp_player", slot_sof_wound_state, SOF_WOUND_LEPROSY_MARK),
      (troop_set_slot, "trp_player", slot_sof_wound_recovery_days, 0),
      (call_script, "script_change_troop_renown", "trp_player", 35),
      (call_script, "script_change_player_honor", 5),
      (str_store_string, s0, "@Tomas la senda de los Caballeros de San Lazaro: inmune al panico (+35 renombre)."),
      (assign, reg0, 1),
    (end_try),
    (display_message, s0),
  ]),

  # script_sof_dlc_do_resolve_post_siege_mutiny (#164)
  # Resuelve tensiones de botín y motines pos-asedio.
  # Input: param1 = method (1=pagar oro 800d, 2=disciplina férrea, 3=reparto honorable)
  # Output: reg0 = 1 éxito / 0 fallo, s0 = mensaje
  ("sof_dlc_do_resolve_post_siege_mutiny",
  [
    (store_script_param, ":meth", 1),
    (assign, ":pf", "fac_player_supporters_faction"),
    (assign, reg0, 0),
    (try_begin),
      (eq, ":meth", SOF_MUTINY_PAY_GOLD),
      (store_troop_gold, ":gold", "trp_player"),
      (try_begin),
        (ge, ":gold", 800),
        (troop_remove_gold, "trp_player", 800),
        (faction_set_slot, ":pf", slot_sof_faction_mutiny_risk, 0),
        (str_store_string, s0, "@Motin pos-asedio aplacado con 800d de soldada extra."),
        (assign, reg0, 1),
      (else_try),
        (str_store_string, s0, "@Necesitas 800 denares para comprar la lealtad de los amotinados."),
      (end_try),
    (else_try),
      (eq, ":meth", SOF_MUTINY_IRON_DISCIPLINE),
      (faction_set_slot, ":pf", slot_sof_faction_mutiny_risk, 0),
      (call_script, "script_change_player_honor", -2),
      (call_script, "script_change_troop_renown", "trp_player", 15),
      (str_store_string, s0, "@Disciplina ferrea impuesta sobre el saqueo: motin sofocado (+15 renombre, -2 honor)."),
      (assign, reg0, 1),
    (else_try),
      (faction_set_slot, ":pf", slot_sof_faction_mutiny_risk, 0),
      (call_script, "script_change_player_honor", 4),
      (party_get_morale, ":mor", "p_main_party"),
      (val_add, ":mor", 8),
      (val_min, ":mor", 99),
      (party_set_morale, "p_main_party", ":mor"),
      (str_store_string, s0, "@Reparto honorable del botin respetando la ciudad (+4 honor, +8 moral)."),
      (assign, reg0, 1),
    (end_try),
    (display_message, s0),
  ]),

  # script_sof_dlc_do_forge_lineage_weapon (#165)
  # Encarga y forja un Arma/Armadura de Linaje en itm_sof_pool_lineage_01..16.
  # Input: param1 = lineage_slot (1..16), param2 = tier (1..4)
  # Output: reg0 = 1 éxito / 0 fallo, reg1 = item_id, s0 = mensaje
  ("sof_dlc_do_forge_lineage_weapon",
  [
    (store_script_param, ":lslot", 1),
    (store_script_param, ":tier", 2),
    (val_clamp, ":lslot", 1, 17),
    (val_clamp, ":tier", 1, 5),
    (store_mul, ":cost", ":tier", 1500),
    (store_troop_gold, ":gold", "trp_player"),
    (assign, reg0, 0),
    (assign, reg1, 0),
    (try_begin),
      (lt, ":gold", ":cost"),
      (assign, reg2, ":cost"),
      (str_store_string, s0, "@Necesitas {reg2} denares para forjar esta pieza de linaje en Damasco/Acre."),
    (else_try),
      (troop_remove_gold, "trp_player", ":cost"),
      (store_add, ":itm", "itm_sof_pool_lineage_01", ":lslot"),
      (val_sub, ":itm", 1),
      (store_current_day, ":day"),
      (store_add, ":rday", ":day", 7),
      (troop_set_slot, "trp_player", slot_sof_lineage_weapon_item, ":itm"),
      (troop_set_slot, "trp_player", slot_sof_lineage_forge_ready_day, ":rday"),
      (troop_set_slot, "trp_player", slot_sof_lineage_forge_tier, ":tier"),
      (troop_add_item, "trp_player", ":itm", 0),
      (call_script, "script_change_troop_renown", "trp_player", 20),
      (assign, reg0, 1),
      (assign, reg1, ":itm"),
      (str_store_string, s0, "@Arma de Linaje forjada y grabada (Tier {reg2}): lista para legar a tu heredero."),
    (end_try),
    (display_message, s0),
  ]),

  # script_sof_dlc_do_record_lineage_kill (#165)
  # Registra bajas ilustres con el arma de linaje sumando renombre e intimidación.
  # Input: param1 = kills_delta (min 1)
  # Output: reg0 = total_kills, s0 = mensaje
  ("sof_dlc_do_record_lineage_kill",
  [
    (store_script_param, ":delta", 1),
    (val_max, ":delta", 1),
    (troop_get_slot, ":kills", "trp_player", slot_sof_lineage_weapon_kills),
    (val_add, ":kills", ":delta"),
    (troop_set_slot, "trp_player", slot_sof_lineage_weapon_kills, ":kills"),
    (call_script, "script_change_troop_renown", "trp_player", 5),
    (assign, reg0, ":kills"),
    (str_store_string, s0, "@Tu arma de linaje suma {reg0} bajas ilustres (+5 renombre)."),
    (display_message, s0),
  ]),

  # script_sof_dlc_do_found_own_order (#166)
  # Funda tu propia Orden Militar o Hermandad Ribat en un castillo.
  # Input: param1 = castle_no (0 -> p_castle_11), param2 = doctrine (1..3)
  # Output: reg0 = 1 éxito / 0 fallo, s0 = mensaje
  ("sof_dlc_do_found_own_order",
  [
    (store_script_param, ":ctr", 1),
    (store_script_param, ":doc", 2),
    (assign, ":pf", "fac_player_supporters_faction"),
    (try_begin),
      (le, ":ctr", 0),
      (assign, ":ctr", "p_castle_11"),
    (end_try),
    (val_clamp, ":doc", 1, 4),
    (store_troop_gold, ":gold", "trp_player"),
    (assign, reg0, 0),
    (try_begin),
      (lt, ":gold", 4000),
      (str_store_string, s0, "@Necesitas 4000 denares para otorgar la carta fundacional de tu Orden/Ribat."),
    (else_try),
      (troop_remove_gold, "trp_player", 4000),
      (faction_set_slot, ":pf", slot_sof_faction_own_order_charter, 1),
      (faction_set_slot, ":pf", slot_sof_faction_own_order_doctrine, ":doc"),
      (faction_set_slot, ":pf", slot_sof_faction_own_order_center, ":ctr"),
      (faction_set_slot, ":pf", slot_sof_faction_own_order_strength, 6),
      (troop_set_slot, "trp_player", slot_sof_own_order_rank, 1),
      (call_script, "script_change_troop_renown", "trp_player", 50),
      (str_store_party_name, s1, ":ctr"),
      (str_store_string, s0, "@Orden Militar / Ribat fundada en {s1}: 6 novicios iniciales disponibles."),
      (assign, reg0, 1),
    (end_try),
    (display_message, s0),
  ]),

  # script_sof_dlc_do_recruit_order_novices (#166)
  # Recluta novicios de élite de trp_sof_pool_order_troop_01..12 desde tu Orden propia.
  # Input: param1 = count (1..6)
  # Output: reg0 = 1 éxito / 0 fallo, reg1 = reclutados, s0 = mensaje
  ("sof_dlc_do_recruit_order_novices",
  [
    (store_script_param, ":cnt", 1),
    (val_clamp, ":cnt", 1, 7),
    (assign, ":pf", "fac_player_supporters_faction"),
    (faction_get_slot, ":ch", ":pf", slot_sof_faction_own_order_charter),
    (faction_get_slot, ":res", ":pf", slot_sof_faction_own_order_strength),
    (faction_get_slot, ":doc", ":pf", slot_sof_faction_own_order_doctrine),
    (assign, reg0, 0),
    (assign, reg1, 0),
    (try_begin),
      (neq, ":ch", 1),
      (str_store_string, s0, "@Primero debes fundar tu Orden Militar o Hermandad Ribat."),
    (else_try),
      (le, ":res", 0),
      (str_store_string, s0, "@No hay novicios listos esta semana en tu encomienda."),
    (else_try),
      (val_min, ":cnt", ":res"),
      (val_sub, ":res", ":cnt"),
      (faction_set_slot, ":pf", slot_sof_faction_own_order_strength, ":res"),
      (store_add, ":trp", "trp_sof_pool_order_troop_01", ":doc"),
      (val_sub, ":trp", 1),
      (party_add_members, "p_main_party", ":trp", ":cnt"),
      (assign, reg0, 1),
      (assign, reg1, ":cnt"),
      (str_store_string, s0, "@Reclutados {reg1} caballeros de tu Orden propia."),
    (end_try),
    (display_message, s0),
  ]),

  # script_sof_dlc_do_host_falconry_or_banquet (#167)
  # Organiza cetrería real o banquete de tregua Hudna (estilo Usama ibn Munqidh).
  # Input: param1 = target_faction (0 -> fac_kingdom_2), param2 = kind (1=cetrería, 2=banquete)
  # Output: reg0 = 1 éxito / 0 fallo, s0 = mensaje
  ("sof_dlc_do_host_falconry_or_banquet",
  [
    (store_script_param, ":tfac", 1),
    (store_script_param, ":kind", 2),
    (assign, ":pf", "fac_player_supporters_faction"),
    (try_begin),
      (le, ":tfac", 0),
      (assign, ":tfac", "fac_kingdom_2"),
    (end_try),
    (store_current_day, ":day"),
    (faction_get_slot, ":cd", ":pf", slot_sof_faction_banquet_cd_day),
    (store_troop_gold, ":gold", "trp_player"),
    (assign, reg0, 0),
    (try_begin),
      (lt, ":day", ":cd"),
      (str_store_string, s0, "@Debes esperar antes de convocar otra cetreria o banquete diplomatico."),
    (else_try),
      (lt, ":gold", 750),
      (str_store_string, s0, "@Necesitas 750 denares para celebrar la cetreria o banquete de tregua."),
    (else_try),
      (troop_remove_gold, "trp_player", 750),
      (call_script, "script_change_player_relation_with_faction", ":tfac", 8),
      (call_script, "script_change_player_honor", 2),
      (faction_get_slot, ":we", ":tfac", slot_sof_faction_war_exhaustion),
      (val_sub, ":we", 5),
      (val_max, ":we", 0),
      (faction_set_slot, ":tfac", slot_sof_faction_war_exhaustion, ":we"),
      (store_add, ":ncd", ":day", 14),
      (faction_set_slot, ":pf", slot_sof_faction_banquet_cd_day, ":ncd"),
      (str_store_faction_name, s1, ":tfac"),
      (try_begin),
        (eq, ":kind", 1),
        (str_store_string, s0, "@Caceria real de cetreria celebrada con {s1}: +8 relacion transcultural."),
      (else_try),
        (str_store_string, s0, "@Banquete fronterizo de Hudna celebrado con {s1}: +8 relacion y +2 honor."),
      (end_try),
      (assign, reg0, 1),
    (end_try),
    (display_message, s0),
  ]),

  # script_sof_dlc_do_enter_furusiya_tournament (#168)
  # Disputa una disciplina del Gran Torneo Internacional Furusiya (Justa, Qabaq, Gran Melé).
  # Input: param1 = discipline (1..3)
  # Output: reg0 = 1 victoria, reg1 = premio oro, s0 = mensaje
  ("sof_dlc_do_enter_furusiya_tournament",
  [
    (store_script_param, ":disc", 1),
    (val_clamp, ":disc", 1, 4),
    (assign, ":pf", "fac_player_supporters_faction"),
    (troop_get_slot, ":crank", "trp_player", slot_sof_furusiya_champion_rank),
    (val_add, ":crank", 1),
    (troop_set_slot, "trp_player", slot_sof_furusiya_champion_rank, ":crank"),
    (assign, ":prize", 1800),
    (troop_add_gold, "trp_player", ":prize"),
    (call_script, "script_change_troop_renown", "trp_player", 35),
    (store_current_day, ":day"),
    (store_add, ":next_day", ":day", 120),
    (faction_set_slot, ":pf", slot_sof_faction_furusiya_next_day, ":next_day"),
    (try_begin),
      (eq, ":disc", SOF_FURUSIYA_JOUST),
      (str_store_string, s1, "@Justa a Lanza"),
    (else_try),
      (eq, ":disc", SOF_FURUSIYA_QABAQ),
      (str_store_string, s1, "@Tiro a Caballo Qabaq"),
    (else_try),
      (str_store_string, s1, "@Gran Mele Internacional"),
    (end_try),
    (assign, reg0, 1),
    (assign, reg1, ":prize"),
    (str_store_string, s0, "@Campeon del Torneo Furusiya ({s1}): +{reg1}d y +35 renombre."),
    (display_message, s0),
  ]),

  # script_sof_dlc_do_designate_heir (#169)
  # Designa heredero adulto o sucesor de Orden para la sucesión jugable.
  # Input: param1 = heir_trp (0 -> trp_sof_pool_heir_01)
  # Output: reg0 = 1 éxito, reg1 = heir_trp, s0 = mensaje
  ("sof_dlc_do_designate_heir",
  [
    (store_script_param, ":heir", 1),
    (try_begin),
      (le, ":heir", 0),
      (assign, ":heir", "trp_sof_pool_heir_01"),
    (end_try),
    (troop_set_slot, "trp_player", slot_sof_heir_designated, ":heir"),
    (str_store_troop_name, s1, ":heir"),
    (assign, reg0, 1),
    (assign, reg1, ":heir"),
    (str_store_string, s0, "@Heredero designado para la sucesion: {s1}."),
    (display_message, s0),
  ]),

  # script_sof_dlc_do_execute_succession (#169)
  # Ejecuta Sucesión Dinástica Jugable (abdicación voluntaria o caída mortal).
  # Input: param1 = mode (1=abdicación voluntaria, 2=caída mortal)
  # Output: reg0 = nueva generación, s0 = mensaje
  ("sof_dlc_do_execute_succession",
  [
    (store_script_param, ":mode", 1),
    (assign, ":pf", "fac_player_supporters_faction"),
    (troop_get_slot, ":gen", "trp_player", slot_sof_succession_generation),
    (try_begin),
      (le, ":gen", 0),
      (assign, ":gen", 1),
    (end_try),
    (val_add, ":gen", 1),
    (troop_set_slot, "trp_player", slot_sof_succession_generation, ":gen"),
    # El heredero hereda tierras, arma de linaje y limpia heridas del predecesor
    (troop_set_slot, "trp_player", slot_sof_wound_state, SOF_WOUND_NONE),
    (troop_set_slot, "trp_player", slot_sof_wound_recovery_days, 0),
    # Crisis de Sucesión inicial acotada (tensión nobiliaria/motín)
    (try_begin),
      (eq, ":mode", 2),
      (faction_set_slot, ":pf", slot_sof_faction_mutiny_risk, 45),
      (str_store_string, s0, "@El Rey ha muerto, viva el Heredero (Gen.{reg0}): Crisis de Sucesion inicial activa."),
    (else_try),
      (faction_set_slot, ":pf", slot_sof_faction_mutiny_risk, 20),
      (str_store_string, s0, "@Abdicacion voluntaria completada (Gen.{reg0}): tu heredero toma el manto y el arma de linaje."),
    (end_try),
    (assign, reg0, ":gen"),
    (display_message, s0),
  ]),

  # script_sof_dlc_do_invest_wonder (#170)
  # Invierte 5000d (+25% progreso) en una de las 5 Maravillas Históricas de Tierra Santa.
  # Input: param1 = wonder_id (1..5)
  # Output: reg0 = 1 éxito / 0 fallo, reg1 = nuevo progreso (0..100), s0 = mensaje
  ("sof_dlc_do_invest_wonder",
  [
    (store_script_param, ":wid", 1),
    (val_clamp, ":wid", 1, 6),
    (assign, ":pf", "fac_player_supporters_faction"),
    (call_script, "script_sof_dlc_get_wonder_detail", ":wid"),
    (assign, ":ctr", reg0),
    (assign, ":prog", reg1),
    (assign, ":cost", reg3),
    (store_troop_gold, ":gold", "trp_player"),
    (assign, reg0, 0),
    (assign, reg1, ":prog"),
    (try_begin),
      (ge, ":prog", 100),
      (str_store_string, s0, "@Esta Maravilla Historica ya esta completada."),
    (else_try),
      (lt, ":gold", ":cost"),
      (str_store_string, s0, "@Necesitas 5000 denares para financiar la siguiente etapa de la Maravilla."),
    (else_try),
      (troop_remove_gold, "trp_player", ":cost"),
      (val_add, ":prog", 25),
      (val_min, ":prog", 100),
      (party_set_slot, ":ctr", slot_sof_center_wonder_progress, ":prog"),
      (assign, reg0, 1),
      (assign, reg1, ":prog"),
      (try_begin),
        (ge, ":prog", 100),
        (assign, ":bit", SOF_WONDER_BIT_ACRE),
        (try_begin), (eq, ":wid", SOF_WONDER_JERUSALEM_HOSPITAL), (assign, ":bit", SOF_WONDER_BIT_JERUSALEM), (end_try),
        (try_begin), (eq, ":wid", SOF_WONDER_DAMASCUS_BIMARISTAN), (assign, ":bit", SOF_WONDER_BIT_DAMASCUS), (end_try),
        (try_begin), (eq, ":wid", SOF_WONDER_ALEXANDRIA_PHAROS), (assign, ":bit", SOF_WONDER_BIT_ALEXANDRIA), (end_try),
        (try_begin), (eq, ":wid", SOF_WONDER_KRAK_TRIPLE_WALL), (assign, ":bit", SOF_WONDER_BIT_KRAK), (end_try),
        (faction_get_slot, ":wflags", ":pf", slot_sof_faction_wonder_bonus_flags),
        (val_or, ":wflags", ":bit"),
        (faction_set_slot, ":pf", slot_sof_faction_wonder_bonus_flags, ":wflags"),
        (call_script, "script_change_troop_renown", "trp_player", 100),
        (str_store_string, s0, "@Maravilla Historica completada al 100%: bono global de faccion activado (+100 renombre)."),
      (else_try),
        (str_store_string, s0, "@Etapa financiada: progreso de la Maravilla en {reg1}%."),
      (end_try),
    (end_try),
    (display_message, s0),
  ]),

  # -------------------------------------------------------------------------
  # 4. TICKS ESCALONADOS (24h y 168h — CERO try_for_parties FRECUENTES)
  # -------------------------------------------------------------------------

  # script_sof_dlc_do_daily_tick
  # Ejecutado cada 24h: recuperación de heridas, vencimiento de votos y riesgo Fida'i.
  ("sof_dlc_do_daily_tick",
  [
    (assign, ":pf", "fac_player_supporters_faction"),
    (store_current_day, ":day"),

    # #163 Recuperación diaria de heridas (acelerada si Gran Hospital de Jerusalén está activo)
    (troop_get_slot, ":rd", "trp_player", slot_sof_wound_recovery_days),
    (try_begin),
      (gt, ":rd", 0),
      (val_sub, ":rd", 1),
      (faction_get_slot, ":wflags", ":pf", slot_sof_faction_wonder_bonus_flags),
      (store_and, ":has_hosp", ":wflags", SOF_WONDER_BIT_JERUSALEM),
      (try_begin),
        (gt, ":has_hosp", 0),
        (val_sub, ":rd", 1),
      (end_try),
      (val_max, ":rd", 0),
      (troop_set_slot, "trp_player", slot_sof_wound_recovery_days, ":rd"),
      (try_begin),
        (eq, ":rd", 0),
        (troop_set_slot, "trp_player", slot_sof_wound_state, SOF_WOUND_NONE),
      (end_try),
    (end_try),

    # #160 Comprobación de vencimiento de voto solemne
    (troop_get_slot, ":vtype", "trp_player", slot_sof_solemn_vow_type),
    (try_begin),
      (gt, ":vtype", 0),
      (troop_get_slot, ":dead", "trp_player", slot_sof_solemn_vow_deadline),
      (gt, ":day", ":dead"),
      (troop_set_slot, "trp_player", slot_sof_solemn_vow_type, SOF_VOW_NONE),
      (troop_set_slot, "trp_player", slot_sof_solemn_vow_deadline, 0),
      (call_script, "script_change_player_honor", -5),
      (display_message, "@Tu Voto Solemne ha vencido sin cumplirse (-5 honor)."),
    (end_try),

    # #161 Incremento gradual de amenaza Fida'i si hay mala relación con Masyaf
    (faction_get_slot, ":mrel", ":pf", slot_sof_faction_masyaf_relation),
    (try_begin),
      (lt, ":mrel", -15),
      (faction_get_slot, ":thr", ":pf", slot_sof_faction_fidai_threat_level),
      (val_add, ":thr", 5),
      (val_min, ":thr", 100),
      (faction_set_slot, ":pf", slot_sof_faction_fidai_threat_level, ":thr"),
    (end_try),
  ]),

  # script_sof_dlc_do_weekly_tick
  # Ejecutado cada 168h: novicios de Orden propia y rentas pasivas de Maravillas.
  ("sof_dlc_do_weekly_tick",
  [
    (assign, ":pf", "fac_player_supporters_faction"),

    # #166 Generación semanal de novicios en la Orden Militar / Ribat propia
    (faction_get_slot, ":ch", ":pf", slot_sof_faction_own_order_charter),
    (try_begin),
      (eq, ":ch", 1),
      (faction_get_slot, ":res", ":pf", slot_sof_faction_own_order_strength),
      (val_add, ":res", 2),
      (val_min, ":res", 24),
      (faction_set_slot, ":pf", slot_sof_faction_own_order_strength, ":res"),
    (end_try),

    # #170 Renta semanal pasiva de Maravillas completadas (Faro de Alejandría / Puerto de Acre)
    (faction_get_slot, ":wflags", ":pf", slot_sof_faction_wonder_bonus_flags),
    (try_begin),
      (store_and, ":has_pharos", ":wflags", SOF_WONDER_BIT_ALEXANDRIA),
      (gt, ":has_pharos", 0),
      (troop_add_gold, "trp_player", 1000),
    (end_try),
    (try_begin),
      (store_and, ":has_acre", ":wflags", SOF_WONDER_BIT_ACRE),
      (gt, ":has_acre", 0),
      (troop_add_gold, "trp_player", 750),
    (end_try),
  ]),
]


# ===========================================================================
# SIMPLE TRIGGERS ESCALONADOS (24h y 168h)
# ===========================================================================
SOF_DLC_SIMPLE_TRIGGERS = [
  (24,
  [
    (call_script, "script_sof_dlc_do_daily_tick"),
  ]),
  (168,
  [
    (call_script, "script_sof_dlc_do_weekly_tick"),
  ]),
]


# ===========================================================================
# TRIGGERS (vacío; listo para enlace estándar en 1 línea)
# ===========================================================================
SOF_DLC_TRIGGERS = []


# ===========================================================================
# MENÚS TEMPORALES DE PRUEBA EN CAMPAMENTO (reemplazados por Specs #10 y #13)
# ===========================================================================
SOF_DLC_MENUS = [
  ("sof_dlc_camp_hub", 0,
    "DLC_Sangre,_Honor_y_Legado_(Spec_#12).^^Resumen:_{s0}^Guardia:_{s4}^Reliquia:_{s5}^Voto:_{s6}^Orden:_{s7}^Maravillas:_{s8}",
    "none",
    [
      (call_script, "script_sof_dlc_get_overview"),
      (str_store_string, s9, s0),
      (call_script, "script_sof_dlc_get_sworn_guard_status"),
      (str_store_string, s4, s1),
      (call_script, "script_sof_dlc_get_relic_status"),
      (str_store_string, s5, s0),
      (call_script, "script_sof_dlc_get_solemn_vow_status"),
      (str_store_string, s6, s0),
      (call_script, "script_sof_dlc_get_own_order_status"),
      (str_store_string, s7, s0),
      (call_script, "script_sof_dlc_get_wonders_overview"),
      (str_store_string, s8, s0),
      (str_store_string, s0, s9),
    ],
    [
      ("sof_dlc_recruit_guard", [], "Reclutar_Guardia_Juramentada_(#151,_450d).",
      [
        (call_script, "script_sof_dlc_do_sworn_guard_manage", 1, 0),
        (jump_to_menu, "mnu_sof_dlc_camp_hub"),
      ]),

      ("sof_dlc_loadout_chest", [], "Abrir_Cofre_de_Loadout_Rapido_(#151/#177).",
      [
        (troop_get_slot, ":ld", "trp_player", slot_sof_active_loadout_index),
        (val_add, ":ld", 1),
        (try_begin),
          (gt, ":ld", 3),
          (assign, ":ld", 1),
        (end_try),
        (call_script, "script_sof_dlc_do_switch_loadout", ":ld", 1),
      ]),

      ("sof_dlc_heroic_event", [], "Probar_Evento_Heroico_en_Vivo_(#152).",
      [
        (call_script, "script_sof_dlc_do_trigger_heroic_event", SOF_HEROIC_EVENT_KING_FALLEN),
        (jump_to_menu, "mnu_sof_dlc_camp_hub"),
      ]),

      ("sof_dlc_relic_carry", [], "Enarbolar_Gran_Reliquia_Sagrada_(#154).",
      [
        (call_script, "script_sof_dlc_do_assign_relic", SOF_RELIC_TRUE_CROSS, 1),
        (jump_to_menu, "mnu_sof_dlc_camp_hub"),
      ]),

      ("sof_dlc_vow_swear", [], "Jurar_Voto_Solemne_de_Cruzada_/_Nadr_(#160).",
      [
        (call_script, "script_sof_dlc_do_swear_solemn_vow", SOF_VOW_CONQUER_FORTRESS, "p_castle_11", 30),
        (jump_to_menu, "mnu_sof_dlc_camp_hub"),
      ]),

      ("sof_dlc_forge_lineage", [], "Forjar_Arma_de_Linaje_(#165,_1500d).",
      [
        (call_script, "script_sof_dlc_do_forge_lineage_weapon", 1, 1),
        (jump_to_menu, "mnu_sof_dlc_camp_hub"),
      ]),

      ("sof_dlc_found_order", [], "Fundar_Orden_Militar_/_Ribat_Propia_(#166,_4000d).",
      [
        (call_script, "script_sof_dlc_do_found_own_order", "p_castle_11", SOF_ORDER_RULE_HOSPITALLER),
        (jump_to_menu, "mnu_sof_dlc_camp_hub"),
      ]),

      ("sof_dlc_invest_wonder", [], "Financiar_Maravilla_de_Acre_(#170,_5000d).",
      [
        (call_script, "script_sof_dlc_do_invest_wonder", SOF_WONDER_ACRE_CHAIN_HARBOR),
        (jump_to_menu, "mnu_sof_dlc_camp_hub"),
      ]),

      ("sof_dlc_furusiya", [], "Disputar_Torneo_Internacional_Furusiya_(#168).",
      [
        (call_script, "script_sof_dlc_do_enter_furusiya_tournament", SOF_FURUSIYA_JOUST),
        (jump_to_menu, "mnu_sof_dlc_camp_hub"),
      ]),

      ("sof_dlc_succession", [], "Ejecutar_Abdicacion_y_Sucesion_Jugable_(#169).",
      [
        (call_script, "script_sof_dlc_do_execute_succession", 1),
        (jump_to_menu, "mnu_sof_dlc_camp_hub"),
      ]),

      ("sof_dlc_back", [], "Volver_al_campamento.",
      [
        (jump_to_menu, "mnu_camp"),
      ]),
    ]
  ),
]


# ===========================================================================
# DIÁLOGOS DE PRUEBA DEL DLC (SOF_DLC_DIALOGS)
# ===========================================================================
SOF_DLC_DIALOGS = [
  [anyone, "sof_dlc_worthy_enemy_talk",
    [
      (call_script, "script_sof_dlc_get_worthy_enemy_status", "$g_talk_troop"),
    ],
    "Nuestro_honor_en_el_campo_habla_por_ambos._{s0}",
    "lord_pretalk", []],
]
