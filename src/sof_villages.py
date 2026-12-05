# -*- coding: utf-8 -*-
"""Módulo de Ascenso Plebeyo, Aldeas Rentables, Torneos y Contratos (Spec #6).

Contiene la lógica desacoplada de UI para:
  - Escalafón social acumulativo 1..6 (slot_sof_player_rank = 400) y Fief de Bourse / Iqta.
  - Torneos con títulos menores y patrocinio anti-grindeo (cooldown 30 días por ciudad
    y rendimientos decrecientes).
  - Confianza de comandante (402) y agravios por asesinatos/saqueos injustos (407).
  - Gestión rentable de aldeas (6 mejoras medievales, política fiscal, milicia local,
    convivencia cultural, flujo de refugiados, pausa post-saqueo 7-14 días y beneficio
    semanal neto real en rango 500..1300d/sem tras mantenimiento).
  - Tablón de contratos por gremio (4 niveles), forajidos con nombre, escoltas de
    peregrinos/Hajj (pt_sof_pool_hajj_caravan), caravanas de especias, contratos
    mercenarios, rescates, expediciones/reliquias, patrullas de frontera, encargos de
    Órdenes Militares y Cofradías Futuwwa/Ghazis, entrega formal de prisioneros de guerra,
    interdicción de convoyes y arcos cortos de crisis regionales (#35).
  - Progresión moderna: hitos (#26), epítetos dinámicos (#27), legados personales (#28),
    Scriptorium / Bayt al-Hikma (#29), aprendizaje con maestros (#31) y favores (#36).

Prohibido importar module_* o añadir presentaciones en module_presentations.py.
Toda interacción externa se expone mediante script_sof_villages_get_* y
script_sof_villages_do_* para su integración en la Pantalla Maestra 3 (Spec #10).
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
# SCRIPTS DE ASCENSO, ALDEAS, TORNEOS Y CONTRATOS (SOF_VILLAGES_SCRIPTS)
# ===========================================================================
SOF_VILLAGES_SCRIPTS = [

  # -------------------------------------------------------------------------
  # 1. INICIALIZACIÓN Y GANCHOS INTERNOS
  # -------------------------------------------------------------------------

  # script_sof_villages_do_init_world
  # Inicializa escalafón social, confianza, aldeas y rumores iniciales de expedición.
  ("sof_villages_do_init_world",
  [
    (try_begin),
      (gt, "$jugador_rey", 0),
      (troop_set_slot, "trp_player", slot_sof_player_rank, SOF_RANK_MONARCH),
    (else_try),
      (troop_get_slot, ":cur_rank", "trp_player", slot_sof_player_rank),
      (lt, ":cur_rank", SOF_RANK_COMMONER),
      (troop_set_slot, "trp_player", slot_sof_player_rank, SOF_RANK_COMMONER),
    (end_try),

    (troop_set_slot, "trp_player", slot_sof_commander_trust, 25),
    (troop_set_slot, "trp_player", slot_sof_personal_legacy, SOF_LEGACY_NONE),
    (troop_set_slot, "trp_player", slot_sof_fief_de_bourse_center, 0),
    (troop_set_slot, "trp_player", slot_sof_fief_de_bourse_rent, 0),
    (troop_set_slot, "trp_player", slot_sof_tournament_patron_title, SOF_TOURNAMENT_TITLE_NONE),
    (troop_set_slot, "trp_player", slot_sof_murder_grievance_score, 0),
    (troop_set_slot, "trp_player", slot_sof_tournament_wins_count, 0),
    (troop_set_slot, "trp_player", slot_sof_tournament_last_win_day, -30),
    (troop_set_slot, "trp_player", slot_sof_guild_reputation, 0),
    (troop_set_slot, "trp_player", slot_sof_dynamic_epithet_id, SOF_EPITHET_NONE),
    (troop_set_slot, "trp_player", slot_sof_milestone_flags, 0),
    (troop_set_slot, "trp_player", slot_sof_active_contract_type, SOF_CONTRACT_NONE),
    (troop_set_slot, "trp_player", slot_sof_active_contract_target, 0),
    (troop_set_slot, "trp_player", slot_sof_active_contract_stage, 0),
    (troop_set_slot, "trp_player", slot_sof_active_contract_reward, 0),
    (troop_set_slot, "trp_player", slot_sof_active_contract_due_day, 0),
    (troop_set_slot, "trp_player", slot_sof_active_contract_party_id, 0),
    (troop_set_slot, "trp_player", slot_sof_guild_orders_tier, 0),
    (troop_set_slot, "trp_player", slot_sof_scholar_treatise_flags, 0),
    (troop_set_slot, "trp_player", slot_sof_regional_crisis_arc_id, 0),
    (troop_set_slot, "trp_player", slot_sof_bounty_kills_total, 0),

    (try_for_range, ":village_no", "p_village_1", "p_salt_mine"),
      (party_set_slot, ":village_no", slot_sof_village_economy_tier, 1),
      (party_set_slot, ":village_no", slot_sof_village_militia_strength, 20),
      (party_set_slot, ":village_no", slot_sof_village_coexistence, 60),
      (party_set_slot, ":village_no", slot_sof_village_refugee_count, 0),
      (party_set_slot, ":village_no", slot_sof_village_weekly_profit, 500),
      (party_set_slot, ":village_no", slot_sof_village_tax_policy, SOF_VILLAGE_TAX_BALANCED),
      (party_set_slot, ":village_no", slot_sof_village_raid_pause_until_day, 0),
      (party_set_slot, ":village_no", slot_sof_village_upgrades_mask, 0),
      (party_set_slot, ":village_no", slot_sof_village_supply_sent_week, 0),
      (store_random_in_range, ":rumor_roll", 0, 4),
      (party_set_slot, ":village_no", slot_sof_village_expedition_flag, ":rumor_roll"),
    (end_try),

    (try_for_range, ":town_no", "p_town_1", "p_castle_1"),
      (party_set_slot, ":town_no", slot_sof_village_tournament_cd_day, 0),
      (store_random_in_range, ":rumor_roll", 1, 4),
      (party_set_slot, ":town_no", slot_sof_village_expedition_flag, ":rumor_roll"),
    (end_try),
  ]),

  # script_sof_villages_do_on_village_raided
  # Hook desde village_set_state cuando una aldea pasa a estado saqueado (2).
  # Input: param1 = village_no
  ("sof_villages_do_on_village_raided",
  [
    (store_script_param, ":village_no", 1),
    (try_begin),
      (is_between, ":village_no", "p_village_1", "p_salt_mine"),
      (store_current_day, ":today"),
      (party_get_slot, ":militia", ":village_no", slot_sof_village_militia_strength),
      (try_begin),
        (ge, ":militia", 60),
        (assign, ":pause_days", 7),
      (else_try),
        (ge, ":militia", 30),
        (assign, ":pause_days", 10),
      (else_try),
        (assign, ":pause_days", 14),
      (end_try),
      (store_add, ":until_day", ":today", ":pause_days"),
      (party_set_slot, ":village_no", slot_sof_village_raid_pause_until_day, ":until_day"),
      (party_set_slot, ":village_no", slot_sof_village_weekly_profit, 0),
      (val_sub, ":militia", 25),
      (val_max, ":militia", 5),
      (party_set_slot, ":village_no", slot_sof_village_militia_strength, ":militia"),
      (party_get_slot, ":refugees", ":village_no", slot_sof_village_refugee_count),
      (val_div, ":refugees", 2),
      (party_set_slot, ":village_no", slot_sof_village_refugee_count, ":refugees"),
    (end_try),
  ]),

  # -------------------------------------------------------------------------
  # 2. CONSULTAS API (script_sof_villages_get_*) -> reg0..reg10, s0..s10
  # -------------------------------------------------------------------------

  # script_sof_villages_get_player_status
  # Output:
  #   reg0 = player_rank (1..6)
  #   reg1 = commander_trust (0..100)
  #   reg2 = murder_grievance_score (0..100)
  #   reg3 = tournament_patron_title (0..4)
  #   reg4 = fief_de_bourse_center
  #   reg5 = fief_de_bourse_rent
  #   reg6 = personal_legacy (0..4)
  #   reg7 = dynamic_epithet_id (0..6)
  #   reg8 = guild_reputation (0..100)
  #   reg9 = milestone_flags
  #   reg10 = guild_orders_tier (0..100)
  #   s0 = nombre del rango, s1 = epíteto, s2 = legado, s3 = título torneo
  ("sof_villages_get_player_status",
  [
    (troop_get_slot, reg0, "trp_player", slot_sof_player_rank),
    (val_max, reg0, SOF_RANK_COMMONER),
    (troop_get_slot, reg1, "trp_player", slot_sof_commander_trust),
    (troop_get_slot, reg2, "trp_player", slot_sof_murder_grievance_score),
    (troop_get_slot, reg3, "trp_player", slot_sof_tournament_patron_title),
    (troop_get_slot, reg4, "trp_player", slot_sof_fief_de_bourse_center),
    (troop_get_slot, reg5, "trp_player", slot_sof_fief_de_bourse_rent),
    (troop_get_slot, reg6, "trp_player", slot_sof_personal_legacy),
    (troop_get_slot, reg7, "trp_player", slot_sof_dynamic_epithet_id),
    (troop_get_slot, reg8, "trp_player", slot_sof_guild_reputation),
    (troop_get_slot, reg9, "trp_player", slot_sof_milestone_flags),
    (troop_get_slot, reg10, "trp_player", slot_sof_guild_orders_tier),

    (try_begin),
      (eq, reg0, SOF_RANK_COMMONER),
      (str_store_string, s0, "@Plebeyo / Aventurero"),
    (else_try),
      (eq, reg0, SOF_RANK_SERGEANT),
      (str_store_string, s0, "@Sargento / Campeon de Torneo"),
    (else_try),
      (eq, reg0, SOF_RANK_FIEF_DE_BOURSE),
      (str_store_string, s0, "@Titular de Fief de Bourse / Iqta"),
    (else_try),
      (eq, reg0, SOF_RANK_BARON),
      (str_store_string, s0, "@Baron / Senor de Feudo"),
    (else_try),
      (eq, reg0, SOF_RANK_ROYAL_OFFICER),
      (str_store_string, s0, "@Gran Oficial de Corte"),
    (else_try),
      (str_store_string, s0, "@Rey / Sultan / Gran Maestre"),
    (end_try),

    (try_begin),
      (eq, reg7, SOF_EPITHET_THE_JUST),
      (str_store_string, s1, "@El Justo"),
    (else_try),
      (eq, reg7, SOF_EPITHET_THE_MERCHANT),
      (str_store_string, s1, "@El Mercader"),
    (else_try),
      (eq, reg7, SOF_EPITHET_THE_WISE),
      (str_store_string, s1, "@El Sabio"),
    (else_try),
      (eq, reg7, SOF_EPITHET_THE_OATHBREAKER),
      (str_store_string, s1, "@El Sin Palabra"),
    (else_try),
      (eq, reg7, SOF_EPITHET_THE_CHAMPION),
      (str_store_string, s1, "@El Campeon"),
    (else_try),
      (eq, reg7, SOF_EPITHET_THE_PROTECTOR),
      (str_store_string, s1, "@El Protector"),
    (else_try),
      (str_store_string, s1, "@Sin epiteto"),
    (end_try),

    (try_begin),
      (eq, reg6, SOF_LEGACY_FINANCIER),
      (str_store_string, s2, "@Financiero de Outremer"),
    (else_try),
      (eq, reg6, SOF_LEGACY_POLYGLOT),
      (str_store_string, s2, "@Poliglota del Levante"),
    (else_try),
      (eq, reg6, SOF_LEGACY_ARTISAN_PATRON),
      (str_store_string, s2, "@Patron de Artesanos"),
    (else_try),
      (eq, reg6, SOF_LEGACY_MEDIATOR),
      (str_store_string, s2, "@Mediador Nato"),
    (else_try),
      (str_store_string, s2, "@Sin legado elegido"),
    (end_try),

    (try_begin),
      (eq, reg3, SOF_TOURNAMENT_TITLE_CHAMPION),
      (str_store_string, s3, "@Campeon de la Ciudad"),
    (else_try),
      (eq, reg3, SOF_TOURNAMENT_TITLE_ROYAL_JOUSTER),
      (str_store_string, s3, "@Justador Real"),
    (else_try),
      (eq, reg3, SOF_TOURNAMENT_TITLE_LAUREATE),
      (str_store_string, s3, "@Laureado de Outremer"),
    (else_try),
      (eq, reg3, SOF_TOURNAMENT_TITLE_GRAND_PALADIN),
      (str_store_string, s3, "@Gran Paladin de las Listas"),
    (else_try),
      (str_store_string, s3, "@Sin titulo de torneo"),
    (end_try),
  ]),

  # script_sof_villages_get_rank_requirements
  # Input: param1 = target_rank (2..6)
  # Output: reg0 = meets_requirements (0/1), reg1 = renown_req, reg2 = tourney_wins_req,
  #         reg3 = trust_req, s0 = resumen requisitos
  ("sof_villages_get_rank_requirements",
  [
    (store_script_param, ":target_rank", 1),
    (troop_get_slot, ":renown", "trp_player", 7),
    (troop_get_slot, ":wins", "trp_player", slot_sof_tournament_wins_count),
    (troop_get_slot, ":trust", "trp_player", slot_sof_commander_trust),
    (assign, reg0, 0),
    (assign, reg1, 0),
    (assign, reg2, 0),
    (assign, reg3, 0),

    (try_begin),
      (eq, ":target_rank", SOF_RANK_SERGEANT),
      (assign, reg1, 80),
      (assign, reg2, 2),
      (assign, reg3, 35),
      (str_store_string, s0, "@80 renombre o 2 torneos validos y 35 confianza"),
      (try_begin),
        (this_or_next|ge, ":renown", 80),
        (ge, ":wins", 2),
        (ge, ":trust", 35),
        (assign, reg0, 1),
      (end_try),
    (else_try),
      (eq, ":target_rank", SOF_RANK_FIEF_DE_BOURSE),
      (assign, reg1, 180),
      (assign, reg2, 3),
      (assign, reg3, 45),
      (str_store_string, s0, "@180 renombre, 3 torneos o servicio activo y Fief de Bourse"),
      (troop_get_slot, ":fdb_center", "trp_player", slot_sof_fief_de_bourse_center),
      (try_begin),
        (gt, ":fdb_center", 0),
        (assign, reg0, 1),
      (else_try),
        (ge, ":renown", 180),
        (ge, ":trust", 45),
        (assign, reg0, 1),
      (end_try),
    (else_try),
      (eq, ":target_rank", SOF_RANK_BARON),
      (assign, reg1, 300),
      (assign, reg2, 0),
      (assign, reg3, 50),
      (str_store_string, s0, "@Poseer aldea/castillo propio o 300 renombre"),
      (assign, ":has_fief", 0),
      (try_for_range, ":center_no", "p_town_1", "p_salt_mine"),
        (party_slot_eq, ":center_no", 7, "trp_player"),
        (assign, ":has_fief", 1),
      (end_try),
      (try_begin),
        (eq, ":has_fief", 1),
        (assign, reg0, 1),
      (end_try),
    (else_try),
      (eq, ":target_rank", SOF_RANK_ROYAL_OFFICER),
      (assign, reg1, 500),
      (assign, reg2, 0),
      (assign, reg3, 60),
      (str_store_string, s0, "@Nombramiento de Gran Oficial de Corte (Senescal/Condestable/Canciller)"),
      (troop_get_slot, ":office", "trp_player", slot_sof_court_office),
      (try_begin),
        (gt, ":office", 0),
        (assign, reg0, 1),
      (end_try),
    (else_try),
      (assign, reg1, 750),
      (assign, reg2, 0),
      (assign, reg3, 70),
      (str_store_string, s0, "@Corona propia o liderazgo de reino/orden"),
      (try_begin),
        (this_or_next|gt, "$jugador_rey", 0),
        (eq, "$players_kingdom", "fac_player_supporters_faction"),
        (assign, reg0, 1),
      (end_try),
    (end_try),
  ]),

  # script_sof_villages_get_village_summary
  # Input: param1 = village_no
  # Output:
  #   reg0 = economy_tier (0..4)
  #   reg1 = prosperity (0..100)
  #   reg2 = coexistence (0..100)
  #   reg3 = militia_strength (0..100)
  #   reg4 = refugee_count (0..200)
  #   reg5 = weekly_profit (denares netos)
  #   reg6 = tax_policy (0..2)
  #   reg7 = upgrades_mask
  #   reg8 = raid_paused (0/1)
  #   reg9 = supply_sent_week
  #   s0 = nombre de aldea, s1 = estado resumido (+Xd/sem)
  ("sof_villages_get_village_summary",
  [
    (store_script_param, ":village_no", 1),
    (str_store_party_name, s0, ":village_no"),
    (party_get_slot, reg0, ":village_no", slot_sof_village_economy_tier),
    (party_get_slot, reg1, ":village_no", 50),
    (party_get_slot, reg2, ":village_no", slot_sof_village_coexistence),
    (party_get_slot, reg3, ":village_no", slot_sof_village_militia_strength),
    (party_get_slot, reg4, ":village_no", slot_sof_village_refugee_count),
    (party_get_slot, reg5, ":village_no", slot_sof_village_weekly_profit),
    (party_get_slot, reg6, ":village_no", slot_sof_village_tax_policy),
    (party_get_slot, reg7, ":village_no", slot_sof_village_upgrades_mask),
    (party_get_slot, reg9, ":village_no", slot_sof_village_supply_sent_week),

    (store_current_day, ":today"),
    (party_get_slot, ":pause_day", ":village_no", slot_sof_village_raid_pause_until_day),
    (assign, reg8, 0),
    (try_begin),
      (this_or_next|party_slot_eq, ":village_no", 35, 2),
      (gt, ":pause_day", ":today"),
      (assign, reg8, 1),
      (str_store_string, s1, "@Pausada tras saqueo (+0d/sem)"),
    (else_try),
      (str_store_string, s1, "@Tier {reg0} | +{reg5}d/sem | Milicia {reg3}% | Convivencia {reg2}%"),
    (end_try),
  ]),

  # script_sof_villages_get_village_upgrade_info
  # Input: param1 = village_no, param2 = upgrade_bit (1,2,4,8,16,32)
  # Output: reg0 = built (0/1), reg1 = cost, reg2 = weekly_bonus, reg3 = upkeep,
  #         s0 = nombre mejora, s1 = efecto corto
  ("sof_villages_get_village_upgrade_info",
  [
    (store_script_param, ":village_no", 1),
    (store_script_param, ":upg_bit", 2),
    (party_get_slot, ":mask", ":village_no", slot_sof_village_upgrades_mask),
    (store_and, ":has_bit", ":mask", ":upg_bit"),
    (assign, reg0, 0),
    (try_begin),
      (gt, ":has_bit", 0),
      (assign, reg0, 1),
    (end_try),

    (try_begin),
      (eq, ":upg_bit", SOF_VILLAGE_UPG_IRRIGATION),
      (assign, reg1, 3200),
      (assign, reg2, 220),
      (assign, reg3, 40),
      (str_store_string, s0, "@Acequias e Irrigacion"),
      (str_store_string, s1, "@+220d/sem (-40d mant.) y +prosperidad"),
    (else_try),
      (eq, ":upg_bit", SOF_VILLAGE_UPG_MILL),
      (assign, reg1, 2800),
      (assign, reg2, 180),
      (assign, reg3, 30),
      (str_store_string, s0, "@Molino Hidraulico"),
      (str_store_string, s1, "@+180d/sem (-30d mant.) y viveres al castillo"),
    (else_try),
      (eq, ":upg_bit", SOF_VILLAGE_UPG_MARKET),
      (assign, reg1, 3600),
      (assign, reg2, 260),
      (assign, reg3, 50),
      (str_store_string, s0, "@Mercado Local / Zoco"),
      (str_store_string, s1, "@+260d/sem (-50d mant.) y +convivencia"),
    (else_try),
      (eq, ":upg_bit", SOF_VILLAGE_UPG_SMITHY),
      (assign, reg1, 3400),
      (assign, reg2, 210),
      (assign, reg3, 45),
      (str_store_string, s0, "@Herreria y Taller Artesanal"),
      (str_store_string, s1, "@+210d/sem (-45d mant.) y equipo de milicia"),
    (else_try),
      (eq, ":upg_bit", SOF_VILLAGE_UPG_GRANARY),
      (assign, reg1, 2500),
      (assign, reg2, 140),
      (assign, reg3, 25),
      (str_store_string, s0, "@Granero Comunal"),
      (str_store_string, s1, "@+140d/sem (-25d mant.) y acoge refugiados"),
    (else_try),
      (assign, reg1, 3000),
      (assign, reg2, 110),
      (assign, reg3, 55),
      (str_store_string, s0, "@Casa de Milicia Fortificada"),
      (str_store_string, s1, "@+25 milicia y reduce pausa post-saqueo a 7d"),
    (end_try),
  ]),

  # script_sof_villages_get_tournament_status
  # Input: param1 = town_no
  # Output: reg0 = on_cooldown (0/1), reg1 = days_left, reg2 = wins_count,
  #         reg3 = patron_title (0..4), reg4 = diminishing_pct (25..100),
  #         s0 = título actual, s1 = estado anti-grindeo
  ("sof_villages_get_tournament_status",
  [
    (store_script_param, ":town_no", 1),
    (store_current_day, ":today"),
    (party_get_slot, ":cd_day", ":town_no", slot_sof_village_tournament_cd_day),
    (troop_get_slot, reg2, "trp_player", slot_sof_tournament_wins_count),
    (troop_get_slot, reg3, "trp_player", slot_sof_tournament_patron_title),
    (troop_get_slot, ":last_global", "trp_player", slot_sof_tournament_last_win_day),

    (assign, reg0, 0),
    (assign, reg1, 0),
    (assign, reg4, 100),
    (try_begin),
      (gt, ":cd_day", ":today"),
      (assign, reg0, 1),
      (store_sub, reg1, ":cd_day", ":today"),
      (assign, reg4, 25),
    (else_try),
      (store_sub, ":diff_global", ":today", ":last_global"),
      (lt, ":diff_global", 7),
      (assign, reg4, 60),
    (end_try),

    (call_script, "script_sof_villages_get_player_status"),
    (str_store_string, s0, s3),
    (try_begin),
      (eq, reg0, 1),
      (str_store_string, s1, "@En enfriamiento ({reg1}d): premio reducido al {reg4}%"),
    (else_try),
      (str_store_string, s1, "@Elegible para prestigio pleno ({reg4}% rendimiento)"),
    (end_try),
  ]),

  # script_sof_villages_get_contract_status
  # Output:
  #   reg0 = active_contract_type (0..12)
  #   reg1 = active_contract_target
  #   reg2 = active_contract_stage
  #   reg3 = active_contract_reward
  #   reg4 = active_contract_due_day
  #   reg5 = active_contract_party_id
  #   reg6 = guild_tier (1..4)
  #   reg7 = regional_crisis_arc_id (0..3)
  #   reg8 = bounty_kills_total
  #   s0 = título contrato, s1 = detalle corto
  ("sof_villages_get_contract_status",
  [
    (troop_get_slot, reg0, "trp_player", slot_sof_active_contract_type),
    (troop_get_slot, reg1, "trp_player", slot_sof_active_contract_target),
    (troop_get_slot, reg2, "trp_player", slot_sof_active_contract_stage),
    (troop_get_slot, reg3, "trp_player", slot_sof_active_contract_reward),
    (troop_get_slot, reg4, "trp_player", slot_sof_active_contract_due_day),
    (troop_get_slot, reg5, "trp_player", slot_sof_active_contract_party_id),
    (troop_get_slot, ":grep", "trp_player", slot_sof_guild_reputation),
    (store_div, reg6, ":grep", 25),
    (val_add, reg6, 1),
    (val_min, reg6, 4),
    (troop_get_slot, reg7, "trp_player", slot_sof_regional_crisis_arc_id),
    (troop_get_slot, reg8, "trp_player", slot_sof_bounty_kills_total),

    (try_begin),
      (eq, reg0, SOF_CONTRACT_NONE),
      (str_store_string, s0, "@Sin contrato activo"),
      (str_store_string, s1, "@Nivel de gremio {reg6}/4 | Contratos resueltos: {reg8}"),
    (else_try),
      (eq, reg0, SOF_CONTRACT_GUILD),
      (str_store_string, s0, "@Encargo de Gremio (Nivel {reg6})"),
      (str_store_string, s1, "@Recompensa +{reg3}d | Vence dia {reg4}"),
    (else_try),
      (eq, reg0, SOF_CONTRACT_OUTLAW_BOUNTY),
      (str_store_string, s0, "@Caza de Forajido con Nombre"),
      (str_store_string, s1, "@Recompensa +{reg3}d | Vence dia {reg4}"),
    (else_try),
      (eq, reg0, SOF_CONTRACT_PILGRIM_HAJJ),
      (str_store_string, s0, "@Escolta de Peregrinos / Hajj"),
      (str_store_string, s1, "@Recompensa +{reg3}d (+prima cero bajas) | Vence dia {reg4}"),
    (else_try),
      (eq, reg0, SOF_CONTRACT_SPICE_CARAVAN),
      (str_store_string, s0, "@Escolta de Caravana de Especias y Seda"),
      (str_store_string, s1, "@Recompensa +{reg3}d | Vence dia {reg4}"),
    (else_try),
      (eq, reg0, SOF_CONTRACT_MERCENARY),
      (str_store_string, s0, "@Contrato Mercenario de Campana"),
      (str_store_string, s1, "@Recompensa +{reg3}d | Vence dia {reg4}"),
    (else_try),
      (eq, reg0, SOF_CONTRACT_PRISONER_RESCUE),
      (str_store_string, s0, "@Rescate Tactico de Cautivos"),
      (str_store_string, s1, "@Recompensa +{reg3}d | Vence dia {reg4}"),
    (else_try),
      (eq, reg0, SOF_CONTRACT_EXPEDITION_RELIC),
      (str_store_string, s0, "@Expedicion a Ruinas y Reliquia Perdida"),
      (str_store_string, s1, "@Recompensa +{reg3}d | Vence dia {reg4}"),
    (else_try),
      (eq, reg0, SOF_CONTRACT_BORDER_PATROL),
      (str_store_string, s0, "@Patrulla y Defensa de Frontera"),
      (str_store_string, s1, "@Recompensa +{reg3}d | Vence dia {reg4}"),
    (else_try),
      (eq, reg0, SOF_CONTRACT_MILITARY_ORDER),
      (str_store_string, s0, "@Encargo de Orden Militar (Templarios/Hospitalarios)"),
      (str_store_string, s1, "@Recompensa +{reg3}d | Vence dia {reg4}"),
    (else_try),
      (eq, reg0, SOF_CONTRACT_FUTUWWA_GHAZI),
      (str_store_string, s0, "@Mision de Cofradia Futuwwa / Ghazis"),
      (str_store_string, s1, "@Recompensa +{reg3}d | Vence dia {reg4}"),
    (else_try),
      (eq, reg0, SOF_CONTRACT_SUPPLY_CONVOY),
      (str_store_string, s0, "@Interdiccion de Convoy de Suministro"),
      (str_store_string, s1, "@Recompensa +{reg3}d | Vence dia {reg4}"),
    (else_try),
      (str_store_string, s0, "@Arco de Crisis Regional (Etapa {reg2}/3)"),
      (str_store_string, s1, "@Recompensa +{reg3}d | Vence dia {reg4}"),
    (end_try),
  ]),

  # script_sof_villages_get_scholar_and_legacy_status
  # Output: reg0 = personal_legacy, reg1 = treatise_flags, reg2 = milestone_flags,
  #         reg3 = dynamic_epithet_id, reg4 = accounting_favors (slot 461),
  #         s0 = nombre legado, s1 = resumen tratados y favores
  ("sof_villages_get_scholar_and_legacy_status",
  [
    (troop_get_slot, reg0, "trp_player", slot_sof_personal_legacy),
    (troop_get_slot, reg1, "trp_player", slot_sof_scholar_treatise_flags),
    (troop_get_slot, reg2, "trp_player", slot_sof_milestone_flags),
    (troop_get_slot, reg3, "trp_player", slot_sof_dynamic_epithet_id),
    (troop_get_slot, reg4, "trp_player", slot_sof_accounting_favors),

    (assign, ":t_count", 0),
    (try_begin),
      (store_and, ":t", reg1, SOF_TREATISE_AGRONOMY),
      (gt, ":t", 0),
      (val_add, ":t_count", 1),
    (end_try),
    (try_begin),
      (store_and, ":t", reg1, SOF_TREATISE_MEDICINE),
      (gt, ":t", 0),
      (val_add, ":t_count", 1),
    (end_try),
    (try_begin),
      (store_and, ":t", reg1, SOF_TREATISE_ENGINEERING),
      (gt, ":t", 0),
      (val_add, ":t_count", 1),
    (end_try),
    (try_begin),
      (store_and, ":t", reg1, SOF_TREATISE_LAW),
      (gt, ":t", 0),
      (val_add, ":t_count", 1),
    (end_try),
    (assign, reg5, ":t_count"),

    (try_begin),
      (eq, reg0, SOF_LEGACY_FINANCIER),
      (str_store_string, s0, "@Financiero de Outremer (+10% rentas/contratos)"),
    (else_try),
      (eq, reg0, SOF_LEGACY_POLYGLOT),
      (str_store_string, s0, "@Poliglota del Levante (+convivencia y gremios)"),
    (else_try),
      (eq, reg0, SOF_LEGACY_ARTISAN_PATRON),
      (str_store_string, s0, "@Patron de Artesanos (-15% costo mejoras aldea)"),
    (else_try),
      (eq, reg0, SOF_LEGACY_MEDIATOR),
      (str_store_string, s0, "@Mediador Nato (+favores y confianza)"),
    (else_try),
      (str_store_string, s0, "@Sin legado elegido"),
    (end_try),
    (str_store_string, s1, "@Tratados traducidos: {reg5}/4 | Favores contables: +{reg4}"),
  ]),

  # script_sof_villages_get_expedition_rumor
  # Input: param1 = center_no
  # Output: reg0 = rumor_type (0..3), reg1 = reward_est, s0 = descripción
  ("sof_villages_get_expedition_rumor",
  [
    (store_script_param, ":center_no", 1),
    (party_get_slot, reg0, ":center_no", slot_sof_village_expedition_flag),
    (try_begin),
      (eq, reg0, 1),
      (assign, reg1, 1400),
      (str_store_string, s0, "@Ruinas romanas con manuscritos y cofres (+1400d)"),
    (else_try),
      (eq, reg0, 2),
      (assign, reg1, 1800),
      (str_store_string, s0, "@Monasterio perdido con reliquia sagrada (+1800d)"),
    (else_try),
      (eq, reg0, 3),
      (assign, reg1, 1600),
      (str_store_string, s0, "@Oasis olvidado y pendon caido en batalla (+1600d)"),
    (else_try),
      (assign, reg1, 0),
      (str_store_string, s0, "@Sin rumores de expedicion en esta comarca"),
    (end_try),
  ]),

  # -------------------------------------------------------------------------
  # 3. ACCIONES API (script_sof_villages_do_*)
  # -------------------------------------------------------------------------

  # script_sof_villages_do_evaluate_rank
  # Evalúa ascenso acumulativo 1..6 (nunca degrada). Output: reg0 = rank actual, reg1 = ascendió (0/1).
  ("sof_villages_do_evaluate_rank",
  [
    (troop_get_slot, ":cur_rank", "trp_player", slot_sof_player_rank),
    (val_max, ":cur_rank", SOF_RANK_COMMONER),
    (assign, ":new_rank", ":cur_rank"),

    (troop_get_slot, ":renown", "trp_player", 7),
    (troop_get_slot, ":wins", "trp_player", slot_sof_tournament_wins_count),
    (troop_get_slot, ":trust", "trp_player", slot_sof_commander_trust),
    (troop_get_slot, ":fdb_center", "trp_player", slot_sof_fief_de_bourse_center),
    (troop_get_slot, ":office", "trp_player", slot_sof_court_office),

    # Nivel 2: Sargento / Campeón de Torneo
    (try_begin),
      (lt, ":new_rank", SOF_RANK_SERGEANT),
      (this_or_next|ge, ":renown", 80),
      (ge, ":wins", 2),
      (ge, ":trust", 35),
      (assign, ":new_rank", SOF_RANK_SERGEANT),
    (end_try),

    # Nivel 3: Titular de Fief de Bourse / Iqta
    (try_begin),
      (lt, ":new_rank", SOF_RANK_FIEF_DE_BOURSE),
      (gt, ":fdb_center", 0),
      (assign, ":new_rank", SOF_RANK_FIEF_DE_BOURSE),
    (end_try),

    # Nivel 4: Barón / Señor de Aldea o Castillo
    (assign, ":owns_center", 0),
    (try_for_range, ":center_no", "p_town_1", "p_salt_mine"),
      (party_slot_eq, ":center_no", 7, "trp_player"),
      (assign, ":owns_center", 1),
    (end_try),
    (try_begin),
      (lt, ":new_rank", SOF_RANK_BARON),
      (eq, ":owns_center", 1),
      (assign, ":new_rank", SOF_RANK_BARON),
    (end_try),

    # Nivel 5: Gran Oficial Real de Corte
    (try_begin),
      (lt, ":new_rank", SOF_RANK_ROYAL_OFFICER),
      (gt, ":office", 0),
      (assign, ":new_rank", SOF_RANK_ROYAL_OFFICER),
    (end_try),

    # Nivel 6: Rey / Sultán / Gran Maestre
    (try_begin),
      (lt, ":new_rank", SOF_RANK_MONARCH),
      (this_or_next|gt, "$jugador_rey", 0),
      (eq, "$players_kingdom", "fac_player_supporters_faction"),
      (assign, ":new_rank", SOF_RANK_MONARCH),
    (end_try),

    (assign, reg1, 0),
    (try_begin),
      (gt, ":new_rank", ":cur_rank"),
      (troop_set_slot, "trp_player", slot_sof_player_rank, ":new_rank"),
      (assign, reg1, 1),
      (call_script, "script_sof_villages_get_player_status"),
      (display_message, "@Ascenso social alcanzado: {s0} (conservas tus facultades anteriores).", 0xFFDD88),
    (end_try),
    (assign, reg0, ":new_rank"),
    (call_script, "script_sof_villages_do_update_epithet_and_milestones"),
  ]),

  # script_sof_villages_do_grant_fief_de_bourse
  # Concede estipendio monetario (Fief de Bourse / Iqta) sobre una ciudad leal.
  # Input: param1 = town_no, param2 = lord_troop_no (opcional, 0 si automático)
  # Output: reg0 = éxito (0/1), reg1 = renta semanal asignada
  ("sof_villages_do_grant_fief_de_bourse",
  [
    (store_script_param, ":town_no", 1),
    (store_script_param, ":lord_no", 2),
    (assign, reg0, 0),
    (assign, reg1, 0),

    (try_begin),
      (is_between, ":town_no", "p_town_1", "p_castle_1"),
      (troop_get_slot, ":renown", "trp_player", 7),
      (troop_get_slot, ":wins", "trp_player", slot_sof_tournament_wins_count),
      (troop_get_slot, ":grievance", "trp_player", slot_sof_murder_grievance_score),
      (lt, ":grievance", 50),
      (this_or_next|ge, ":renown", 120),
      (ge, ":wins", 2),

      (assign, ":rel_ok", 1),
      (try_begin),
        (gt, ":lord_no", 0),
        (call_script, "script_troop_get_player_relation", ":lord_no"),
        (lt, reg0, 10),
        (assign, ":rel_ok", 0),
      (end_try),

      (eq, ":rel_ok", 1),
      (party_get_slot, ":prosp", ":town_no", 50),
      (store_mul, ":rent", ":prosp", 5),
      (val_add, ":rent", 350),
      (val_clamp, ":rent", 450, 950),
      (try_begin),
        (troop_slot_eq, "trp_player", slot_sof_personal_legacy, SOF_LEGACY_FINANCIER),
        (val_mul, ":rent", 110),
        (val_div, ":rent", 100),
      (end_try),

      (troop_set_slot, "trp_player", slot_sof_fief_de_bourse_center, ":town_no"),
      (troop_set_slot, "trp_player", slot_sof_fief_de_bourse_rent, ":rent"),
      (troop_get_slot, ":mflags", "trp_player", slot_sof_milestone_flags),
      (val_or, ":mflags", SOF_MILESTONE_FIEF_HOLDER),
      (troop_set_slot, "trp_player", slot_sof_milestone_flags, ":mflags"),

      (call_script, "script_sof_villages_do_evaluate_rank"),
      (assign, reg0, 1),
      (assign, reg1, ":rent"),
      (str_store_party_name, s0, ":town_no"),
      (display_message, "@Concedido Fief de Bourse / Iqta sobre {s0}: +{reg1}d/sem.", 0xFFDD88),
    (else_try),
      (display_message, "@No cumples requisitos para Fief de Bourse (renombre >= 120 o 2 torneos, relacion >= 10 y pocos agravios).", 0xFF8888),
    (end_try),
  ]),

  # script_sof_villages_do_record_tournament_win
  # Registra victoria de torneo con cooldown de 30 días por ciudad y rendimientos decrecientes.
  # Input: param1 = town_no
  # Output: reg0 = bonus_gold, reg1 = valid_win (0/1), reg2 = patron_title (0..4)
  ("sof_villages_do_record_tournament_win",
  [
    (store_script_param, ":town_no", 1),
    (store_current_day, ":today"),
    (party_get_slot, ":cd_day", ":town_no", slot_sof_village_tournament_cd_day),
    (troop_get_slot, ":last_global", "trp_player", slot_sof_tournament_last_win_day),
    (troop_get_slot, ":wins", "trp_player", slot_sof_tournament_wins_count),

    (assign, ":valid_win", 1),
    (assign, ":dim_pct", 100),
    (try_begin),
      (gt, ":cd_day", ":today"),
      (assign, ":valid_win", 0),
      (assign, ":dim_pct", 25),
    (else_try),
      (store_sub, ":diff", ":today", ":last_global"),
      (lt, ":diff", 7),
      (assign, ":dim_pct", 60),
    (end_try),

    (store_mul, ":bonus_gold", 400, ":dim_pct"),
    (val_div, ":bonus_gold", 100),
    (troop_add_gold, "trp_player", ":bonus_gold"),

    (try_begin),
      (eq, ":valid_win", 1),
      (val_add, ":wins", 1),
      (troop_set_slot, "trp_player", slot_sof_tournament_wins_count, ":wins"),
      (troop_set_slot, "trp_player", slot_sof_tournament_last_win_day, ":today"),
      (store_add, ":next_cd", ":today", 30),
      (party_set_slot, ":town_no", slot_sof_village_tournament_cd_day, ":next_cd"),

      # Confianza de comandante y hito
      (troop_get_slot, ":trust", "trp_player", slot_sof_commander_trust),
      (val_add, ":trust", 5),
      (val_min, ":trust", 100),
      (troop_set_slot, "trp_player", slot_sof_commander_trust, ":trust"),

      (troop_get_slot, ":mflags", "trp_player", slot_sof_milestone_flags),
      (val_or, ":mflags", SOF_MILESTONE_FIRST_TOURNEY),
      (troop_set_slot, "trp_player", slot_sof_milestone_flags, ":mflags"),

      # Escalado de títulos menores honoríficos
      (troop_get_slot, ":title", "trp_player", slot_sof_tournament_patron_title),
      (try_begin),
        (ge, ":wins", 8),
        (val_max, ":title", SOF_TOURNAMENT_TITLE_GRAND_PALADIN),
      (else_try),
        (ge, ":wins", 5),
        (val_max, ":title", SOF_TOURNAMENT_TITLE_LAUREATE),
      (else_try),
        (ge, ":wins", 3),
        (val_max, ":title", SOF_TOURNAMENT_TITLE_ROYAL_JOUSTER),
      (else_try),
        (ge, ":wins", 1),
        (val_max, ":title", SOF_TOURNAMENT_TITLE_CHAMPION),
      (end_try),
      (troop_set_slot, "trp_player", slot_sof_tournament_patron_title, ":title"),

      (call_script, "script_sof_villages_do_evaluate_rank"),
      (assign, reg0, ":bonus_gold"),
      (assign, reg1, 1),
      (assign, reg2, ":title"),
      (display_message, "@Patrocinio de torneo: +{reg0}d y prestigio pleno (enfriamiento 30d en esta ciudad).", 0x88FFAA),
    (else_try),
      (troop_get_slot, reg2, "trp_player", slot_sof_tournament_patron_title),
      (assign, reg0, ":bonus_gold"),
      (assign, reg1, 0),
      (display_message, "@Torneo reciente en esta ciudad: rendimiento reducido (+{reg0}d, sin avance de titulo).", 0xDDAA66),
    (end_try),
  ]),

  # script_sof_villages_do_record_battle_outcome
  # Actualiza confianza de comandante (402) y agravios por asesinatos/saqueos (407).
  # Input: param1 = outcome_type (1=victoria limpia, 2=victoria costosa/matadero, 3=saqueo/asesinato injusto)
  # Output: reg0 = nueva confianza, reg1 = nuevo agravio
  ("sof_villages_do_record_battle_outcome",
  [
    (store_script_param, ":outcome_type", 1),
    (troop_get_slot, ":trust", "trp_player", slot_sof_commander_trust),
    (troop_get_slot, ":grievance", "trp_player", slot_sof_murder_grievance_score),

    (try_begin),
      (eq, ":outcome_type", 1),
      (val_add, ":trust", 4),
      (try_begin),
        (troop_slot_eq, "trp_player", slot_sof_personal_legacy, SOF_LEGACY_MEDIATOR),
        (val_add, ":trust", 2),
      (end_try),
      (val_sub, ":grievance", 2),
    (else_try),
      (eq, ":outcome_type", 2),
      (val_sub, ":trust", 6),
    (else_try),
      (eq, ":outcome_type", 3),
      (val_sub, ":trust", 12),
      (val_add, ":grievance", 18),
      (display_message, "@Tus abusos y saqueos siembran agravios: aldeas y voluntarios te rechazan.", 0xFF6666),
    (end_try),

    (val_clamp, ":trust", 0, 100),
    (val_clamp, ":grievance", 0, 100),
    (troop_set_slot, "trp_player", slot_sof_commander_trust, ":trust"),
    (troop_set_slot, "trp_player", slot_sof_murder_grievance_score, ":grievance"),
    (call_script, "script_sof_villages_do_update_epithet_and_milestones"),
    (assign, reg0, ":trust"),
    (assign, reg1, ":grievance"),
  ]),

  # script_sof_villages_do_recalc_village_profit
  # Recalcula tier económico y beneficio semanal neto real (tope sano 500..1300d/sem tras mantenimiento).
  # Input: param1 = village_no
  # Output: reg0 = weekly_profit, reg1 = economy_tier
  ("sof_villages_do_recalc_village_profit",
  [
    (store_script_param, ":village_no", 1),
    (store_current_day, ":today"),
    (party_get_slot, ":pause_day", ":village_no", slot_sof_village_raid_pause_until_day),

    (party_get_slot, ":mask", ":village_no", slot_sof_village_upgrades_mask),
    (assign, ":upg_count", 0),
    (assign, ":gross", 480),
    (assign, ":upkeep", 40),

    (try_begin),
      (store_and, ":b", ":mask", SOF_VILLAGE_UPG_IRRIGATION),
      (gt, ":b", 0),
      (val_add, ":upg_count", 1),
      (val_add, ":gross", 220),
      (val_add, ":upkeep", 40),
    (end_try),
    (try_begin),
      (store_and, ":b", ":mask", SOF_VILLAGE_UPG_MILL),
      (gt, ":b", 0),
      (val_add, ":upg_count", 1),
      (val_add, ":gross", 180),
      (val_add, ":upkeep", 30),
    (end_try),
    (try_begin),
      (store_and, ":b", ":mask", SOF_VILLAGE_UPG_MARKET),
      (gt, ":b", 0),
      (val_add, ":upg_count", 1),
      (val_add, ":gross", 260),
      (val_add, ":upkeep", 50),
    (end_try),
    (try_begin),
      (store_and, ":b", ":mask", SOF_VILLAGE_UPG_SMITHY),
      (gt, ":b", 0),
      (val_add, ":upg_count", 1),
      (val_add, ":gross", 210),
      (val_add, ":upkeep", 45),
    (end_try),
    (try_begin),
      (store_and, ":b", ":mask", SOF_VILLAGE_UPG_GRANARY),
      (gt, ":b", 0),
      (val_add, ":upg_count", 1),
      (val_add, ":gross", 140),
      (val_add, ":upkeep", 25),
    (end_try),
    (try_begin),
      (store_and, ":b", ":mask", SOF_VILLAGE_UPG_MILITIA_HALL),
      (gt, ":b", 0),
      (val_add, ":upg_count", 1),
      (val_add, ":gross", 110),
      (val_add, ":upkeep", 55),
    (end_try),

    # Tier económico 0..4 según mejoras
    (assign, ":tier", 1),
    (try_begin),
      (ge, ":upg_count", 5),
      (assign, ":tier", 4),
    (else_try),
      (ge, ":upg_count", 3),
      (assign, ":tier", 3),
    (else_try),
      (ge, ":upg_count", 1),
      (assign, ":tier", 2),
    (end_try),
    (party_set_slot, ":village_no", slot_sof_village_economy_tier, ":tier"),

    # Si está saqueada o en pausa post-saqueo -> beneficio 0
    (try_begin),
      (this_or_next|party_slot_eq, ":village_no", 35, 2),
      (gt, ":pause_day", ":today"),
      (party_set_slot, ":village_no", slot_sof_village_weekly_profit, 0),
      (assign, reg0, 0),
      (assign, reg1, ":tier"),
    (else_try),
      (party_get_slot, ":prosp", ":village_no", 50),
      (party_get_slot, ":coex", ":village_no", slot_sof_village_coexistence),
      (party_get_slot, ":refs", ":village_no", slot_sof_village_refugee_count),
      (party_get_slot, ":tax", ":village_no", slot_sof_village_tax_policy),

      (store_div, ":prosp_bonus", ":prosp", 2),
      (store_div, ":coex_bonus", ":coex", 2),
      (store_div, ":ref_bonus", ":refs", 2),
      (val_add, ":gross", ":prosp_bonus"),
      (val_add, ":gross", ":coex_bonus"),
      (val_add, ":gross", ":ref_bonus"),

      (try_begin),
        (eq, ":tax", SOF_VILLAGE_TAX_LOW),
        (val_mul, ":gross", 85),
        (val_div, ":gross", 100),
      (else_try),
        (eq, ":tax", SOF_VILLAGE_TAX_HIGH),
        (val_mul, ":gross", 115),
        (val_div, ":gross", 100),
      (end_try),

      # Bono de tratado de Agronomía (#29)
      (troop_get_slot, ":tflags", "trp_player", slot_sof_scholar_treatise_flags),
      (store_and, ":has_agro", ":tflags", SOF_TREATISE_AGRONOMY),
      (try_begin),
        (gt, ":has_agro", 0),
        (val_add, ":gross", 80),
      (end_try),

      (store_sub, ":net", ":gross", ":upkeep"),
      (val_clamp, ":net", 500, 1300),
      (party_set_slot, ":village_no", slot_sof_village_weekly_profit, ":net"),
      (assign, reg0, ":net"),
      (assign, reg1, ":tier"),
    (end_try),
  ]),

  # script_sof_villages_do_build_village_upgrade
  # Construye una de las 6 mejoras productivas medievales en la aldea.
  # Input: param1 = village_no, param2 = upgrade_bit (1,2,4,8,16,32)
  # Output: reg0 = éxito (0/1), reg1 = costo cobrado, reg2 = nuevo beneficio semanal
  ("sof_villages_do_build_village_upgrade",
  [
    (store_script_param, ":village_no", 1),
    (store_script_param, ":upg_bit", 2),
    (assign, reg0, 0),
    (assign, reg1, 0),
    (assign, reg2, 0),

    (call_script, "script_sof_villages_get_village_upgrade_info", ":village_no", ":upg_bit"),
    (assign, ":already", reg0),
    (assign, ":cost", reg1),

    (try_begin),
      (troop_slot_eq, "trp_player", slot_sof_personal_legacy, SOF_LEGACY_ARTISAN_PATRON),
      (val_mul, ":cost", 85),
      (val_div, ":cost", 100),
    (end_try),

    (store_troop_gold, ":gold", "trp_player"),
    (try_begin),
      (eq, ":already", 1),
      (display_message, "@Esta mejora ya esta construida en la aldea.", 0xDDAA66),
    (else_try),
      (lt, ":gold", ":cost"),
      (assign, reg1, ":cost"),
      (display_message, "@Oro insuficiente para construir {s0} (requiere {reg1}d).", 0xFF8888),
    (else_try),
      (troop_remove_gold, "trp_player", ":cost"),
      (party_get_slot, ":mask", ":village_no", slot_sof_village_upgrades_mask),
      (val_or, ":mask", ":upg_bit"),
      (party_set_slot, ":village_no", slot_sof_village_upgrades_mask, ":mask"),

      # Sincronizar slots legacy 128/129/130 y efectos inmediatos
      (try_begin),
        (eq, ":upg_bit", SOF_VILLAGE_UPG_SMITHY),
        (party_set_slot, ":village_no", 128, 1),
      (else_try),
        (eq, ":upg_bit", SOF_VILLAGE_UPG_IRRIGATION),
        (party_set_slot, ":village_no", 129, 1),
        (call_script, "script_change_center_prosperity", ":village_no", 4),
      (else_try),
        (eq, ":upg_bit", SOF_VILLAGE_UPG_MILL),
        (party_set_slot, ":village_no", 130, 1),
      (else_try),
        (eq, ":upg_bit", SOF_VILLAGE_UPG_MARKET),
        (party_get_slot, ":coex", ":village_no", slot_sof_village_coexistence),
        (val_add, ":coex", 10),
        (val_min, ":coex", 100),
        (party_set_slot, ":village_no", slot_sof_village_coexistence, ":coex"),
      (else_try),
        (eq, ":upg_bit", SOF_VILLAGE_UPG_MILITIA_HALL),
        (party_get_slot, ":mil", ":village_no", slot_sof_village_militia_strength),
        (val_add, ":mil", 25),
        (val_min, ":mil", 100),
        (party_set_slot, ":village_no", slot_sof_village_militia_strength, ":mil"),
      (end_try),

      (call_script, "script_sof_villages_do_recalc_village_profit", ":village_no"),
      (assign, reg2, reg0),
      (assign, reg1, ":cost"),
      (assign, reg0, 1),

      (try_begin),
        (ge, reg2, 1000),
        (troop_get_slot, ":mflags", "trp_player", slot_sof_milestone_flags),
        (val_or, ":mflags", SOF_MILESTONE_VILLAGE_PROSPERITY),
        (troop_set_slot, "trp_player", slot_sof_milestone_flags, ":mflags"),
      (end_try),
      (display_message, "@Construido {s0} (-{reg1}d). Beneficio semanal estimado: +{reg2}d/sem.", 0x88FFAA),
    (end_try),
  ]),

  # script_sof_villages_do_set_village_tax_policy
  # Input: param1 = village_no, param2 = tax_policy (0=Equilibrado, 1=Bajo, 2=Alto)
  # Output: reg0 = policy, reg1 = weekly_profit
  ("sof_villages_do_set_village_tax_policy",
  [
    (store_script_param, ":village_no", 1),
    (store_script_param, ":policy", 2),
    (val_clamp, ":policy", SOF_VILLAGE_TAX_BALANCED, SOF_VILLAGE_TAX_HIGH),
    (party_set_slot, ":village_no", slot_sof_village_tax_policy, ":policy"),
    (call_script, "script_sof_villages_do_recalc_village_profit", ":village_no"),
    (assign, reg1, reg0),
    (assign, reg0, ":policy"),
    (display_message, "@Politica fiscal actualizada. Beneficio semanal neto: +{reg1}d/sem.", 0xFFDD88),
  ]),

  # script_sof_villages_do_train_village_militia
  # Entrena milicia local (requiere Rango >= 2 y 300d).
  # Input: param1 = village_no
  # Output: reg0 = éxito (0/1), reg1 = nueva fuerza milicia (0..100)
  ("sof_villages_do_train_village_militia",
  [
    (store_script_param, ":village_no", 1),
    (troop_get_slot, ":rank", "trp_player", slot_sof_player_rank),
    (party_get_slot, ":mil", ":village_no", slot_sof_village_militia_strength),
    (store_troop_gold, ":gold", "trp_player"),
    (assign, reg0, 0),
    (assign, reg1, ":mil"),

    (try_begin),
      (lt, ":rank", SOF_RANK_SERGEANT),
      (display_message, "@Necesitas al menos Rango 2 (Sargento / Campeon) para entrenar milicias.", 0xFF8888),
    (else_try),
      (ge, ":mil", 100),
      (display_message, "@La milicia local ya esta al maximo (100%).", 0xDDAA66),
    (else_try),
      (lt, ":gold", 300),
      (display_message, "@Necesitas 300d para equipar y entrenar a la milicia.", 0xFF8888),
    (else_try),
      (troop_remove_gold, "trp_player", 300),
      (val_add, ":mil", 15),
      (val_min, ":mil", 100),
      (party_set_slot, ":village_no", slot_sof_village_militia_strength, ":mil"),
      (call_script, "script_change_player_relation_with_center", ":village_no", 2),
      (assign, reg0, 1),
      (assign, reg1, ":mil"),
      (display_message, "@Milicia local entrenada (-300d): fuerza actual {reg1}%.", 0x88FFAA),
    (end_try),
  ]),

  # script_sof_villages_do_start_contract
  # Inicia un contrato del tablón (tipos 1..12). Usa pt_sof_pool_hajj_caravan para escoltas de peregrinos/Hajj.
  # Input: param1 = contract_type (1..12), param2 = origin_center
  # Output: reg0 = éxito (0/1), reg1 = recompensa, reg2 = party_id generado (si aplica)
  ("sof_villages_do_start_contract",
  [
    (store_script_param, ":ctype", 1),
    (store_script_param, ":origin", 2),
    (assign, reg0, 0),
    (assign, reg1, 0),
    (assign, reg2, 0),

    (troop_get_slot, ":active", "trp_player", slot_sof_active_contract_type),
    (try_begin),
      (gt, ":active", SOF_CONTRACT_NONE),
      (display_message, "@Ya tienes un contrato activo. Resuelvelo antes de aceptar otro.", 0xFF8888),
    (else_try),
      (store_current_day, ":today"),
      (troop_get_slot, ":grep", "trp_player", slot_sof_guild_reputation),
      (store_div, ":gtier", ":grep", 25),
      (val_add, ":gtier", 1),
      (val_min, ":gtier", 4),

      # Recompensa escalada por tipo y nivel de gremio
      (assign, ":reward", 650),
      (assign, ":days", 14),
      (assign, ":spawn_party", 0),
      (assign, ":arc_id", 0),

      (try_begin),
        (eq, ":ctype", SOF_CONTRACT_GUILD),
        (store_mul, ":reward", ":gtier", 350),
        (val_add, ":reward", 350),
      (else_try),
        (eq, ":ctype", SOF_CONTRACT_OUTLAW_BOUNTY),
        (assign, ":reward", 1250),
      (else_try),
        (eq, ":ctype", SOF_CONTRACT_PILGRIM_HAJJ),
        (assign, ":reward", 1100),
        # Spawn seguro de caravana de peregrinos/Hajj usando pt_sof_pool_hajj_caravan
        (try_begin),
          (is_between, ":origin", "p_town_1", "p_salt_mine"),
          (set_spawn_radius, 2),
          (spawn_around_party, ":origin", "pt_sof_pool_hajj_caravan"),
          (assign, ":spawn_party", reg0),
          (try_begin),
            (gt, ":spawn_party", 0),
            (party_is_active, ":spawn_party"),
            (party_set_name, ":spawn_party", "@Caravana de Peregrinos / Hajj"),
            (party_set_ai_behavior, ":spawn_party", ai_bhvr_escort_party),
            (party_set_ai_object, ":spawn_party", "p_main_party"),
          (end_try),
        (end_try),
      (else_try),
        (eq, ":ctype", SOF_CONTRACT_SPICE_CARAVAN),
        (assign, ":reward", 1350),
      (else_try),
        (eq, ":ctype", SOF_CONTRACT_MERCENARY),
        (assign, ":reward", 1400),
      (else_try),
        (eq, ":ctype", SOF_CONTRACT_PRISONER_RESCUE),
        (assign, ":reward", 1200),
      (else_try),
        (eq, ":ctype", SOF_CONTRACT_EXPEDITION_RELIC),
        (assign, ":reward", 1600),
      (else_try),
        (eq, ":ctype", SOF_CONTRACT_BORDER_PATROL),
        (assign, ":reward", 950),
      (else_try),
        (eq, ":ctype", SOF_CONTRACT_MILITARY_ORDER),
        (assign, ":reward", 1500),
      (else_try),
        (eq, ":ctype", SOF_CONTRACT_FUTUWWA_GHAZI),
        (assign, ":reward", 1450),
      (else_try),
        (eq, ":ctype", SOF_CONTRACT_SUPPLY_CONVOY),
        (assign, ":reward", 1300),
      (else_try),
        (eq, ":ctype", SOF_CONTRACT_REGIONAL_CRISIS),
        (assign, ":reward", 1800),
        (assign, ":days", 21),
        (store_random_in_range, ":arc_id", 1, 4),
        (troop_set_slot, "trp_player", slot_sof_regional_crisis_arc_id, ":arc_id"),
      (end_try),

      (try_begin),
        (troop_slot_eq, "trp_player", slot_sof_personal_legacy, SOF_LEGACY_FINANCIER),
        (val_mul, ":reward", 110),
        (val_div, ":reward", 100),
      (end_try),

      (store_add, ":due_day", ":today", ":days"),
      (troop_set_slot, "trp_player", slot_sof_active_contract_type, ":ctype"),
      (troop_set_slot, "trp_player", slot_sof_active_contract_target, ":origin"),
      (troop_set_slot, "trp_player", slot_sof_active_contract_stage, 1),
      (troop_set_slot, "trp_player", slot_sof_active_contract_reward, ":reward"),
      (troop_set_slot, "trp_player", slot_sof_active_contract_due_day, ":due_day"),
      (troop_set_slot, "trp_player", slot_sof_active_contract_party_id, ":spawn_party"),

      (call_script, "script_sof_villages_get_contract_status"),
      (assign, reg0, 1),
      (assign, reg1, ":reward"),
      (assign, reg2, ":spawn_party"),
      (display_message, "@Contrato aceptado: {s0} (+{reg1}d).", 0x88FFAA),
    (end_try),
  ]),

  # script_sof_villages_do_resolve_contract
  # Resuelve (o avanza etapa en arcos de crisis) el contrato activo.
  # Input: param1 = outcome (1=éxito limpio/cero bajas, 2=éxito estándar, 0=fracaso/cancelar)
  # Output: reg0 = pago entregado, reg1 = completado (0/1)
  ("sof_villages_do_resolve_contract",
  [
    (store_script_param, ":outcome", 1),
    (troop_get_slot, ":ctype", "trp_player", slot_sof_active_contract_type),
    (troop_get_slot, ":reward", "trp_player", slot_sof_active_contract_reward),
    (troop_get_slot, ":stage", "trp_player", slot_sof_active_contract_stage),
    (troop_get_slot, ":cparty", "trp_player", slot_sof_active_contract_party_id),
    (assign, reg0, 0),
    (assign, reg1, 0),

    (try_begin),
      (eq, ":ctype", SOF_CONTRACT_NONE),
      (display_message, "@No tienes ningun contrato activo.", 0xDDAA66),
    (else_try),
      # Arco de crisis regional: 3 etapas
      (eq, ":ctype", SOF_CONTRACT_REGIONAL_CRISIS),
      (gt, ":outcome", 0),
      (lt, ":stage", 3),
      (val_add, ":stage", 1),
      (troop_set_slot, "trp_player", slot_sof_active_contract_stage, ":stage"),
      (troop_add_gold, "trp_player", 350),
      (assign, reg0, 350),
      (assign, reg1, 0),
      (assign, reg2, ":stage"),
      (display_message, "@Crisis regional avanzada a etapa {reg2}/3 (+350d adelanto).", 0xFFDD88),
    (else_try),
      # Limpieza segura de partida temporal si existe
      (try_begin),
        (gt, ":cparty", 0),
        (party_is_active, ":cparty"),
        (remove_party, ":cparty"),
      (end_try),

      (assign, ":paid", 0),
      (try_begin),
        (gt, ":outcome", 0),
        (assign, ":paid", ":reward"),
        (try_begin),
          (eq, ":outcome", 1),
          (val_mul, ":paid", 125),
          (val_div, ":paid", 100),
        (end_try),
        (troop_add_gold, "trp_player", ":paid"),

        # Reputación de gremio, órdenes, confianza y favores contables (slot 461 aditivo)
        (troop_get_slot, ":grep", "trp_player", slot_sof_guild_reputation),
        (val_add, ":grep", 8),
        (try_begin),
          (troop_slot_eq, "trp_player", slot_sof_personal_legacy, SOF_LEGACY_POLYGLOT),
          (val_add, ":grep", 4),
        (end_try),
        (val_min, ":grep", 100),
        (troop_set_slot, "trp_player", slot_sof_guild_reputation, ":grep"),

        (troop_get_slot, ":bounties", "trp_player", slot_sof_bounty_kills_total),
        (val_add, ":bounties", 1),
        (troop_set_slot, "trp_player", slot_sof_bounty_kills_total, ":bounties"),

        (troop_get_slot, ":favors", "trp_player", slot_sof_accounting_favors),
        (val_add, ":favors", 1),
        (troop_set_slot, "trp_player", slot_sof_accounting_favors, ":favors"),

        (troop_get_slot, ":mflags", "trp_player", slot_sof_milestone_flags),
        (try_begin),
          (eq, ":ctype", SOF_CONTRACT_PILGRIM_HAJJ),
          (val_or, ":mflags", SOF_MILESTONE_PILGRIM_GUARDIAN),
        (else_try),
          (eq, ":ctype", SOF_CONTRACT_OUTLAW_BOUNTY),
          (val_or, ":mflags", SOF_MILESTONE_BOUNTY_HUNTER),
        (else_try),
          (this_or_next|eq, ":ctype", SOF_CONTRACT_MILITARY_ORDER),
          (eq, ":ctype", SOF_CONTRACT_FUTUWWA_GHAZI),
          (troop_get_slot, ":otier", "trp_player", slot_sof_guild_orders_tier),
          (val_add, ":otier", 12),
          (val_min, ":otier", 100),
          (troop_set_slot, "trp_player", slot_sof_guild_orders_tier, ":otier"),
          (val_or, ":mflags", SOF_MILESTONE_ORDER_ALLY),
        (end_try),
        (try_begin),
          (ge, ":grep", 75),
          (val_or, ":mflags", SOF_MILESTONE_GUILD_MASTER),
        (end_try),
        (troop_set_slot, "trp_player", slot_sof_milestone_flags, ":mflags"),

        (call_script, "script_sof_villages_do_record_battle_outcome", 1),
        (call_script, "script_sof_villages_do_evaluate_rank"),
        (assign, reg0, ":paid"),
        (assign, reg1, 1),
        (display_message, "@Contrato completado: +{reg0}d, +1 favor contable y reputacion de gremio.", 0x88FFAA),
      (else_try),
        (troop_get_slot, ":trust", "trp_player", slot_sof_commander_trust),
        (val_sub, ":trust", 5),
        (val_max, ":trust", 0),
        (troop_set_slot, "trp_player", slot_sof_commander_trust, ":trust"),
        (assign, reg0, 0),
        (assign, reg1, 1),
        (display_message, "@Contrato cancelado o fallido (-5 confianza de comandante).", 0xFF8888),
      (end_try),

      (troop_set_slot, "trp_player", slot_sof_active_contract_type, SOF_CONTRACT_NONE),
      (troop_set_slot, "trp_player", slot_sof_active_contract_target, 0),
      (troop_set_slot, "trp_player", slot_sof_active_contract_stage, 0),
      (troop_set_slot, "trp_player", slot_sof_active_contract_reward, 0),
      (troop_set_slot, "trp_player", slot_sof_active_contract_due_day, 0),
      (troop_set_slot, "trp_player", slot_sof_active_contract_party_id, 0),
      (troop_set_slot, "trp_player", slot_sof_regional_crisis_arc_id, 0),
    (end_try),
  ]),

  # script_sof_villages_do_choose_legacy
  # Elige rama permanente de Legado de Carrera (#28: 1..4).
  # Input: param1 = legacy_id (1..4)
  # Output: reg0 = éxito (0/1)
  ("sof_villages_do_choose_legacy",
  [
    (store_script_param, ":legacy_id", 1),
    (troop_get_slot, ":cur", "trp_player", slot_sof_personal_legacy),
    (assign, reg0, 0),
    (try_begin),
      (gt, ":cur", SOF_LEGACY_NONE),
      (display_message, "@Ya elegiste tu legado de carrera permanente.", 0xDDAA66),
    (else_try),
      (is_between, ":legacy_id", SOF_LEGACY_FINANCIER, 5),
      (troop_set_slot, "trp_player", slot_sof_personal_legacy, ":legacy_id"),
      (assign, reg0, 1),
      (call_script, "script_sof_villages_do_update_epithet_and_milestones"),
      (call_script, "script_sof_villages_get_player_status"),
      (display_message, "@Legado de carrera consagrado: {s2}.", 0xFFDD88),
    (end_try),
  ]),

  # script_sof_villages_do_commission_scholar
  # Mecenazgo en Scriptorium / Bayt al-Hikma (#29: param1 = 1,2,4,8) o
  # aprendizaje práctico con maestros (#31: param1 = 10=Trade, 11=Persuasion, 12=Engineer, 13=Surgery).
  # Output: reg0 = éxito (0/1), reg1 = costo
  ("sof_villages_do_commission_scholar",
  [
    (store_script_param, ":action_id", 1),
    (store_troop_gold, ":gold", "trp_player"),
    (assign, reg0, 0),
    (assign, reg1, 0),

    (try_begin),
      (is_between, ":action_id", 1, 9),
      (troop_get_slot, ":tflags", "trp_player", slot_sof_scholar_treatise_flags),
      (store_and, ":has_t", ":tflags", ":action_id"),
      (try_begin),
        (gt, ":has_t", 0),
        (display_message, "@Ese tratado ya fue traducido en tu Scriptorium / Bayt al-Hikma.", 0xDDAA66),
      (else_try),
        (lt, ":gold", 1500),
        (assign, reg1, 1500),
        (display_message, "@Necesitas 1500d para financiar la traduccion del tratado.", 0xFF8888),
      (else_try),
        (troop_remove_gold, "trp_player", 1500),
        (val_or, ":tflags", ":action_id"),
        (troop_set_slot, "trp_player", slot_sof_scholar_treatise_flags, ":tflags"),
        (troop_get_slot, ":mflags", "trp_player", slot_sof_milestone_flags),
        (val_or, ":mflags", SOF_MILESTONE_SCHOLAR_PATRON),
        (troop_set_slot, "trp_player", slot_sof_milestone_flags, ":mflags"),
        (call_script, "script_sof_villages_do_update_epithet_and_milestones"),
        (assign, reg0, 1),
        (assign, reg1, 1500),
        (display_message, "@Tratado traducido en Scriptorium / Bayt al-Hikma (-1500d).", 0x88FFAA),
      (end_try),
    (else_try),
      (is_between, ":action_id", 10, 14),
      (try_begin),
        (lt, ":gold", 800),
        (assign, reg1, 800),
        (display_message, "@Necesitas 800d para la estancia practica con maestros.", 0xFF8888),
      (else_try),
        (troop_remove_gold, "trp_player", 800),
        (try_begin),
          (eq, ":action_id", 10),
          (troop_raise_skill, "trp_player", "skl_trade", 1),
        (else_try),
          (eq, ":action_id", 11),
          (troop_raise_skill, "trp_player", "skl_persuasion", 1),
        (else_try),
          (eq, ":action_id", 12),
          (troop_raise_skill, "trp_player", "skl_engineer", 1),
        (else_try),
          (troop_raise_skill, "trp_player", "skl_surgery", 1),
        (end_try),
        (assign, reg0, 1),
        (assign, reg1, 800),
        (display_message, "@Aprendizaje practico completado con maestros del gremio (-800d, +1 habilidad).", 0x88FFAA),
      (end_try),
    (end_try),
  ]),

  # script_sof_villages_do_deliver_war_prisoners
  # Entrega formal de prisioneros de guerra a guarnición aliada (#87) sin perder honor.
  # Input: param1 = center_no
  # Output: reg0 = prisioneros entregados, reg1 = denares cobrados
  ("sof_villages_do_deliver_war_prisoners",
  [
    (store_script_param, ":center_no", 1),
    (assign, ":delivered", 0),
    (assign, ":paid", 0),
    (party_get_num_prisoner_stacks, ":num_stacks", "p_main_party"),
    (try_for_range_backwards, ":stack_no", 0, ":num_stacks"),
      (party_prisoner_stack_get_troop_id, ":troop_id", "p_main_party", ":stack_no"),
      (neg|troop_is_hero, ":troop_id"),
      (party_prisoner_stack_get_size, ":size", "p_main_party", ":stack_no"),
      (gt, ":size", 0),
      (party_remove_prisoners, "p_main_party", ":troop_id", ":size"),
      (val_add, ":delivered", ":size"),
      (store_mul, ":stack_pay", ":size", 65),
      (val_add, ":paid", ":stack_pay"),
    (end_try),

    (try_begin),
      (gt, ":delivered", 0),
      (troop_add_gold, "trp_player", ":paid"),
      (call_script, "script_change_player_relation_with_center", ":center_no", 1),
      (assign, reg0, ":delivered"),
      (assign, reg1, ":paid"),
      (display_message, "@Entregados {reg0} prisioneros de guerra a la guarnicion (+{reg1}d, sin perdida de honor).", 0x88FFAA),
    (else_try),
      (assign, reg0, 0),
      (assign, reg1, 0),
      (display_message, "@No llevas prisioneros de guerra comunes que entregar.", 0xDDAA66),
    (end_try),
  ]),

  # script_sof_villages_do_update_epithet_and_milestones
  # Recalcula el epíteto dinámico (#27) según agravios, confianza, torneos, tratados y gremios.
  ("sof_villages_do_update_epithet_and_milestones",
  [
    (troop_get_slot, ":grievance", "trp_player", slot_sof_murder_grievance_score),
    (troop_get_slot, ":trust", "trp_player", slot_sof_commander_trust),
    (troop_get_slot, ":wins", "trp_player", slot_sof_tournament_wins_count),
    (troop_get_slot, ":grep", "trp_player", slot_sof_guild_reputation),
    (troop_get_slot, ":tflags", "trp_player", slot_sof_scholar_treatise_flags),
    (troop_get_slot, ":mflags", "trp_player", slot_sof_milestone_flags),

    (assign, ":epithet", SOF_EPITHET_NONE),
    (try_begin),
      (ge, ":grievance", 45),
      (assign, ":epithet", SOF_EPITHET_THE_OATHBREAKER),
    (else_try),
      (store_and, ":pilgrim", ":mflags", SOF_MILESTONE_PILGRIM_GUARDIAN),
      (gt, ":pilgrim", 0),
      (ge, ":trust", 60),
      (assign, ":epithet", SOF_EPITHET_THE_PROTECTOR),
    (else_try),
      (ge, ":tflags", 3),
      (assign, ":epithet", SOF_EPITHET_THE_WISE),
    (else_try),
      (ge, ":wins", 3),
      (assign, ":epithet", SOF_EPITHET_THE_CHAMPION),
    (else_try),
      (ge, ":grep", 50),
      (assign, ":epithet", SOF_EPITHET_THE_MERCHANT),
    (else_try),
      (ge, ":trust", 55),
      (le, ":grievance", 10),
      (assign, ":epithet", SOF_EPITHET_THE_JUST),
    (end_try),
    (troop_set_slot, "trp_player", slot_sof_dynamic_epithet_id, ":epithet"),
  ]),

  # -------------------------------------------------------------------------
  # 4. TRIGGERS ESCALONADOS (24h / 168h, cero try_for_parties frecuentes)
  # -------------------------------------------------------------------------

  # script_sof_villages_do_daily_tick (24h)
  ("sof_villages_do_daily_tick",
  [
    (store_current_day, ":today"),

    # Decaimiento lento de agravios si no hay abusos recientes
    (troop_get_slot, ":grievance", "trp_player", slot_sof_murder_grievance_score),
    (try_begin),
      (gt, ":grievance", 0),
      (val_sub, ":grievance", 1),
      (troop_set_slot, "trp_player", slot_sof_murder_grievance_score, ":grievance"),
    (end_try),

    # Vencimiento de contrato activo
    (troop_get_slot, ":ctype", "trp_player", slot_sof_active_contract_type),
    (try_begin),
      (gt, ":ctype", SOF_CONTRACT_NONE),
      (troop_get_slot, ":due_day", "trp_player", slot_sof_active_contract_due_day),
      (gt, ":today", ":due_day"),
      (call_script, "script_sof_villages_do_resolve_contract", 0),
    (end_try),

    # Flujo de refugiados y convivencia diaria en aldeas del jugador
    (try_for_range, ":village_no", "p_village_1", "p_salt_mine"),
      (party_slot_eq, ":village_no", 7, "trp_player"),
      (party_slot_eq, ":village_no", 35, 0),
      (party_get_slot, ":pause_day", ":village_no", slot_sof_village_raid_pause_until_day),
      (le, ":pause_day", ":today"),

      (party_get_slot, ":coex", ":village_no", slot_sof_village_coexistence),
      (party_get_slot, ":tax", ":village_no", slot_sof_village_tax_policy),
      (try_begin),
        (eq, ":tax", SOF_VILLAGE_TAX_LOW),
        (val_add, ":coex", 1),
      (else_try),
        (eq, ":tax", SOF_VILLAGE_TAX_HIGH),
        (val_sub, ":coex", 2),
      (end_try),
      (val_clamp, ":coex", 10, 100),
      (party_set_slot, ":village_no", slot_sof_village_coexistence, ":coex"),

      (try_begin),
        (ge, ":coex", 65),
        (party_get_slot, ":refs", ":village_no", slot_sof_village_refugee_count),
        (lt, ":refs", 200),
        (val_add, ":refs", 2),
        (val_min, ":refs", 200),
        (party_set_slot, ":village_no", slot_sof_village_refugee_count, ":refs"),
      (end_try),
    (end_try),
  ]),

  # script_sof_villages_do_weekly_tick (168h)
  ("sof_villages_do_weekly_tick",
  [
    # 1. Pago semanal de Fief de Bourse / Iqta si la ciudad sigue leal
    (troop_get_slot, ":fdb_center", "trp_player", slot_sof_fief_de_bourse_center),
    (try_begin),
      (is_between, ":fdb_center", "p_town_1", "p_castle_1"),
      (troop_get_slot, ":rent", "trp_player", slot_sof_fief_de_bourse_rent),
      (gt, ":rent", 0),
      (store_faction_of_party, ":town_fac", ":fdb_center"),
      (store_relation, ":fac_rel", ":town_fac", "fac_player_faction"),
      (try_begin),
        (ge, ":fac_rel", 0),
        (troop_add_gold, "trp_player", ":rent"),
        (assign, reg1, ":rent"),
        (str_store_party_name, s0, ":fdb_center"),
        (display_message, "@Renta semanal de Fief de Bourse ({s0}): +{reg1}d.", 0x88FFAA),
      (end_try),
    (end_try),

    # 2. Beneficio semanal neto real de aldeas del jugador (500..1300d/sem) + envío de víveres
    (assign, ":total_village_net", 0),
    (try_for_range, ":village_no", "p_village_1", "p_salt_mine"),
      (party_slot_eq, ":village_no", 7, "trp_player"),
      (call_script, "script_sof_villages_do_recalc_village_profit", ":village_no"),
      (assign, ":net", reg0),
      (try_begin),
        (gt, ":net", 0),
        (val_add, ":total_village_net", ":net"),
        (party_get_slot, ":mil", ":village_no", slot_sof_village_militia_strength),
        (store_div, ":sup", ":mil", 10),
        (val_add, ":sup", 5),
        (party_set_slot, ":village_no", slot_sof_village_supply_sent_week, ":sup"),
      (else_try),
        (party_set_slot, ":village_no", slot_sof_village_supply_sent_week, 0),
      (end_try),
    (end_try),

    (try_begin),
      (gt, ":total_village_net", 0),
      (troop_add_gold, "trp_player", ":total_village_net"),
      (assign, reg1, ":total_village_net"),
      (display_message, "@Beneficio semanal neto de tus aldeas (tras mantenimiento): +{reg1}d.", 0x88FFAA),
    (end_try),

    # 3. Evaluación de escalafón y epíteto
    (call_script, "script_sof_villages_do_evaluate_rank"),
  ]),
]


# ===========================================================================
# TRIGGERS ESCALONADOS (SOF_VILLAGES_SIMPLE_TRIGGERS / SOF_VILLAGES_TRIGGERS)
# ===========================================================================
SOF_VILLAGES_SIMPLE_TRIGGERS = [
  (24,
  [
    (call_script, "script_sof_villages_do_daily_tick"),
  ]),

  (168,
  [
    (call_script, "script_sof_villages_do_weekly_tick"),
  ]),
]

SOF_VILLAGES_TRIGGERS = []


# ===========================================================================
# MENÚS MÍNIMOS DE PRUEBA (SOF_VILLAGES_MENUS — sin presentaciones complejas)
# ===========================================================================
SOF_VILLAGES_MENUS = [

  ("sof_villages_camp_hub", 0,
    "Casa, Escalafon y Contratos (Spec #6)^{s10}",
    "none",
    [
      (call_script, "script_sof_villages_get_player_status"),
      (str_store_string, s10, "@Rango {reg0}/6: {s0} | Epiteto: {s1}^Legado: {s2} | Titulo Torneo: {s3}^Confianza: {reg1}% | Agravios: {reg2}% | Gremios: {reg8}% | Ordenes: {reg10}%"),
    ],
    [
      ("sof_v_contracts_board", [], "Tablon_de_contratos,_forajidos_y_escoltas_Hajj.",
      [
        (jump_to_menu, "mnu_sof_villages_contracts_board"),
      ]),

      ("sof_v_choose_financier",
      [
        (troop_slot_eq, "trp_player", slot_sof_personal_legacy, SOF_LEGACY_NONE),
      ],
      "Consagrar_legado:_Financiero_de_Outremer_(+10%_rentas).",
      [
        (call_script, "script_sof_villages_do_choose_legacy", SOF_LEGACY_FINANCIER),
        (jump_to_menu, "mnu_sof_villages_camp_hub"),
      ]),

      ("sof_v_choose_artisan",
      [
        (troop_slot_eq, "trp_player", slot_sof_personal_legacy, SOF_LEGACY_NONE),
      ],
      "Consagrar_legado:_Patron_de_Artesanos_(-15%_mejoras_aldea).",
      [
        (call_script, "script_sof_villages_do_choose_legacy", SOF_LEGACY_ARTISAN_PATRON),
        (jump_to_menu, "mnu_sof_villages_camp_hub"),
      ]),

      ("sof_v_scholar_agro", [], "Scriptorium_/_Bayt_al-Hikma:_Traducir_Tratado_de_Agronomia_(1500d).",
      [
        (call_script, "script_sof_villages_do_commission_scholar", SOF_TREATISE_AGRONOMY),
        (jump_to_menu, "mnu_sof_villages_camp_hub"),
      ]),

      ("sof_v_master_trade", [], "Aprendizaje_practico:_Maestro_de_Comercio_(800d,_+1_Comercio).",
      [
        (call_script, "script_sof_villages_do_commission_scholar", 10),
        (jump_to_menu, "mnu_sof_villages_camp_hub"),
      ]),

      ("sof_v_back_camp", [], "Volver_al_campamento.",
      [
        (jump_to_menu, "mnu_camp"),
      ]),
    ],
  ),

  ("sof_villages_contracts_board", 0,
    "Tablon de Contratos, Gremios y Aventuras (Spec #6)^{s0}^{s1}",
    "none",
    [
      (call_script, "script_sof_villages_get_contract_status"),
    ],
    [
      ("sof_c_guild", [(troop_slot_eq, "trp_player", slot_sof_active_contract_type, SOF_CONTRACT_NONE)],
      "Aceptar_encargo_de_Gremio.",
      [
        (call_script, "script_sof_villages_do_start_contract", SOF_CONTRACT_GUILD, "p_town_1"),
        (jump_to_menu, "mnu_sof_villages_contracts_board"),
      ]),

      ("sof_c_outlaw", [(troop_slot_eq, "trp_player", slot_sof_active_contract_type, SOF_CONTRACT_NONE)],
      "Aceptar_caza_de_Forajido_con_Nombre.",
      [
        (call_script, "script_sof_villages_do_start_contract", SOF_CONTRACT_OUTLAW_BOUNTY, "p_town_1"),
        (jump_to_menu, "mnu_sof_villages_contracts_board"),
      ]),

      ("sof_c_hajj", [(troop_slot_eq, "trp_player", slot_sof_active_contract_type, SOF_CONTRACT_NONE)],
      "Aceptar_escolta_de_Peregrinos_/_Hajj.",
      [
        (call_script, "script_sof_villages_do_start_contract", SOF_CONTRACT_PILGRIM_HAJJ, "p_town_1"),
        (jump_to_menu, "mnu_sof_villages_contracts_board"),
      ]),

      ("sof_c_order", [(troop_slot_eq, "trp_player", slot_sof_active_contract_type, SOF_CONTRACT_NONE)],
      "Aceptar_encargo_de_Orden_Militar_/_Cofradia.",
      [
        (call_script, "script_sof_villages_do_start_contract", SOF_CONTRACT_MILITARY_ORDER, "p_town_1"),
        (jump_to_menu, "mnu_sof_villages_contracts_board"),
      ]),

      ("sof_c_expedition", [(troop_slot_eq, "trp_player", slot_sof_active_contract_type, SOF_CONTRACT_NONE)],
      "Aceptar_expedicion_a_Ruinas_y_Reliquias.",
      [
        (call_script, "script_sof_villages_do_start_contract", SOF_CONTRACT_EXPEDITION_RELIC, "p_town_1"),
        (jump_to_menu, "mnu_sof_villages_contracts_board"),
      ]),

      ("sof_c_crisis", [(troop_slot_eq, "trp_player", slot_sof_active_contract_type, SOF_CONTRACT_NONE)],
      "Iniciar_Arco_de_Crisis_Regional_(3_etapas).",
      [
        (call_script, "script_sof_villages_do_start_contract", SOF_CONTRACT_REGIONAL_CRISIS, "p_town_1"),
        (jump_to_menu, "mnu_sof_villages_contracts_board"),
      ]),

      ("sof_c_resolve_clean", [(neg|troop_slot_eq, "trp_player", slot_sof_active_contract_type, SOF_CONTRACT_NONE)],
      "Resolver_contrato_activo_(exito_limpio_/_cero_bajas).",
      [
        (call_script, "script_sof_villages_do_resolve_contract", 1),
        (jump_to_menu, "mnu_sof_villages_contracts_board"),
      ]),

      ("sof_c_cancel", [(neg|troop_slot_eq, "trp_player", slot_sof_active_contract_type, SOF_CONTRACT_NONE)],
      "Abandonar_contrato_activo.",
      [
        (call_script, "script_sof_villages_do_resolve_contract", 0),
        (jump_to_menu, "mnu_sof_villages_contracts_board"),
      ]),

      ("sof_c_back", [], "Volver.",
      [
        (jump_to_menu, "mnu_sof_villages_camp_hub"),
      ]),
    ],
  ),

  ("sof_villages_manage_village", 0,
    "Gestion Profunda de Aldea: {s0}^{s1}^Refugiados acogidos: {reg4} | Viveres enviados/sem: {reg9}",
    "none",
    [
      (call_script, "script_sof_villages_get_village_summary", "$current_town"),
    ],
    [
      ("sof_vm_irr", [], "Construir_Acequias_e_Irrigacion_(3200d).",
      [
        (call_script, "script_sof_villages_do_build_village_upgrade", "$current_town", SOF_VILLAGE_UPG_IRRIGATION),
        (jump_to_menu, "mnu_sof_villages_manage_village"),
      ]),

      ("sof_vm_mill", [], "Construir_Molino_Hidraulico_(2800d).",
      [
        (call_script, "script_sof_villages_do_build_village_upgrade", "$current_town", SOF_VILLAGE_UPG_MILL),
        (jump_to_menu, "mnu_sof_villages_manage_village"),
      ]),

      ("sof_vm_market", [], "Construir_Mercado_Local_/_Zoco_(3600d).",
      [
        (call_script, "script_sof_villages_do_build_village_upgrade", "$current_town", SOF_VILLAGE_UPG_MARKET),
        (jump_to_menu, "mnu_sof_villages_manage_village"),
      ]),

      ("sof_vm_smithy", [], "Construir_Herreria_y_Taller_(3400d).",
      [
        (call_script, "script_sof_villages_do_build_village_upgrade", "$current_town", SOF_VILLAGE_UPG_SMITHY),
        (jump_to_menu, "mnu_sof_villages_manage_village"),
      ]),

      ("sof_vm_granary", [], "Construir_Granero_Comunal_(2500d).",
      [
        (call_script, "script_sof_villages_do_build_village_upgrade", "$current_town", SOF_VILLAGE_UPG_GRANARY),
        (jump_to_menu, "mnu_sof_villages_manage_village"),
      ]),

      ("sof_vm_militia_hall", [], "Construir_Casa_de_Milicia_(3000d).",
      [
        (call_script, "script_sof_villages_do_build_village_upgrade", "$current_town", SOF_VILLAGE_UPG_MILITIA_HALL),
        (jump_to_menu, "mnu_sof_villages_manage_village"),
      ]),

      ("sof_vm_train_militia", [], "Entrenar_milicia_local_(300d,_Rango_>=_2).",
      [
        (call_script, "script_sof_villages_do_train_village_militia", "$current_town"),
        (jump_to_menu, "mnu_sof_villages_manage_village"),
      ]),

      ("sof_vm_tax_low", [], "Impuestos_bajos_(+convivencia_y_refugiados).",
      [
        (call_script, "script_sof_villages_do_set_village_tax_policy", "$current_town", SOF_VILLAGE_TAX_LOW),
        (jump_to_menu, "mnu_sof_villages_manage_village"),
      ]),

      ("sof_vm_tax_bal", [], "Impuestos_equilibrados.",
      [
        (call_script, "script_sof_villages_do_set_village_tax_policy", "$current_town", SOF_VILLAGE_TAX_BALANCED),
        (jump_to_menu, "mnu_sof_villages_manage_village"),
      ]),

      ("sof_vm_tax_high", [], "Impuestos_altos_(+15%_ingresos,_-convivencia).",
      [
        (call_script, "script_sof_villages_do_set_village_tax_policy", "$current_town", SOF_VILLAGE_TAX_HIGH),
        (jump_to_menu, "mnu_sof_villages_manage_village"),
      ]),

      ("sof_vm_back", [], "Volver_a_la_aldea.",
      [
        (jump_to_menu, "mnu_village"),
      ]),
    ],
  ),
]


# ===========================================================================
# DIÁLOGOS MÍNIMOS DE PRUEBA (SOF_VILLAGES_DIALOGS)
# ===========================================================================
SOF_VILLAGES_DIALOGS = [

  # Hub con señores: Fief de Bourse / Iqta y entrega formal de prisioneros
  [anyone, "sof_villages_lord_hub", [],
    "Dime que asunto de servicio o estipendio deseas tratar.",
    "sof_villages_lord_options", []],

  [plyr|anyone, "sof_villages_lord_options", [],
    "Solicito un Fief de Bourse / Iqta por mis servicios y torneos.",
    "sof_villages_lord_fdb_reply",
    [
      (assign, ":target_town", "p_town_1"),
      (try_begin),
        (is_between, "$current_town", "p_town_1", "p_castle_1"),
        (assign, ":target_town", "$current_town"),
      (end_try),
      (call_script, "script_sof_villages_do_grant_fief_de_bourse", ":target_town", "$g_talk_troop"),
    ]],

  [anyone, "sof_villages_lord_fdb_reply", [],
    "Queda registrado ante la corte segun tus meritos.",
    "lord_pretalk", []],

  [plyr|anyone, "sof_villages_lord_options", [],
    "Nada por ahora.",
    "lord_pretalk", []],

  # Hub con alcalde (mayor_talk): entrega formal de prisioneros y contratos
  [anyone, "sof_villages_mayor_hub", [],
    "El consejo civico y los gremios escuchan tu propuesta.",
    "sof_villages_mayor_options", []],

  [plyr|anyone, "sof_villages_mayor_options", [],
    "Entrego formalmente mis prisioneros de guerra a la guarnicion.",
    "sof_villages_mayor_reply",
    [
      (call_script, "script_sof_villages_do_deliver_war_prisoners", "$current_town"),
    ]],

  [plyr|anyone, "sof_villages_mayor_options", [],
    "Aceptar escolta de peregrinos / Hajj desde esta ciudad.",
    "sof_villages_mayor_reply",
    [
      (call_script, "script_sof_villages_do_start_contract", SOF_CONTRACT_PILGRIM_HAJJ, "$current_town"),
    ]],

  [anyone, "sof_villages_mayor_reply", [],
    "Los escribanos han tomado nota en el registro de la ciudad.",
    "mayor_talk", []],

  [plyr|anyone, "sof_villages_mayor_options", [],
    "Volvere luego.",
    "mayor_talk", []],

  # Hub con anciano de aldea (village_elder_talk): milicia y rumores de expedición
  [anyone, "sof_villages_elder_hub",
    [
      (call_script, "script_sof_villages_get_expedition_rumor", "$current_town"),
    ],
    "En la comarca se comenta: {s0}",
    "sof_villages_elder_options", []],

  [plyr|anyone, "sof_villages_elder_options", [],
    "Entrenar a la milicia local de la aldea (300d).",
    "sof_villages_elder_reply",
    [
      (call_script, "script_sof_villages_do_train_village_militia", "$current_town"),
    ]],

  [anyone, "sof_villages_elder_reply", [],
    "La aldea recuerda a quien la protege con justicia.",
    "village_elder_talk", []],

  [plyr|anyone, "sof_villages_elder_options", [],
    "Gracias por el informe.",
    "village_elder_talk", []],
]
