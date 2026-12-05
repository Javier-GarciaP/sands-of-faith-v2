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
# Constantes de dominio Spec #5 (Economía levantina y riqueza honorable)
# ---------------------------------------------------------------------------
# Políticas arancelarias (#9 — acotado a 3 políticas simples por ciudad)
SOF_TARIFF_BALANCED = 0
SOF_TARIFF_FREE_TRADE = 1
SOF_TARIFF_PROTECTIONIST = 2

# Repúblicas Marítimas para concesiones de Fondacos (#3)
SOF_REPUBLIC_NONE = 0
SOF_REPUBLIC_VENICE = 1
SOF_REPUBLIC_GENOA = 2
SOF_REPUBLIC_PISA = 3

# Flags bitmask de infraestructura regional (#10)
SOF_INFRA_KHAN = 1
SOF_INFRA_CISTERN = 2
SOF_INFRA_ROAD = 4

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

# 410..424: Compañeros, capitanes plebeyos, consejeros y ayudante de campamento (Specs #7 y #8)
slot_sof_companion_trust = 410
slot_sof_companion_respect = 411
slot_sof_companion_bond = 412
slot_sof_captain_role = 413
slot_sof_captain_loot_share = 414
slot_sof_captain_party_id = 415
slot_sof_captain_origin_rank = 416
slot_sof_companion_favors_done = 417
slot_sof_companion_last_favor_day = 418
slot_sof_advisor_office = 419
slot_sof_advisor_culture = 420
slot_sof_advisor_wage = 421
slot_sof_camp_aide_active = 422
slot_sof_camp_chest_gold = 423
slot_sof_camp_ration_policy = 424

# 425..439: Dinastía, herederos, envejecimiento, tutoría, votos, medicina, sucesión y agentes (Spec #9)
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
slot_sof_dynasty_betrothed_id = 435
slot_sof_chapter_vote_weight = 436
slot_sof_agent_state = 437
slot_sof_agent_target_faction = 438
slot_sof_intrigue_cooldown_day = 439

# 440..454: Némesis, Rivalidad Caballeresca, pacto al cuerno y métricas tácticas (Spec #3)
slot_sof_nemesis_state = 440
slot_sof_nemesis_wins_vs_player = 441
slot_sof_nemesis_losses_vs_player = 442
slot_sof_nemesis_scar_flags = 443
slot_sof_nemesis_epithet_id = 444
slot_sof_worthy_enemy_score = 445
slot_sof_horn_betrayal_pact_faction = 446
slot_sof_horn_betrayal_pact_price = 447
slot_sof_battle_veteran_rank = 448
slot_sof_battle_veteran_kills = 449
slot_sof_battle_fervor_aura = 450
slot_sof_battle_fatigue_score = 451
slot_sof_battle_chronicle_wins = 452
slot_sof_battle_chronicle_duels = 453
slot_sof_battle_chronicle_banners = 454

# 455..469: Banca Templaria/Hawala, solvencia, préstamos y favores
slot_sof_bank_deposit = 455
slot_sof_bank_debt = 456
slot_sof_credit_rating = 457
slot_sof_lord_loan_amount = 458
slot_sof_lord_loan_due_day = 459
slot_sof_lord_pledge_center = 460
slot_sof_accounting_favors = 461
slot_sof_hawala_balance = 462
slot_sof_bank_debt_due_day = 463
slot_sof_merchant_seal_tier = 464
slot_sof_commenda_party_id = 465
slot_sof_civic_contract_center = 466
slot_sof_civic_contract_type = 467
slot_sof_civic_contract_due_day = 468
slot_sof_lord_pledge_enforced = 469

