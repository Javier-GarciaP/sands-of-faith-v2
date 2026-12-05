# -*- coding: utf-8 -*-
"""Registro maestro de constantes, slots y pools posicionales de Sands of Faith V2.

Todos los slots definidos aquí permanecen dentro de rangos libres verificados
contra la línea base v2.3:
  - Troop slots:   400..499 (máximo base v2.3: 373)
  - Party slots:   600..699 (máximo base v2.3: 500; 555..557, 900, 996..999 reservados)
  - Faction slots: 220..299 (máximo base v2.3: 206)
"""

# ---------------------------------------------------------------------------
# Escalafón social acumulativo (Specs #2, #6, #7)
# ---------------------------------------------------------------------------
SOF_RANK_COMMONER = 1
SOF_RANK_SERGEANT = 2
SOF_RANK_FIEF_DE_BOURSE = 3
SOF_RANK_BARON = 4
SOF_RANK_ROYAL_OFFICER = 5
SOF_RANK_MONARCH = 6

# Tipos de partida usados por Outposts y Fuertes en v2.3
spt_sof_outpost = 35
spt_sof_fort = 53

# ---------------------------------------------------------------------------
# Constantes de dominio Spec #6 (Ascenso plebeyo, aldeas, torneos y contratos)
# ---------------------------------------------------------------------------
# Política fiscal de aldeas
SOF_VILLAGE_TAX_BALANCED = 0
SOF_VILLAGE_TAX_LOW = 1
SOF_VILLAGE_TAX_HIGH = 2

# Bitmask de mejoras productivas medievales de aldea (cuadrícula 2x3)
SOF_VILLAGE_UPG_IRRIGATION = 1
SOF_VILLAGE_UPG_MILL = 2
SOF_VILLAGE_UPG_MARKET = 4
SOF_VILLAGE_UPG_SMITHY = 8
SOF_VILLAGE_UPG_GRANARY = 16
SOF_VILLAGE_UPG_MILITIA_HALL = 32

# Títulos menores honoríficos de torneo
SOF_TOURNAMENT_TITLE_NONE = 0
SOF_TOURNAMENT_TITLE_CHAMPION = 1
SOF_TOURNAMENT_TITLE_ROYAL_JOUSTER = 2
SOF_TOURNAMENT_TITLE_LAUREATE = 3
SOF_TOURNAMENT_TITLE_GRAND_PALADIN = 4

# Legados personales (#28)
SOF_LEGACY_NONE = 0
SOF_LEGACY_FINANCIER = 1
SOF_LEGACY_POLYGLOT = 2
SOF_LEGACY_ARTISAN_PATRON = 3
SOF_LEGACY_MEDIATOR = 4

# Epítetos dinámicos (#27)
SOF_EPITHET_NONE = 0
SOF_EPITHET_THE_JUST = 1
SOF_EPITHET_THE_MERCHANT = 2
SOF_EPITHET_THE_WISE = 3
SOF_EPITHET_THE_OATHBREAKER = 4
SOF_EPITHET_THE_CHAMPION = 5
SOF_EPITHET_THE_PROTECTOR = 6

# Tipos de contratos del tablón (#25, #35, #77-#88)
SOF_CONTRACT_NONE = 0
SOF_CONTRACT_GUILD = 1
SOF_CONTRACT_OUTLAW_BOUNTY = 2
SOF_CONTRACT_PILGRIM_HAJJ = 3
SOF_CONTRACT_SPICE_CARAVAN = 4
SOF_CONTRACT_MERCENARY = 5
SOF_CONTRACT_PRISONER_RESCUE = 6
SOF_CONTRACT_EXPEDITION_RELIC = 7
SOF_CONTRACT_BORDER_PATROL = 8
SOF_CONTRACT_MILITARY_ORDER = 9
SOF_CONTRACT_FUTUWWA_GHAZI = 10
SOF_CONTRACT_SUPPLY_CONVOY = 11
SOF_CONTRACT_REGIONAL_CRISIS = 12

# Bitmask de tratados traducidos (#29 Scriptorium / Bayt al-Hikma)
SOF_TREATISE_AGRONOMY = 1
SOF_TREATISE_MEDICINE = 2
SOF_TREATISE_ENGINEERING = 4
SOF_TREATISE_LAW = 8