# 470..484: Guardia Juramentada, veteranos, Orden propia, arma de linaje, Loadout y DLC (Spec #12)
slot_sof_sworn_guard_slot = 470
slot_sof_veteran_nickname_id = 471
slot_sof_veteran_battles = 472
slot_sof_own_order_rank = 473
slot_sof_lineage_weapon_item = 474
slot_sof_lineage_weapon_kills = 475
slot_sof_active_loadout_index = 476
slot_sof_sworn_guard_doctrine = 477
slot_sof_sworn_guard_heraldry = 478
slot_sof_lineage_forge_ready_day = 479
slot_sof_lineage_forge_tier = 480
slot_sof_st_lazarus_vow = 481
slot_sof_solemn_vow_target = 482
slot_sof_heroic_event_cd_day = 483
slot_sof_furusiya_champion_rank = 484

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
# 600..614: Suministros de campaña, desgaste climático, doctrinas, campamento y atalayas (Spec #3)
slot_sof_party_water = 600
slot_sof_party_forage = 601
slot_sof_party_heat_attrition = 602
slot_sof_party_doctrine = 603
slot_sof_party_camp_fortified = 604
slot_sof_party_watchtower_level = 605
slot_sof_party_scouting_intel = 606
slot_sof_party_weather_state = 607
slot_sof_party_terrain_ambush = 608
slot_sof_party_guide_type = 609
slot_sof_party_war_role = 610
slot_sof_party_baggage_dropped = 611
slot_sof_party_banner_captured = 612
slot_sof_party_fervor_bonus = 613
slot_sof_party_tactic_mode = 614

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
slot_sof_center_guild_workshop_tier = 642
slot_sof_center_horse_breeding_tier = 643
slot_sof_center_infra_flags = 644
slot_sof_center_trade_safety_memory = 645
slot_sof_center_monopoly_until_day = 646
slot_sof_center_auction_lot_item = 647
slot_sof_center_auction_high_bid = 648
slot_sof_center_auction_high_bidder = 649
slot_sof_center_auction_end_day = 650
slot_sof_center_auto_order_good = 651
slot_sof_center_auto_order_thresholds = 652
slot_sof_center_warehouse_stock_value = 653
slot_sof_party_commenda_state = 654

# 655..674: Asedios avanzados, Mesa de Asedio y Campamento Vivo (Spec #4)
slot_sof_siege_sap_progress = 655
slot_sof_siege_countermine_level = 656
slot_sof_siege_blockade_provisions = 657
slot_sof_siege_postern_known = 658
slot_sof_siege_psywar_morale = 659
slot_sof_siege_engine_target = 660
slot_sof_siege_engine_count = 661
slot_sof_siege_naffatun_stock = 662
slot_sof_siege_night_infil_ready = 663
slot_sof_siege_sortie_cd_day = 664
slot_sof_siege_concentric_phase = 665
slot_sof_siege_blockade_active = 666
slot_sof_siege_capitulation_terms = 667
slot_sof_siege_camp_palisade_lvl = 668
slot_sof_siege_camp_smithy_lvl = 669
slot_sof_siege_camp_hunt_cd_day = 670
slot_sof_siege_camp_watchtower_cd = 671
slot_sof_siege_camp_watch_center = 672

# 675..689: Navegación portuaria, cascos, brulotes, corsarios y bloqueos marítimos (Spec #4)
slot_sof_naval_hull_integrity = 675
slot_sof_naval_fire_ships = 676
slot_sof_naval_corsair_flag = 677
slot_sof_naval_blockade_faction = 678
slot_sof_port_fleet_capacity = 679
slot_sof_naval_player_ships = 680
slot_sof_naval_aux_fleet_party = 681
slot_sof_naval_aux_fleet_until = 682
slot_sof_naval_corsair_bounties = 683
slot_sof_naval_blockade_party = 684
slot_sof_naval_amphib_ready_port = 685
slot_sof_naval_wreck_available = 686
slot_sof_naval_coastal_support = 687

# 690..699: Grandes Reliquias, columnas de socorro y trofeos tácticos (Spec #3)
slot_sof_relic_held_id = 690
slot_sof_relief_origin_center = 691
slot_sof_relief_target_party = 692
slot_sof_relief_eta_seconds = 693
slot_sof_relief_troop_count = 694
slot_sof_relief_active_flag = 695
slot_sof_relief_spawned_flag = 696
slot_sof_relic_morale_aura = 697
slot_sof_relic_trophy_count = 698
slot_sof_relief_lord_helper = 699

# ===========================================================================
# FACTION SLOTS (220..299)
# ===========================================================================
# 220..234: Fatiga de guerra, treguas hudna, embargos, inflación, embajadas y diplomacia viva (Spec #9)
slot_sof_faction_war_exhaustion = 220
slot_sof_faction_hudna_until_day = 221
slot_sof_faction_embargo_target = 222
slot_sof_faction_inflation_rate = 223
slot_sof_faction_embassy_flags = 224
slot_sof_faction_inflation_until_day = 225
slot_sof_faction_fondaco_bonuses = 226
slot_sof_faction_trade_season_mod = 227
slot_sof_faction_tariff_revenue = 228
slot_sof_faction_alliance_target = 229
slot_sof_faction_waqf_patronage = 230
slot_sof_faction_clergy_influence = 231
slot_sof_faction_aman_hostage_trp = 232
slot_sof_faction_sulh_cooldown_day = 233
slot_sof_faction_levant_event_id = 234

# 235..249: Grandes cargos de corte, consejero proactivo, audiencias y votos de Capítulo (Specs #7 y #8)
slot_sof_faction_seneschal = 235
slot_sof_faction_constable = 236
slot_sof_faction_marshal_office = 237
slot_sof_faction_chancellor = 238
slot_sof_faction_chapter_votes = 239
slot_sof_faction_chamberlain = 240
slot_sof_faction_court_culture = 241
slot_sof_faction_advisor_rec_1 = 242
slot_sof_faction_advisor_rec_2 = 243
slot_sof_faction_active_recruiters = 244
slot_sof_faction_active_patrols = 245
slot_sof_faction_active_captains = 246
slot_sof_faction_audience_pending = 247
slot_sof_faction_coexistence_policy = 248
slot_sof_faction_office_power_cd_day = 249

# 250..264: Contrainteligencia, Masyaf/Hashashin, intriga encubierta y Capítulos de Órdenes (Spec #9)
slot_sof_faction_counterintel_alert = 250
slot_sof_faction_masyaf_relation = 251
slot_sof_faction_holy_war_relic = 252
slot_sof_faction_kidnap_cooldown_day = 253
slot_sof_faction_kidnap_captive_trp = 254
slot_sof_faction_sabotage_supply_days = 255
slot_sof_faction_spy_econ_intel = 256
slot_sof_faction_spy_mil_intel = 257
slot_sof_faction_defection_immunity_day = 258
slot_sof_faction_chapter_election_day = 259
slot_sof_faction_chapter_grandmaster_cand = 260
slot_sof_faction_exile_asylum_count = 261
slot_sof_faction_order_commune_stance = 262
slot_sof_faction_levant_event_until_day = 263
slot_sof_faction_hashashin_immunity_day = 264

# 265..279: Orden Militar/Ribat propia, bonos de Maravillas, mecenazgo erudito y estado DLC (Spec #12)
slot_sof_faction_own_order_charter = 265
slot_sof_faction_own_order_doctrine = 266
slot_sof_faction_wonder_bonus_flags = 267
slot_sof_faction_scholar_patronage = 268
slot_sof_faction_own_order_center = 269
slot_sof_faction_own_order_strength = 270
slot_sof_faction_heroic_event_type = 271
slot_sof_faction_heroic_event_bonus = 272
slot_sof_faction_infiltration_center = 273
slot_sof_faction_infiltration_cover = 274
slot_sof_faction_fidai_threat_level = 275
slot_sof_faction_mutiny_risk = 276
slot_sof_faction_banquet_cd_day = 277
slot_sof_faction_furusiya_next_day = 278
slot_sof_faction_trial_combat_target = 279