# Bitmask de hitos de campaña (#26)
SOF_MILESTONE_FIRST_TOURNEY = 1
SOF_MILESTONE_FIEF_HOLDER = 2
SOF_MILESTONE_VILLAGE_PROSPERITY = 4
SOF_MILESTONE_PILGRIM_GUARDIAN = 8
SOF_MILESTONE_BOUNTY_HUNTER = 16
SOF_MILESTONE_GUILD_MASTER = 32
SOF_MILESTONE_SCHOLAR_PATRON = 64
SOF_MILESTONE_ORDER_ALLY = 128

# ---------------------------------------------------------------------------
# Anclas posicionales de la línea base v2.3 y tamaños de pools reservados
# ---------------------------------------------------------------------------
SOF_BASE_TROOPS_COUNT = 992
SOF_BASE_ITEMS_COUNT = 1352
SOF_BASE_PARTY_TEMPLATES_COUNT = 76
SOF_BASE_SCENES_COUNT = 724

SOF_POOL_TROOPS_COUNT = 115
SOF_POOL_ITEMS_COUNT = 42
SOF_POOL_PARTY_TEMPLATES_COUNT = 8
SOF_POOL_SCENES_COUNT = 8

# ===========================================================================
# TROOP SLOTS (400..499)
# ===========================================================================
# 400..409: Escalafón social, cargo en corte, confianza de comandante y legado
slot_sof_player_rank = 400
slot_sof_court_office = 401
slot_sof_commander_trust = 402
slot_sof_personal_legacy = 403
slot_sof_fief_de_bourse_center = 404
slot_sof_fief_de_bourse_rent = 405
slot_sof_tournament_patron_title = 406
slot_sof_murder_grievance_score = 407
slot_sof_tournament_wins_count = 408
slot_sof_tournament_last_win_day = 409

# 410..424: Compañeros y capitanes plebeyos
slot_sof_companion_trust = 410
slot_sof_companion_respect = 411
slot_sof_companion_bond = 412
slot_sof_captain_role = 413
slot_sof_captain_loot_share = 414
slot_sof_captain_party_id = 415
slot_sof_captain_origin_rank = 416

# 425..439: Dinastía, herederos, envejecimiento, tutoría, votos, medicina y sucesión
slot_sof_dynasty_parent_id = 425
slot_sof_dynasty_age = 426
slot_sof_dynasty_tutor_id = 427
slot_sof_dynasty_education_focus = 428
slot_sof_solemn_vow_type = 429
slot_sof_solemn_vow_deadline = 430
slot_sof_wound_state = 431
slot_sof_wound_recovery_days = 432
slot_sof_heir_designated = 433
slot_sof_succession_generation = 434

# 440..454: Némesis, Rivalidad Caballeresca y pacto de traición al cuerno
slot_sof_nemesis_state = 440
slot_sof_nemesis_wins_vs_player = 441
slot_sof_nemesis_losses_vs_player = 442
slot_sof_nemesis_scar_flags = 443
slot_sof_nemesis_epithet_id = 444
slot_sof_worthy_enemy_score = 445
slot_sof_horn_betrayal_pact_faction = 446
slot_sof_horn_betrayal_pact_price = 447

# 455..469: Banca Templaria/Hawala, solvencia, préstamos y favores
slot_sof_bank_deposit = 455
slot_sof_bank_debt = 456
slot_sof_credit_rating = 457
slot_sof_lord_loan_amount = 458
slot_sof_lord_loan_due_day = 459
slot_sof_lord_pledge_center = 460
slot_sof_accounting_favors = 461

# 470..484: Guardia Juramentada, veteranos, Orden propia, arma de linaje y Loadout
slot_sof_sworn_guard_slot = 470
slot_sof_veteran_nickname_id = 471
slot_sof_veteran_battles = 472
slot_sof_own_order_rank = 473
slot_sof_lineage_weapon_item = 474
slot_sof_lineage_weapon_kills = 475
slot_sof_active_loadout_index = 476

# 485..499: Espionaje personal, gremios, epítetos y margen libre
slot_sof_spy_network_level = 485
slot_sof_spy_target_center = 486
slot_sof_guild_reputation = 487
slot_sof_dynamic_epithet_id = 488
slot_sof_milestone_flags = 489
slot_sof_active_contract_type = 490
slot_sof_active_contract_target = 491
slot_sof_active_contract_stage = 492
slot_sof_active_contract_reward = 493
slot_sof_active_contract_due_day = 494
slot_sof_active_contract_party_id = 495
slot_sof_guild_orders_tier = 496
slot_sof_scholar_treatise_flags = 497
slot_sof_regional_crisis_arc_id = 498
slot_sof_bounty_kills_total = 499