# 280..299: Actos I-IV, 4 Vías de Victoria, Crisis Final y Cinemáticas (Spec #11)
slot_sof_campaign_act = 280
slot_sof_victory_military_score = 281
slot_sof_victory_economic_score = 282
slot_sof_victory_diplomatic_score = 283
slot_sof_victory_legacy_score = 284
slot_sof_final_crisis_state = 285
slot_sof_faction_campaign_mode = 286
slot_sof_faction_act_rewards_mask = 287
slot_sof_faction_crisis_phase = 288
slot_sof_faction_crisis_start_day = 289
slot_sof_faction_crisis_deadline_day = 290
slot_sof_faction_crisis_strength = 291
slot_sof_faction_crisis_target_center = 292
slot_sof_faction_victory_achieved_type = 293
slot_sof_faction_victory_achieved_day = 294
slot_sof_faction_chronicle_entries_mask = 295
slot_sof_faction_last_chronicle_id = 296
slot_sof_faction_rumor_queue_index = 297
slot_sof_faction_music_situation_id = 298
slot_sof_faction_voice_hook_id = 299

# ---------------------------------------------------------------------------
# Constantes simbólicas de Spec #3 (Batallas Tácticas y Guerra Épica)
# ---------------------------------------------------------------------------
# Modos tácticos (slot_sof_party_tactic_mode)
SOF_TACTIC_STANDARD = 0
SOF_TACTIC_LA_BOITE = 1
SOF_TACTIC_SPEARWALL = 2
SOF_TACTIC_KARR_WA_FARR = 3
SOF_TACTIC_VOLLEY_MASS = 4
SOF_TACTIC_VOLLEY_ALT = 5
SOF_TACTIC_REARGUARD = 6
SOF_TACTIC_WEDGE = 7
SOF_TACTIC_SHIELDWALL = 8

# Doctrinas de campamento (slot_sof_party_doctrine)
SOF_DOCTRINE_NONE = 0
SOF_DOCTRINE_DESERT_WARFARE = 1
SOF_DOCTRINE_FORTRESS_ASSAULT = 2
SOF_DOCTRINE_ANTI_CAVALRY = 3
SOF_DOCTRINE_LIGHT_AMBUSH = 4

# Estados de clima y terreno táctico
SOF_WEATHER_CLEAR = 0
SOF_WEATHER_NOON_HEAT = 1
SOF_WEATHER_KHAMSIN = 2
SOF_WEATHER_NIGHT = 3

SOF_TERRAIN_OPEN = 0
SOF_TERRAIN_WADI_AMBUSH = 1
SOF_TERRAIN_RIVER_FORD = 2
SOF_TERRAIN_OASIS = 3

# Guías de campaña (slot_sof_party_guide_type)
SOF_GUIDE_NONE = 0
SOF_GUIDE_BEDOUIN = 1
SOF_GUIDE_TURCOPOLE = 2

# Roles de Consejo de Guerra (slot_sof_party_war_role)
SOF_WAR_ROLE_NONE = 0
SOF_WAR_ROLE_VANGUARD = 1
SOF_WAR_ROLE_FORAGE = 2
SOF_WAR_ROLE_RESERVE = 3
SOF_WAR_ROLE_SCREEN = 4

# Estados de máquina Karr wa-Farr por división
SOF_KWF_IDLE = 0
SOF_KWF_APPROACH = 1
SOF_KWF_BRIEF_CHARGE = 2
SOF_KWF_FEIGNED_RETREAT = 3
SOF_KWF_REGROUP_COUNTER = 4

# Tecla libre por defecto para shield_bash (V = 47, sin conflicto con clic izq. 224)
SOF_KEY_SHIELD_BASH_DEFAULT = 47

# ---------------------------------------------------------------------------
# Constantes simbólicas de Spec #4 (Asedios Avanzados, Guerra Naval y Campamento)
# ---------------------------------------------------------------------------
# Blancos de contrabatería de máquinas de asedio (#54)
SOF_SIEGE_TARGET_NONE = 0
SOF_SIEGE_TARGET_WALLS = 1
SOF_SIEGE_TARGET_GRANARIES = 2

# Términos de capitulación bajo bandera blanca (#18/#57)
SOF_CAPITULATION_NONE = 0
SOF_CAPITULATION_HONORABLE = 1
SOF_CAPITULATION_LENIENT = 2
SOF_CAPITULATION_STRICT = 3

# Capacidad portuaria (#61)
SOF_PORT_NONE = 0
SOF_PORT_ANCHORAGE = 1
SOF_PORT_MINOR = 2
SOF_PORT_MAJOR = 3

# Flotas auxiliares contratables (#66)
SOF_AUX_FLEET_GENOA = 1
SOF_AUX_FLEET_VENICE = 2
SOF_AUX_FLEET_PISA = 3
SOF_AUX_FLEET_EGYPT = 4

# Constantes simbólicas de Specs #7 y #8 (Corte Cultural, Guarniciones y Capitanes)
# ---------------------------------------------------------------------------
# Cultura de corte (slot_sof_faction_court_culture / slot_sof_advisor_culture)
SOF_COURT_CULTURE_CRUSADER = 0
SOF_COURT_CULTURE_ISLAMIC = 1

# Grandes cargos de corte (1..5)
SOF_OFFICE_NONE = 0
SOF_OFFICE_SENESCHAL_WAZIR = 1
SOF_OFFICE_CONSTABLE_ATABEG = 2
SOF_OFFICE_MARSHAL_HAJIB = 3
SOF_OFFICE_CHANCELLOR_QADI = 4
SOF_OFFICE_CHAMBERLAIN_MUHTASIB = 5

# Políticas de raciones del Ayudante de Campamento (slot_sof_camp_ration_policy)
SOF_RATION_NORMAL = 0
SOF_RATION_GENEROUS = 1
SOF_RATION_STRICT = 2

# Políticas de convivencia cultural (slot_sof_faction_coexistence_policy)
SOF_COEXIST_BALANCED = 0
SOF_COEXIST_TOLERANT = 1
SOF_COEXIST_STRICT = 2

# Recomendaciones proactivas del consejero (slot_sof_faction_advisor_rec_1/2)
SOF_ADVISOR_REC_NONE = 0
SOF_ADVISOR_REC_REINFORCE_GARRISON = 1
SOF_ADVISOR_REC_SEND_RECRUITER = 2
SOF_ADVISOR_REC_HOLD_AUDIENCE = 3
SOF_ADVISOR_REC_COEXISTENCE_REFUGEES = 4
SOF_ADVISOR_REC_DEPLOY_PATROL = 5
SOF_ADVISOR_REC_MOBILIZE_CAPTAIN = 6
SOF_ADVISOR_REC_RESUPPLY_CAMP = 7
SOF_ADVISOR_REC_USE_OFFICE_POWER = 8

# Casos de audiencia Cour des Bourgeois / Mazalim (slot_sof_faction_audience_pending)
SOF_AUDIENCE_NONE = 0
SOF_AUDIENCE_IRRIGATION = 1
SOF_AUDIENCE_MARKET_FRAUD = 2
SOF_AUDIENCE_REFUGEES = 3
SOF_AUDIENCE_SETTLER_FRICTION = 4

# Roles tácticos de capitanes plebeyos (slot_sof_captain_role)
SOF_CAPTAIN_ROLE_NONE = 0
SOF_CAPTAIN_ROLE_PATROL = 1
SOF_CAPTAIN_ROLE_FORAGE = 2
SOF_CAPTAIN_ROLE_RELIEF = 3