# ===========================================================================
# PARTY SLOTS (600..699)
# ===========================================================================
# 600..614: Suministros de campaña, desgaste climático, doctrinas, campamento y atalayas
slot_sof_party_water = 600
slot_sof_party_forage = 601
slot_sof_party_heat_attrition = 602
slot_sof_party_doctrine = 603
slot_sof_party_camp_fortified = 604
slot_sof_party_watchtower_level = 605
slot_sof_party_scouting_intel = 606

# 615..634: Economía de aldeas, milicias, convivencia, refugiados y rescate en vivo
slot_sof_village_economy_tier = 615
slot_sof_village_militia_strength = 616
slot_sof_village_coexistence = 617
slot_sof_village_refugee_count = 618
slot_sof_village_rescue_active = 619
slot_sof_village_weekly_profit = 620
slot_sof_village_tax_policy = 621
slot_sof_village_raid_pause_until_day = 622
slot_sof_village_upgrades_mask = 623
slot_sof_village_tournament_cd_day = 624
slot_sof_village_supply_sent_week = 625
slot_sof_village_expedition_flag = 626

# 635..654: Aranceles, fondacos, almacenes, monopolios, subastas y 5 Maravillas
slot_sof_center_tariff_policy = 635
slot_sof_center_fondaco_owner = 636
slot_sof_center_warehouse_tier = 637
slot_sof_center_monopoly_good = 638
slot_sof_center_auction_state = 639
slot_sof_center_wonder_id = 640
slot_sof_center_wonder_progress = 641

# 655..674: Asedios avanzados y Mesa de Asedio
slot_sof_siege_sap_progress = 655
slot_sof_siege_countermine_level = 656
slot_sof_siege_blockade_provisions = 657
slot_sof_siege_postern_known = 658
slot_sof_siege_psywar_morale = 659
slot_sof_siege_engine_target = 660

# 675..689: Navegación portuaria, cascos, brulotes, corsarios y bloqueos marítimos
slot_sof_naval_hull_integrity = 675
slot_sof_naval_fire_ships = 676
slot_sof_naval_corsair_flag = 677
slot_sof_naval_blockade_faction = 678
slot_sof_port_fleet_capacity = 679

# 690..699: Grandes Reliquias, columnas de socorro y margen libre
slot_sof_relic_held_id = 690
slot_sof_relief_origin_center = 691
slot_sof_relief_target_party = 692

# ===========================================================================
# FACTION SLOTS (220..299)
# ===========================================================================
# 220..234: Fatiga de guerra, treguas hudna, embargos, inflación y embajadas
slot_sof_faction_war_exhaustion = 220
slot_sof_faction_hudna_until_day = 221
slot_sof_faction_embargo_target = 222
slot_sof_faction_inflation_rate = 223
slot_sof_faction_embassy_flags = 224

# 235..249: Grandes cargos de corte y votos de Capítulo en Órdenes Militares
slot_sof_faction_seneschal = 235
slot_sof_faction_constable = 236
slot_sof_faction_marshal_office = 237
slot_sof_faction_chancellor = 238
slot_sof_faction_chapter_votes = 239

# 250..264: Contrainteligencia, Masyaf/Hashashin y Cruzada/Yihad por Reliquias
slot_sof_faction_counterintel_alert = 250
slot_sof_faction_masyaf_relation = 251
slot_sof_faction_holy_war_relic = 252

# 265..279: Orden Militar/Ribat propia, bonos de Maravillas y mecenazgo erudito
slot_sof_faction_own_order_charter = 265
slot_sof_faction_own_order_doctrine = 266
slot_sof_faction_wonder_bonus_flags = 267
slot_sof_faction_scholar_patronage = 268

# 280..299: Actos I-IV, 4 Vías de Victoria y Crisis Final
slot_sof_campaign_act = 280
slot_sof_victory_military_score = 281
slot_sof_victory_economic_score = 282
slot_sof_victory_diplomatic_score = 283
slot_sof_victory_legacy_score = 284
slot_sof_final_crisis_state = 285