# Origen del capitán (slot_sof_captain_origin_rank)
SOF_CAPTAIN_ORIGIN_COMMONER = 0
SOF_CAPTAIN_ORIGIN_COMPANION = 1
SOF_CAPTAIN_ORIGIN_BARON = 2

# Constantes simbólicas de Spec #9 (Diplomacia Viva, Dinastía e Intriga)
# ---------------------------------------------------------------------------
# Enfoques educativos de herederos (slot_sof_dynasty_education_focus)
SOF_EDU_NONE = 0
SOF_EDU_MARTIAL = 1
SOF_EDU_DIPLOMACY = 2
SOF_EDU_STEWARDSHIP = 3
SOF_EDU_INTRIGUE = 4

# Roles de agentes de espionaje (slot_sof_dynasty_education_focus en pool agent)
SOF_AGENT_ROLE_NONE = 0
SOF_AGENT_ROLE_ECONOMIC = 1
SOF_AGENT_ROLE_MILITARY = 2
SOF_AGENT_ROLE_COUNTERINTEL = 3
SOF_AGENT_ROLE_SABOTAGE = 4

# Estados de agentes de espionaje (slot_sof_agent_state)
SOF_AGENT_STATE_IDLE = 0
SOF_AGENT_STATE_DEPLOYED = 1
SOF_AGENT_STATE_COMPROMISED = 2
SOF_AGENT_STATE_CAPTURED = 3

# Bitmask de embajadas externas y cartas de franquicia (slot_sof_faction_embassy_flags)
SOF_EMBASSY_BYZANTIUM = 1
SOF_EMBASSY_VENICE_ROME = 2
SOF_EMBASSY_BAGHDAD = 4
SOF_EMBASSY_CHARTER = 8

# Eventos dinámicos y desastres del Levante (slot_sof_faction_levant_event_id)
SOF_EVENT_NONE = 0
SOF_EVENT_CRUSADER_FLEET = 1
SOF_EVENT_EASTERN_COLUMN = 2
SOF_EVENT_SYRIA_EARTHQUAKE = 3
SOF_EVENT_LOCUST_PLAGUE = 4
SOF_EVENT_GREAT_HAJJ = 5

# Tipos de regalo cultural (#17)
SOF_GIFT_FALCONS = 1
SOF_GIFT_BYZANTINE_SILK = 2
SOF_GIFT_MANUSCRIPTS = 3
SOF_GIFT_ARABIAN_HORSE = 4

# Peticiones ante Patriarcado Latino / Ulemas (#20)
SOF_CLERGY_PEACE_ARBITRATION = 1
SOF_CLERGY_LIFT_EMBARGO = 2
SOF_CLERGY_LEGITIMATION = 3

# Operaciones encubiertas de intriga
SOF_COVERT_SABOTAGE_SUPPLY = 1
SOF_COVERT_KIDNAP_NOBLE = 2
SOF_COVERT_FOMENT_TREASON = 3
SOF_COVERT_RANSOM_CAPTIVE = 4

# Tratos con Masyaf / Hashashin (#19)
SOF_MASYAF_INTEL = 1
SOF_MASYAF_IMMUNITY = 2
SOF_MASYAF_PILLOW_DAGGER = 3

# Postura ante rivalidad Órdenes Militares vs. Comunas Italianas (#42)
SOF_STANCE_NEUTRAL = 0
SOF_STANCE_ORDERS = 1
SOF_STANCE_COMMUNES = 2
SOF_STANCE_MEDIATOR = 3

# ---------------------------------------------------------------------------
# Constantes simbólicas de Spec #11 (Actos I-IV, Victoria, Crisis y Cinemáticas)
# ---------------------------------------------------------------------------
# Modo de campaña (slot_sof_faction_campaign_mode)
SOF_CAMPAIGN_MODE_NARRATIVE = 0
SOF_CAMPAIGN_MODE_SANDBOX = 1

# Actos de campaña (slot_sof_campaign_act)
SOF_ACT_I_PILGRIM = 1
SOF_ACT_II_BANNER = 2
SOF_ACT_III_CROWN = 3
SOF_ACT_IV_RECKONING = 4

# Vías de victoria (slot_sof_faction_victory_achieved_type)
SOF_VICTORY_NONE = 0
SOF_VICTORY_MILITARY = 1
SOF_VICTORY_ECONOMIC = 2
SOF_VICTORY_DIPLOMATIC = 3
SOF_VICTORY_LEGACY = 4

# Estados de Crisis Final (slot_sof_final_crisis_state)
SOF_CRISIS_DORMANT = 0
SOF_CRISIS_WARNING = 1
SOF_CRISIS_ACTIVE = 2
SOF_CRISIS_DESPERATE = 3
SOF_CRISIS_VICTORY = 4
SOF_CRISIS_FALLBACK = 5

# Fases de Crisis Final (slot_sof_faction_crisis_phase)
SOF_CRISIS_PHASE_NONE = 0
SOF_CRISIS_PHASE_HERALD = 1
SOF_CRISIS_PHASE_INVASION = 2
SOF_CRISIS_PHASE_COUNTER = 3
SOF_CRISIS_PHASE_RESOLVED = 4

# Contramedidas de Crisis Final
SOF_CRISIS_ACTION_MILITARY = 1
SOF_CRISIS_ACTION_DIPLOMATIC = 2
SOF_CRISIS_ACTION_LOGISTICS = 3

# IDs de manuscritos iluminados / crónicas y cinemáticas 3D in-engine (1..10)
SOF_CHRONICLE_ACT_I = 1
SOF_CHRONICLE_ACT_II = 2
SOF_CHRONICLE_ACT_III = 3
SOF_CHRONICLE_ACT_IV = 4
SOF_CHRONICLE_CRISIS_DAWN = 5
SOF_CHRONICLE_CRISIS_CLIMAX = 6
SOF_CHRONICLE_EPILOGUE_MILITARY = 7
SOF_CHRONICLE_EPILOGUE_ECONOMIC = 8
SOF_CHRONICLE_EPILOGUE_DIPLOMATIC = 9
SOF_CHRONICLE_EPILOGUE_LEGACY = 10

# Situaciones musicales dinámicas por Acto / Crisis (slot_sof_faction_music_situation_id)
SOF_MUSIC_ACT_I_PILGRIM = 1
SOF_MUSIC_ACT_II_RISE = 2
SOF_MUSIC_ACT_III_WAR = 3
SOF_MUSIC_ACT_IV_RECKONING = 4
SOF_MUSIC_CRISIS_SIEGE = 5
SOF_MUSIC_VICTORY_EPILOGUE = 6

# Ganchos opcionales de voz .ogg (ElevenLabs — preparados sin exigir archivos aún)
SOF_VOICE_NONE = 0
SOF_VOICE_ACT_I_INTRO = 1
SOF_VOICE_ACT_II_BANNER = 2
SOF_VOICE_ACT_III_CROWN = 3
SOF_VOICE_ACT_IV_CRISIS = 4
SOF_VOICE_CRISIS_CALL_TO_ARMS = 5
SOF_VOICE_EPILOGUE_VICTORY = 6

# ---------------------------------------------------------------------------
# Constantes simbólicas de Spec #12 (DLC Sangre, Honor y Legado de Outremer)
# ---------------------------------------------------------------------------
# #151 Guardia Juramentada y Loadouts
SOF_SWORN_DOCTRINE_NONE = 0
SOF_SWORN_DOCTRINE_PROTECT = 1
SOF_SWORN_DOCTRINE_AVENGE = 2

SOF_LOADOUT_HEAVY_FIELD = 1
SOF_LOADOUT_SIEGE_ASSAULT = 2
SOF_LOADOUT_DESERT_LIGHT = 3

# #152 Eventos heroicos en vivo
SOF_HEROIC_EVENT_NONE = 0
SOF_HEROIC_EVENT_KING_FALLEN = 1
SOF_HEROIC_EVENT_BREACH_DUEL = 2
SOF_HEROIC_EVENT_DESPERATE_CHARGE = 3

# #154 Grandes Reliquias Sagradas (1..6 mapeadas a itm_sof_pool_relic_01..06)
SOF_RELIC_NONE = 0
SOF_RELIC_TRUE_CROSS = 1
SOF_RELIC_BANNER_OF_PROPHET = 2
SOF_RELIC_HOLY_LANCE = 3
SOF_RELIC_SWORD_OF_KHALID = 4
SOF_RELIC_RELIQUARY_ST_GEORGE = 5
SOF_RELIC_MANTLE_OF_DAMASCUS = 6

# #157 Guerra psicológica en asedios
SOF_PSYWAR_NAQQARA_DRUMS = 1
SOF_PSYWAR_SAFE_CONDUCT_ARROWS = 2
SOF_PSYWAR_TERROR_PROCLAMATION = 3

# #160 Votos solemnes de Cruzada / Nadr
SOF_VOW_NONE = 0
SOF_VOW_CONQUER_FORTRESS = 1
SOF_VOW_LIBERATE_CAPTIVE = 2
SOF_VOW_PILGRIMAGE_JERUSALEM = 3
SOF_VOW_DEFEAT_RIVAL = 4

# #162 Infiltración urbana real (disfraces y operaciones)
SOF_INFIL_COVER_NONE = 0
SOF_INFIL_COVER_PILGRIM = 1
SOF_INFIL_COVER_MERCHANT = 2
SOF_INFIL_COVER_MINSTREL = 3

SOF_INFIL_OP_BRIBE_GUARD = 1
SOF_INFIL_OP_SABOTAGE_CISTERN = 2
SOF_INFIL_OP_EXTRACT_INTEL = 3

# #163 Medicina de campaña, heridas persistentes y Orden de San Lázaro
SOF_WOUND_NONE = 0
SOF_WOUND_LIGHT_CUT = 1
SOF_WOUND_DEEP_INFECTION = 2
SOF_WOUND_HEAT_FEVER = 3
SOF_WOUND_LEPROSY_MARK = 4

# #164 Motines pos-asedio y disciplina de saqueo
SOF_MUTINY_PAY_GOLD = 1
SOF_MUTINY_IRON_DISCIPLINE = 2
SOF_MUTINY_HONORABLE_SHARE = 3

# #166 Regla de Orden Militar / Hermandad Ribat propia
SOF_ORDER_RULE_NONE = 0
SOF_ORDER_RULE_HOSPITALLER = 1
SOF_ORDER_RULE_DESERT_CAVALRY = 2
SOF_ORDER_RULE_SIEGE_ENGINEERS = 3

# #168 Disciplinas del Gran Torneo Internacional Furusiya
SOF_FURUSIYA_JOUST = 1
SOF_FURUSIYA_QABAQ = 2
SOF_FURUSIYA_GRAND_MELEE = 3

# #170 5 Maravillas Históricas de Tierra Santa (ID 1..5 y bitmask de bonos)
SOF_WONDER_NONE = 0
SOF_WONDER_ACRE_CHAIN_HARBOR = 1
SOF_WONDER_JERUSALEM_HOSPITAL = 2
SOF_WONDER_DAMASCUS_BIMARISTAN = 3
SOF_WONDER_ALEXANDRIA_PHAROS = 4
SOF_WONDER_KRAK_TRIPLE_WALL = 5

SOF_WONDER_BIT_ACRE = 1
SOF_WONDER_BIT_JERUSALEM = 2
SOF_WONDER_BIT_DAMASCUS = 4
SOF_WONDER_BIT_ALEXANDRIA = 8
SOF_WONDER_BIT_KRAK = 16


