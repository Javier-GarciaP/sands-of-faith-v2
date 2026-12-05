# -*- coding: utf-8 -*-
"""Módulo de Progresión en 4 Actos, 4 Vías de Victoria, Crisis Final y Cinemáticas (Spec #11).

Contiene la lógica desacoplada de UI para:
  - Selector Campaña Narrativa vs. Modo Sandbox (en Sandbox desactiva vencimientos
    obligatorios de Crisis Final manteniendo Actos, hitos y victorias opcionales).
  - Progresión automática en 4 Actos (Acto I–IV) por renombre, rango social
    (slot_sof_player_rank), feudos propios, riqueza y días de campaña, con
    recompensas únicas y eventos de transición.
  - 4 Vías de Victoria (Militar, Económica, Diplomática, Legado/Dinastía) calculadas
    en 0..100 (slot_sof_victory_* 281–284) leyendo slots reales de Specs #3–#9.
  - Crisis Final (coalición/invasión decisiva por Jerusalén o el Levante al entrar
    en Acto IV o superar umbral de victoria), contramedidas y resolución/epílogo.
  - Manuscritos iluminados / cinemáticas 3D in-engine, cola de rumores vivos en
    tabernas y campamento, selector de situación musical por Acto/Crisis y ganchos
    preparados para la futura capa opcional de voces .ogg (ElevenLabs).

Prohibido importar module_* o tocar module_presentations.py.
Toda interacción externa se expone mediante script_sof_campaign_get_* y
script_sof_campaign_do_* para su integración en las Pantallas Maestras 2 y 5 (Spec #10).
"""

from header_common import *
from header_operations import *
from header_items import *
from header_parties import *
from header_skills import *
from header_game_menus import *
from header_dialogs import *
from header_music import *
from module_constants import *
from sof_constants import *


# ===========================================================================
# SCRIPTS DE CAMPAÑA, ACTOS, VICTORIA, CRISIS Y CINEMÁTICAS (SOF_CAMPAIGN_SCRIPTS)
# ===========================================================================
SOF_CAMPAIGN_SCRIPTS = [

  # -------------------------------------------------------------------------
  # 1. INICIALIZACIÓN DEL MUNDO (Spec #11)
  # -------------------------------------------------------------------------

  # script_sof_campaign_do_init_world
  # Inicializa Acto I, modo Narrativa por defecto, puntajes, Crisis, crónica y audio.
  ("sof_campaign_do_init_world",
  [
    (assign, ":pf", "fac_player_supporters_faction"),
    (faction_set_slot, ":pf", slot_sof_campaign_act, SOF_ACT_I_PILGRIM),
    (faction_set_slot, ":pf", slot_sof_victory_military_score, 0),
    (faction_set_slot, ":pf", slot_sof_victory_economic_score, 0),
    (faction_set_slot, ":pf", slot_sof_victory_diplomatic_score, 0),
    (faction_set_slot, ":pf", slot_sof_victory_legacy_score, 0),
    (faction_set_slot, ":pf", slot_sof_final_crisis_state, SOF_CRISIS_DORMANT),
    (faction_set_slot, ":pf", slot_sof_faction_campaign_mode, SOF_CAMPAIGN_MODE_NARRATIVE),
    (faction_set_slot, ":pf", slot_sof_faction_act_rewards_mask, 1),
    (faction_set_slot, ":pf", slot_sof_faction_crisis_phase, SOF_CRISIS_PHASE_NONE),
    (faction_set_slot, ":pf", slot_sof_faction_crisis_start_day, 0),
    (faction_set_slot, ":pf", slot_sof_faction_crisis_deadline_day, 0),
    (faction_set_slot, ":pf", slot_sof_faction_crisis_strength, 0),
    (faction_set_slot, ":pf", slot_sof_faction_crisis_target_center, "p_town_6"),
    (faction_set_slot, ":pf", slot_sof_faction_victory_achieved_type, SOF_VICTORY_NONE),
    (faction_set_slot, ":pf", slot_sof_faction_victory_achieved_day, 0),
    (faction_set_slot, ":pf", slot_sof_faction_chronicle_entries_mask, 1),
    (faction_set_slot, ":pf", slot_sof_faction_last_chronicle_id, SOF_CHRONICLE_ACT_I),
    (faction_set_slot, ":pf", slot_sof_faction_rumor_queue_index, 0),
    (faction_set_slot, ":pf", slot_sof_faction_music_situation_id, SOF_MUSIC_ACT_I_PILGRIM),
    (faction_set_slot, ":pf", slot_sof_faction_voice_hook_id, SOF_VOICE_ACT_I_INTRO),

    # Si el jugador comenzó con un inicio rápido ($jugador_rey > 0), recalcular de inmediato
    (call_script, "script_sof_campaign_do_recalculate_scores"),
    (call_script, "script_sof_campaign_do_update_music", 0),
  ]),

  # -------------------------------------------------------------------------
  # 2. CONSULTAS API (script_sof_campaign_get_*)
  # -------------------------------------------------------------------------

  # script_sof_campaign_get_overview
  # Resumen general de campaña para Pantalla 2 (píldora del Mapa) y Pantalla 5.
  # Output:
  #   reg0 = act (1..4)
  #   reg1 = campaign_mode (0=Narrativa, 1=Sandbox)
  #   reg2 = crisis_state (0..5)
  #   reg3 = crisis_phase (0..4)
  #   reg4 = victory_achieved_type (0..4)
  #   reg5 = current_day
  #   s0   = nombre del Acto actual
  #   s1   = etiqueta de modo (Narrativa / Sandbox)
  #   s2   = resumen breve para píldora del mapa
  ("sof_campaign_get_overview",
  [
    (assign, ":pf", "fac_player_supporters_faction"),
    (faction_get_slot, ":act", ":pf", slot_sof_campaign_act),
    (try_begin),
      (le, ":act", 0),
      (assign, ":act", SOF_ACT_I_PILGRIM),
      (faction_set_slot, ":pf", slot_sof_campaign_act, ":act"),
    (end_try),
    (faction_get_slot, ":mode", ":pf", slot_sof_faction_campaign_mode),
    (faction_get_slot, ":crisis", ":pf", slot_sof_final_crisis_state),
    (faction_get_slot, ":phase", ":pf", slot_sof_faction_crisis_phase),
    (faction_get_slot, ":vic_type", ":pf", slot_sof_faction_victory_achieved_type),
    (store_current_day, ":day"),

    (try_begin),
      (eq, ":act", SOF_ACT_I_PILGRIM),
      (str_store_string, s0, "@Acto I: El Camino del Peregrino"),
    (else_try),
      (eq, ":act", SOF_ACT_II_BANNER),
      (str_store_string, s0, "@Acto II: Estandartes en el Levante"),
    (else_try),
      (eq, ":act", SOF_ACT_III_CROWN),
      (str_store_string, s0, "@Acto III: Tronos de Arena y Sangre"),
    (else_try),
      (str_store_string, s0, "@Acto IV: El Juicio de Tierra Santa"),
    (end_try),

    (try_begin),
      (eq, ":mode", SOF_CAMPAIGN_MODE_SANDBOX),
      (str_store_string, s1, "@Sandbox"),
    (else_try),
      (str_store_string, s1, "@Narrativa"),
    (end_try),

    (assign, reg0, ":act"),
    (assign, reg1, ":mode"),
    (assign, reg2, ":crisis"),
    (assign, reg3, ":phase"),
    (assign, reg4, ":vic_type"),
    (assign, reg5, ":day"),
    (str_store_string, s2, "@{s0} | {s1} | Dia {reg5}"),
  ]),

  # script_sof_campaign_get_victory_scores
  # Devuelve los 4 puntajes de victoria (0..100) y la vía dominante para Pantalla 5.
  # Output:
  #   reg0 = military_score (0..100)
  #   reg1 = economic_score (0..100)
  #   reg2 = diplomatic_score (0..100)
  #   reg3 = legacy_score (0..100)
  #   reg4 = dominant_path (1..4)
  #   reg5 = max_score (0..100)
  #   reg6 = victory_achieved_type (0..4)
  #   s0   = resumen compacto para pestaña Victoria
  ("sof_campaign_get_victory_scores",
  [
    (assign, ":pf", "fac_player_supporters_faction"),
    (faction_get_slot, ":mil", ":pf", slot_sof_victory_military_score),
    (faction_get_slot, ":eco", ":pf", slot_sof_victory_economic_score),
    (faction_get_slot, ":dip", ":pf", slot_sof_victory_diplomatic_score),
    (faction_get_slot, ":leg", ":pf", slot_sof_victory_legacy_score),
    (faction_get_slot, ":achieved", ":pf", slot_sof_faction_victory_achieved_type),

    (assign, ":dom", SOF_VICTORY_MILITARY),
    (assign, ":best", ":mil"),
    (try_begin),
      (gt, ":eco", ":best"),
      (assign, ":best", ":eco"),
      (assign, ":dom", SOF_VICTORY_ECONOMIC),
    (end_try),
    (try_begin),
      (gt, ":dip", ":best"),
      (assign, ":best", ":dip"),
      (assign, ":dom", SOF_VICTORY_DIPLOMATIC),
    (end_try),
    (try_begin),
      (gt, ":leg", ":best"),
      (assign, ":best", ":leg"),
      (assign, ":dom", SOF_VICTORY_LEGACY),
    (end_try),

    (assign, reg0, ":mil"),
    (assign, reg1, ":eco"),
    (assign, reg2, ":dip"),
    (assign, reg3, ":leg"),
    (assign, reg4, ":dom"),
    (assign, reg5, ":best"),
    (assign, reg6, ":achieved"),
    (str_store_string, s0, "@Militar {reg0}% | Economica {reg1}% | Diplomatica {reg2}% | Legado {reg3}%"),
  ]),

  # script_sof_campaign_get_act_requirements
  # Consulta los requisitos para alcanzar un Acto objetivo (2..4).
  # Input: param1 = target_act (2..4)
  # Output:
  #   reg0 = meets_requirements (0/1)
  #   reg1 = current_renown
  #   reg2 = req_renown
  #   reg3 = current_rank
  #   reg4 = req_rank
  #   reg5 = owned_centers
  #   s0   = resumen legible de requisitos
  ("sof_campaign_get_act_requirements",
  [
    (store_script_param, ":target_act", 1),
    (troop_get_slot, ":renown", "trp_player", 7),
    (troop_get_slot, ":rank", "trp_player", slot_sof_player_rank),
    (store_current_day, ":day"),
    (store_troop_gold, ":gold", "trp_player"),
    (troop_get_slot, ":bank", "trp_player", slot_sof_bank_deposit),
    (troop_get_slot, ":hawala", "trp_player", slot_sof_hawala_balance),
    (store_add, ":wealth", ":gold", ":bank"),
    (val_add, ":wealth", ":hawala"),

    (assign, ":owned", 0),
    (try_for_range, ":center_no", "p_town_1", "p_salt_mine"),
      (party_slot_eq, ":center_no", 7, "trp_player"),
      (val_add, ":owned", 1),
    (end_try),

    (call_script, "script_sof_campaign_get_victory_scores"),
    (assign, ":max_score", reg5),

    (assign, ":meets", 0),
    (assign, ":req_renown", 150),
    (assign, ":req_rank", SOF_RANK_SERGEANT),

    (try_begin),
      (eq, ":target_act", SOF_ACT_II_BANNER),
      (assign, ":req_renown", 150),
      (assign, ":req_rank", SOF_RANK_SERGEANT),
      (str_store_string, s0, "@Acto II: Rango >= 2, Renombre >= 150, Riqueza >= 15.000d o Dia >= 30"),
      (try_begin),
        (this_or_next|ge, ":rank", SOF_RANK_SERGEANT),
        (this_or_next|ge, ":renown", 150),
        (this_or_next|ge, ":wealth", 15000),
        (ge, ":day", 30),
        (assign, ":meets", 1),
      (end_try),
    (else_try),
      (eq, ":target_act", SOF_ACT_III_CROWN),
      (assign, ":req_renown", 450),
      (assign, ":req_rank", SOF_RANK_BARON),
      (str_store_string, s0, "@Acto III: Rango >= 4, >= 1 feudo, Renombre >= 450, Victoria >= 45% o Dia >= 120"),
      (try_begin),
        (this_or_next|ge, ":rank", SOF_RANK_BARON),
        (this_or_next|ge, ":owned", 1),
        (this_or_next|ge, ":renown", 450),
        (this_or_next|ge, ":max_score", 45),
        (ge, ":day", 120),
        (assign, ":meets", 1),
      (end_try),
    (else_try),
      (assign, ":req_renown", 900),
      (assign, ":req_rank", SOF_RANK_ROYAL_OFFICER),
      (str_store_string, s0, "@Acto IV: Rango >= 5, >= 3 feudos, Renombre >= 900, Victoria >= 70% o Dia >= 240"),
      (try_begin),
        (this_or_next|ge, ":rank", SOF_RANK_ROYAL_OFFICER),
        (this_or_next|ge, ":owned", 3),
        (this_or_next|ge, ":renown", 900),
        (this_or_next|ge, ":max_score", 70),
        (ge, ":day", 240),
        (assign, ":meets", 1),
      (end_try),
    (end_try),

    (assign, reg0, ":meets"),
    (assign, reg1, ":renown"),
    (assign, reg2, ":req_renown"),
    (assign, reg3, ":rank"),
    (assign, reg4, ":req_rank"),
    (assign, reg5, ":owned"),
  ]),

  # script_sof_campaign_get_crisis_status
  # Consulta el estado completo de la Crisis Final.
  # Output:
  #   reg0 = crisis_state (0..5)
  #   reg1 = crisis_phase (0..4)
  #   reg2 = crisis_strength (0..100)
  #   reg3 = days_left (0 si inactiva o Sandbox)
  #   reg4 = target_center (ej. p_town_6 Jerusalén)
  #   reg5 = sandbox_flag (0/1)
  #   s0   = título del estado de Crisis
  #   s1   = resumen corto de estado
  ("sof_campaign_get_crisis_status",
  [
    (assign, ":pf", "fac_player_supporters_faction"),
    (faction_get_slot, ":state", ":pf", slot_sof_final_crisis_state),
    (faction_get_slot, ":phase", ":pf", slot_sof_faction_crisis_phase),
    (faction_get_slot, ":strength", ":pf", slot_sof_faction_crisis_strength),
    (faction_get_slot, ":deadline", ":pf", slot_sof_faction_crisis_deadline_day),
    (faction_get_slot, ":target", ":pf", slot_sof_faction_crisis_target_center),
    (faction_get_slot, ":mode", ":pf", slot_sof_faction_campaign_mode),
    (store_current_day, ":day"),

    (try_begin),
      (le, ":target", 0),
      (assign, ":target", "p_town_6"),
    (end_try),
    (str_store_party_name, s3, ":target"),

    (assign, ":days_left", 0),
    (try_begin),
      (eq, ":mode", SOF_CAMPAIGN_MODE_NARRATIVE),
      (gt, ":deadline", ":day"),
      (store_sub, ":days_left", ":deadline", ":day"),
    (end_try),

    (try_begin),
      (eq, ":state", SOF_CRISIS_DORMANT),
      (str_store_string, s0, "@Latente"),
      (str_store_string, s1, "@Sin coalicion invasora activa (se despierta en Acto IV o >= 75% Victoria)."),
    (else_try),
      (eq, ":state", SOF_CRISIS_WARNING),
      (str_store_string, s0, "@Heraldo de Coalicion"),
      (str_store_string, s1, "@Las potencias rivales se agrupan para marchar sobre {s3}."),
    (else_try),
      (eq, ":state", SOF_CRISIS_ACTIVE),
      (str_store_string, s0, "@Invasion en Curso"),
      (assign, reg2, ":strength"),
      (assign, reg3, ":days_left"),
      (str_store_string, s1, "@Coalicion sobre {s3} | Fuerza {reg2}% | Plazo {reg3} dias."),
    (else_try),
      (eq, ":state", SOF_CRISIS_DESPERATE),
      (str_store_string, s0, "@Asedio Decisivo"),
      (assign, reg2, ":strength"),
      (assign, reg3, ":days_left"),
      (str_store_string, s1, "@Asalto final por {s3} | Fuerza {reg2}% | Plazo {reg3} dias."),
    (else_try),
      (eq, ":state", SOF_CRISIS_VICTORY),
      (str_store_string, s0, "@Coalicion Quebrada"),
      (str_store_string, s1, "@Has resistido la Crisis Final en {s3}. Puedes reclamar tu Epilogo."),
    (else_try),
      (str_store_string, s0, "@Tregua Forzada"),
      (str_store_string, s1, "@La Crisis sobre {s3} concluyo sin vencimiento fatal; la campana continua."),
    (end_try),

    (assign, reg0, ":state"),
    (assign, reg1, ":phase"),
    (assign, reg2, ":strength"),
    (assign, reg3, ":days_left"),
    (assign, reg4, ":target"),
    (assign, reg5, ":mode"),
  ]),

  # script_sof_campaign_get_chronicle_entry
  # Devuelve título, texto iluminado breve y metadato de escena 3D in-engine.
  # Input: param1 = chronicle_id (1..10)
  # Output:
  #   reg0 = unlocked (0/1)
  #   reg1 = voice_hook_id (0..6)
  #   reg2 = chronicle_entries_mask
  #   s0   = título del manuscrito
  #   s1   = texto iluminado breve (1-2 líneas)
  #   s2   = escena/cámara 3D in-engine sugerida
  ("sof_campaign_get_chronicle_entry",
  [
    (store_script_param, ":cid", 1),
    (assign, ":pf", "fac_player_supporters_faction"),
    (faction_get_slot, ":mask", ":pf", slot_sof_faction_chronicle_entries_mask),

    # Calcular bit = 1 << (cid - 1) mediante multiplicación segura en Warband
    (assign, ":bit", 1),
    (store_sub, ":shifts", ":cid", 1),
    (try_for_range, ":unused", 0, ":shifts"),
      (val_mul, ":bit", 2),
    (end_try),
    (assign, ":unlocked", 0),
    (try_begin),
      (ge, ":cid", 1),
      (le, ":cid", 10),
      (store_and, ":chk", ":mask", ":bit"),
      (gt, ":chk", 0),
      (assign, ":unlocked", 1),
    (end_try),

    (assign, ":voice", SOF_VOICE_NONE),
    (try_begin),
      (eq, ":cid", SOF_CHRONICLE_ACT_I),
      (assign, ":voice", SOF_VOICE_ACT_I_INTRO),
      (str_store_string, s0, "@Folio I: Cenizas y Camino del Peregrino"),
      (str_store_string, s1, "@Sin linaje ni castillo, llegas a Tierra Santa entre caravanas, espadas y fe."),
      (str_store_string, s2, "@cam_3d:caravana_puerto_acre"),
    (else_try),
      (eq, ":cid", SOF_CHRONICLE_ACT_II),
      (assign, ":voice", SOF_VOICE_ACT_II_BANNER),
      (str_store_string, s0, "@Folio II: Estandartes en el Levante"),
      (str_store_string, s1, "@Tu nombre corre por zocos y fortalezas; ya no eres un peregrino anonimo."),
      (str_store_string, s2, "@cam_3d:campamento_estandarte_alba"),
    (else_try),
      (eq, ":cid", SOF_CHRONICLE_ACT_III),
      (assign, ":voice", SOF_VOICE_ACT_III_CROWN),
      (str_store_string, s0, "@Folio III: Tronos de Arena y Sangre"),
      (str_store_string, s1, "@Reyes, emires y maestres miden tu sombra en la corte y en el campo."),
      (str_store_string, s2, "@cam_3d:corte_jerusalen_trono"),
    (else_try),
      (eq, ":cid", SOF_CHRONICLE_ACT_IV),
      (assign, ":voice", SOF_VOICE_ACT_IV_CRISIS),
      (str_store_string, s0, "@Folio IV: El Juicio de Tierra Santa"),
      (str_store_string, s1, "@El equilibrio del Levante se quiebra; tu ascenso convoca la tormenta final."),
      (str_store_string, s2, "@cam_3d:murallas_jerusalen_ocaso"),
    (else_try),
      (eq, ":cid", SOF_CHRONICLE_CRISIS_DAWN),
      (assign, ":voice", SOF_VOICE_CRISIS_CALL_TO_ARMS),
      (str_store_string, s0, "@Folio V: Llamada a las Armas"),
      (str_store_string, s1, "@Una gran coalicion avanza hacia el corazon del Levante para detenerte."),
      (str_store_string, s2, "@cam_3d:ejercito_coalicion_desierto"),
    (else_try),
      (eq, ":cid", SOF_CHRONICLE_CRISIS_CLIMAX),
      (assign, ":voice", SOF_VOICE_CRISIS_CALL_TO_ARMS),
      (str_store_string, s0, "@Folio VI: La Hora Decisiva"),
      (str_store_string, s1, "@Las trompetas suenan al pie de las murallas; la historia se decide hoy."),
      (str_store_string, s2, "@cam_3d:asedio_nocturno_antorchas"),
    (else_try),
      (eq, ":cid", SOF_CHRONICLE_EPILOGUE_MILITARY),
      (assign, ":voice", SOF_VOICE_EPILOGUE_VICTORY),
      (str_store_string, s0, "@Epilogo: Espada y Corona del Levante"),
      (str_store_string, s1, "@Tus estandartes ondean sobre las fortalezas clave; nadie osa desafiar tu paz armada."),
      (str_store_string, s2, "@cam_3d:desfile_victoria_jerusalen"),
    (else_try),
      (eq, ":cid", SOF_CHRONICLE_EPILOGUE_ECONOMIC),
      (assign, ":voice", SOF_VOICE_EPILOGUE_VICTORY),
      (str_store_string, s0, "@Epilogo: Principe Mercader de Outremer"),
      (str_store_string, s1, "@Banca, fondacos y caravanas responden a tu sello; el oro limpio gobierna el mar."),
      (str_store_string, s2, "@cam_3d:puerto_acre_flota_mercante"),
    (else_try),
      (eq, ":cid", SOF_CHRONICLE_EPILOGUE_DIPLOMATIC),
      (assign, ":voice", SOF_VOICE_EPILOGUE_VICTORY),
      (str_store_string, s0, "@Epilogo: Arbitro de la Gran Hudna"),
      (str_store_string, s1, "@Reinos y sultanes acatan tus tratados; la paz del Levante lleva tu firma."),
      (str_store_string, s2, "@cam_3d:consejo_paz_embajadores"),
    (else_try),
      (assign, ":voice", SOF_VOICE_EPILOGUE_VICTORY),
      (str_store_string, s0, "@Epilogo: Sangre, Linaje y Cronica Eterna"),
      (str_store_string, s1, "@Tu casa y tus tratados perduran por generaciones en la memoria de Tierra Santa."),
      (str_store_string, s2, "@cam_3d:scriptorium_salon_dinastia"),
    (end_try),

    (assign, reg0, ":unlocked"),
    (assign, reg1, ":voice"),
    (assign, reg2, ":mask"),
  ]),

  # script_sof_campaign_get_living_rumor
  # Devuelve un rumor vivo contextual para tabernas o campamento según Acto/Crisis.
  # Input: param1 = source_type (0=campamento, 1=taberna)
  # Output:
  #   reg0 = rumor_index
  #   reg1 = current_act
  #   reg2 = crisis_state
  #   s0   = texto del rumor vivo
  ("sof_campaign_get_living_rumor",
  [
    (store_script_param, ":src_type", 1),
    (assign, ":pf", "fac_player_supporters_faction"),
    (faction_get_slot, ":act", ":pf", slot_sof_campaign_act),
    (faction_get_slot, ":crisis", ":pf", slot_sof_final_crisis_state),
    (faction_get_slot, ":ridx", ":pf", slot_sof_faction_rumor_queue_index),
    (faction_get_slot, ":target", ":pf", slot_sof_faction_crisis_target_center),
    (try_begin),
      (le, ":target", 0),
      (assign, ":target", "p_town_6"),
    (end_try),
    (str_store_party_name, s3, ":target"),

    (store_mod, ":slot_mod", ":ridx", 4),
    (try_begin),
      (this_or_next|eq, ":crisis", SOF_CRISIS_ACTIVE),
      (eq, ":crisis", SOF_CRISIS_DESPERATE),
      (try_begin),
        (eq, ":slot_mod", 0),
        (str_store_string, s0, "@Los mercaderes huyen del camino de {s3}: dicen que las huestes de la coalicion ya levantan tiendas."),
      (else_try),
        (eq, ":slot_mod", 1),
        (str_store_string, s0, "@En los muelles susurran que si {s3} resiste esta estacion, la coalicion se deshara por falta de paga."),
      (else_try),
        (str_store_string, s0, "@Los exploradores cuentan fogatas en el horizonte: toda Tierra Santa espera el desenlace de la Crisis."),
      (end_try),
    (else_try),
      (eq, ":act", SOF_ACT_I_PILGRIM),
      (try_begin),
        (eq, ":slot_mod", 0),
        (str_store_string, s0, "@Dicen que un aventurero prudente hace mas fortuna escoltando peregrinos que saqueando aldeas."),
      (else_try),
        (eq, ":slot_mod", 1),
        (str_store_string, s0, "@Los cambistas de Acre y Damasco buscan hombres fiables para abrir letras de cambio y caravanas."),
      (else_try),
        (str_store_string, s0, "@Quien brilla en los torneos reales suele ganarse un fief de bourse antes de que acabe el verano."),
      (end_try),
    (else_try),
      (eq, ":act", SOF_ACT_II_BANNER),
      (try_begin),
        (eq, ":slot_mod", 0),
        (str_store_string, s0, "@En las cortes ya preguntan bajo que estandarte luchara tu compania cuando estalle la proxima guerra."),
      (else_try),
        (eq, ":slot_mod", 1),
        (str_store_string, s0, "@Los senescales buscan aliados que protejan aldeas y caminos en lugar de quemar cosechas."),
      (else_try),
        (str_store_string, s0, "@Un buen consejero y un par de capitanes leales valen hoy mas que diez barones envidiosos."),
      (end_try),
    (else_try),
      (eq, ":act", SOF_ACT_III_CROWN),
      (try_begin),
        (eq, ":slot_mod", 0),
        (str_store_string, s0, "@Los cronistas dicen que tu casa rivaliza ya con las viejas dinastias de Jerusalen y Damasco."),
      (else_try),
        (eq, ":slot_mod", 1),
        (str_store_string, s0, "@Tanto los Templarios como los emires vigilan tus embajadas; temen que inclines la balanza del Levante."),
      (else_try),
        (str_store_string, s0, "@Se murmura en las tabernas que los reyes preparan una liga contra quien ose alzarse demasiado alto."),
      (end_try),
    (else_try),
      (try_begin),
        (eq, ":src_type", 1),
        (str_store_string, s0, "@Aqui en la taberna nadie habla de otra cosa: el destino de Tierra Santa esta en tus manos."),
      (else_try),
        (str_store_string, s0, "@Tus exploradores confirman que el Levante entero aguarda tu victoria definitiva o tu caida."),
      (end_try),
    (end_try),

    (assign, reg0, ":ridx"),
    (assign, reg1, ":act"),
    (assign, reg2, ":crisis"),
  ]),

  # script_sof_campaign_get_audio_state
  # Devuelve la situación musical activa y el último gancho de voz .ogg (ElevenLabs).
  # Output:
  #   reg0 = music_situation_id (1..6)
  #   reg1 = last_voice_hook_id (0..6)
  #   s0   = descripción de situación musical
  #   s1   = nombre lógico del archivo .ogg de voz opcional
  ("sof_campaign_get_audio_state",
  [
    (assign, ":pf", "fac_player_supporters_faction"),
    (faction_get_slot, ":msit", ":pf", slot_sof_faction_music_situation_id),
    (faction_get_slot, ":vhook", ":pf", slot_sof_faction_voice_hook_id),

    (try_begin),
      (eq, ":msit", SOF_MUSIC_ACT_I_PILGRIM),
      (str_store_string, s0, "@Viaje del Peregrino (track_to_jerusalem)"),
    (else_try),
      (eq, ":msit", SOF_MUSIC_ACT_II_RISE),
      (str_store_string, s0, "@Ascenso en el Levante (track_ibelin)"),
    (else_try),
      (eq, ":msit", SOF_MUSIC_ACT_III_WAR),
      (str_store_string, s0, "@Guerra de Estandartes (track_crusaders)"),
    (else_try),
      (eq, ":msit", SOF_MUSIC_ACT_IV_RECKONING),
      (str_store_string, s0, "@Juicio de Tierra Santa (track_against_the_rock)"),
    (else_try),
      (eq, ":msit", SOF_MUSIC_CRISIS_SIEGE),
      (str_store_string, s0, "@Crisis Final (track_battle_for_kerak)"),
    (else_try),
      (str_store_string, s0, "@Epilogo y Victoria (track_victory)"),
    (end_try),

    (try_begin),
      (eq, ":vhook", SOF_VOICE_ACT_I_INTRO),
      (str_store_string, s1, "@sof_voice_act_1_intro.ogg"),
    (else_try),
      (eq, ":vhook", SOF_VOICE_ACT_II_BANNER),
      (str_store_string, s1, "@sof_voice_act_2_banner.ogg"),
    (else_try),
      (eq, ":vhook", SOF_VOICE_ACT_III_CROWN),
      (str_store_string, s1, "@sof_voice_act_3_crown.ogg"),
    (else_try),
      (eq, ":vhook", SOF_VOICE_ACT_IV_CRISIS),
      (str_store_string, s1, "@sof_voice_act_4_reckoning.ogg"),
    (else_try),
      (eq, ":vhook", SOF_VOICE_CRISIS_CALL_TO_ARMS),
      (str_store_string, s1, "@sof_voice_crisis_call.ogg"),
    (else_try),
      (eq, ":vhook", SOF_VOICE_EPILOGUE_VICTORY),
      (str_store_string, s1, "@sof_voice_epilogue_victory.ogg"),
    (else_try),
      (str_store_string, s1, "@ninguno"),
    (end_try),

    (assign, reg0, ":msit"),
    (assign, reg1, ":vhook"),
  ]),

  # -------------------------------------------------------------------------
  # 3. ACCIONES API (script_sof_campaign_do_*)
  # -------------------------------------------------------------------------

  # script_sof_campaign_do_set_mode
  # Alterna entre Campaña Narrativa (0) y Sandbox (1).
  # Input: param1 = mode (0=Narrativa, 1=Sandbox)
  # Output: reg0 = mode_applied, s0 = mensaje
  ("sof_campaign_do_set_mode",
  [
    (store_script_param, ":mode", 1),
    (assign, ":pf", "fac_player_supporters_faction"),
    (try_begin),
      (eq, ":mode", SOF_CAMPAIGN_MODE_SANDBOX),
      (faction_set_slot, ":pf", slot_sof_faction_campaign_mode, SOF_CAMPAIGN_MODE_SANDBOX),
      # En Sandbox se desactivan vencimientos obligatorios de Crisis Final
      (faction_set_slot, ":pf", slot_sof_faction_crisis_deadline_day, 0),
      (assign, reg0, SOF_CAMPAIGN_MODE_SANDBOX),
      (str_store_string, s0, "@Modo Sandbox activado: vencimientos obligatorios de Crisis desactivados."),
    (else_try),
      (faction_set_slot, ":pf", slot_sof_faction_campaign_mode, SOF_CAMPAIGN_MODE_NARRATIVE),
      (faction_get_slot, ":crisis", ":pf", slot_sof_final_crisis_state),
      (try_begin),
        (this_or_next|eq, ":crisis", SOF_CRISIS_ACTIVE),
        (eq, ":crisis", SOF_CRISIS_DESPERATE),
        (faction_get_slot, ":dl", ":pf", slot_sof_faction_crisis_deadline_day),
        (le, ":dl", 0),
        (store_current_day, ":day"),
        (store_add, ":new_dl", ":day", 45),
        (faction_set_slot, ":pf", slot_sof_faction_crisis_deadline_day, ":new_dl"),
      (end_try),
      (assign, reg0, SOF_CAMPAIGN_MODE_NARRATIVE),
      (str_store_string, s0, "@Modo Campana Narrativa activado: Actos I-IV y Crisis Final con plazos activos."),
    (end_try),
    (display_message, "@[Campana] {s0}"),
  ]),

  # script_sof_campaign_do_recalculate_scores
  # Calcula los puntajes reales (0..100) de las 4 Vías de Victoria leyendo Specs #3-#9.
  # Output: reg0..reg3 = mil, eco, dip, leg
  ("sof_campaign_do_recalculate_scores",
  [
    (assign, ":pf", "fac_player_supporters_faction"),
    (store_current_day, ":day"),
    (troop_get_slot, ":rank", "trp_player", slot_sof_player_rank),
    (troop_get_slot, ":renown", "trp_player", 7),

    # --- 1) VICTORIA MILITAR (0..100) ---
    (assign, ":mil_centers", 0),
    (assign, ":holds_jerusalem", 0),
    (try_for_range, ":cno", "p_town_1", "p_village_1"),
      (store_faction_of_party, ":cfac", ":cno"),
      (try_begin),
        (this_or_next|party_slot_eq, ":cno", 7, "trp_player"),
        (eq, ":cfac", ":pf"),
        (val_add, ":mil_centers", 1),
        (try_begin),
          (eq, ":cno", "p_town_6"),
          (assign, ":holds_jerusalem", 1),
        (end_try),
      (end_try),
    (end_try),
    (store_mul, ":mil_pts", ":mil_centers", 9),
    (try_begin),
      (eq, ":holds_jerusalem", 1),
      (val_add, ":mil_pts", 15),
    (end_try),
    (val_min, ":mil_pts", 45),

    (troop_get_slot, ":wins", "trp_player", slot_sof_battle_chronicle_wins),
    (store_mul, ":win_pts", ":wins", 2),
    (val_min, ":win_pts", 20),

    (store_mul, ":rank_mil", ":rank", 2),
    (try_begin),
      (ge, ":rank", SOF_RANK_BARON),
      (val_add, ":rank_mil", 3),
    (end_try),
    (val_min, ":rank_mil", 15),

    (store_div, ":ren_pts", ":renown", 50),
    (val_min, ":ren_pts", 20),

    (store_add, ":mil_score", ":mil_pts", ":win_pts"),
    (val_add, ":mil_score", ":rank_mil"),
    (val_add, ":mil_score", ":ren_pts"),
    (val_clamp, ":mil_score", 0, 101),
    (val_min, ":mil_score", 100),

    # --- 2) VICTORIA ECONÓMICA (0..100) ---
    (store_troop_gold, ":gold", "trp_player"),
    (troop_get_slot, ":bank_dep", "trp_player", slot_sof_bank_deposit),
    (troop_get_slot, ":hawala_bal", "trp_player", slot_sof_hawala_balance),
    (store_add, ":wealth", ":gold", ":bank_dep"),
    (val_add, ":wealth", ":hawala_bal"),
    (store_div, ":wealth_pts", ":wealth", 1500),
    (val_clamp, ":wealth_pts", 0, 46),
    (val_min, ":wealth_pts", 45),

    (troop_get_slot, ":seal", "trp_player", slot_sof_merchant_seal_tier),
    (store_mul, ":seal_pts", ":seal", 5),
    (val_min, ":seal_pts", 15),

    (troop_get_slot, ":credit", "trp_player", slot_sof_credit_rating),
    (store_div, ":credit_pts", ":credit", 7),
    (val_clamp, ":credit_pts", 0, 16),
    (val_min, ":credit_pts", 15),

    (assign, ":asset_pts", 0),
    (try_for_range, ":tno", "p_town_1", "p_castle_1"),
      (party_get_slot, ":wh", ":tno", slot_sof_center_warehouse_tier),
      (party_get_slot, ":fd", ":tno", slot_sof_center_fondaco_owner),
      (party_get_slot, ":ws", ":tno", slot_sof_center_guild_workshop_tier),
      (try_begin),
        (gt, ":wh", 0),
        (val_add, ":asset_pts", 4),
      (end_try),
      (try_begin),
        (gt, ":fd", 0),
        (val_add, ":asset_pts", 4),
      (end_try),
      (try_begin),
        (gt, ":ws", 0),
        (val_add, ":asset_pts", 5),
      (end_try),
    (end_try),
    (val_min, ":asset_pts", 25),

    (store_add, ":eco_score", ":wealth_pts", ":seal_pts"),
    (val_add, ":eco_score", ":credit_pts"),
    (val_add, ":eco_score", ":asset_pts"),
    (val_clamp, ":eco_score", 0, 101),
    (val_min, ":eco_score", 100),

    # --- 3) VICTORIA DIPLOMÁTICA (0..100) ---
    (assign, ":pact_pts", 0),
    (assign, ":rel_pts", 0),
    (try_for_range, ":kfac", "fac_kingdom_1", "fac_kingdoms_end"),
      (faction_get_slot, ":ally", ":kfac", slot_sof_faction_alliance_target),
      (try_begin),
        (eq, ":ally", ":pf"),
        (val_add, ":pact_pts", 15),
      (end_try),
      (faction_get_slot, ":hudna", ":kfac", slot_sof_faction_hudna_until_day),
      (try_begin),
        (gt, ":hudna", ":day"),
        (val_add, ":pact_pts", 8),
      (end_try),
      (store_relation, ":frel", ":kfac", ":pf"),
      (try_begin),
        (ge, ":frel", 20),
        (val_add, ":rel_pts", 6),
      (end_try),
    (end_try),
    (val_min, ":pact_pts", 35),

    (faction_get_slot, ":waqf", ":pf", slot_sof_faction_waqf_patronage),
    (faction_get_slot, ":clergy", ":pf", slot_sof_faction_clergy_influence),
    (faction_get_slot, ":emb", ":pf", slot_sof_faction_embassy_flags),
    (store_mul, ":waqf_pts", ":waqf", 4),
    (val_add, ":rel_pts", ":waqf_pts"),
    (store_div, ":clergy_pts", ":clergy", 5),
    (val_add, ":rel_pts", ":clergy_pts"),
    (try_begin),
      (gt, ":emb", 0),
      (val_add, ":rel_pts", 10),
    (end_try),
    (val_clamp, ":rel_pts", 0, 41),
    (val_min, ":rel_pts", 40),

    (assign, ":honor_pts", 0),
    (try_begin),
      (gt, "$player_honor", 0),
      (store_div, ":honor_pts", "$player_honor", 2),
      (val_min, ":honor_pts", 25),
    (end_try),

    (store_add, ":dip_score", ":pact_pts", ":rel_pts"),
    (val_add, ":dip_score", ":honor_pts"),
    (val_clamp, ":dip_score", 0, 101),
    (val_min, ":dip_score", 100),

    # --- 4) VICTORIA DE LEGADO / DINASTÍA (0..100) ---
    (store_mul, ":leg_rank_pts", ":rank", 3),
    (val_min, ":leg_rank_pts", 20),

    (assign, ":leg_trait_pts", 0),
    (troop_get_slot, ":pleg", "trp_player", slot_sof_personal_legacy),
    (try_begin),
      (gt, ":pleg", 0),
      (val_add, ":leg_trait_pts", 15),
    (end_try),

    # Contar hitos de campaña (bits 1..128 en slot_sof_milestone_flags)
    (troop_get_slot, ":mmask", "trp_player", slot_sof_milestone_flags),
    (assign, ":m_pts", 0),
    (assign, ":bval", 1),
    (try_for_range, ":unused", 0, 8),
      (store_and, ":has_b", ":mmask", ":bval"),
      (try_begin),
        (gt, ":has_b", 0),
        (val_add, ":m_pts", 3),
      (end_try),
      (val_mul, ":bval", 2),
    (end_try),
    (val_min, ":m_pts", 20),

    # Contar tratados traducidos (bits 1..8 en slot_sof_scholar_treatise_flags)
    (troop_get_slot, ":tmask", "trp_player", slot_sof_scholar_treatise_flags),
    (assign, ":t_pts", 0),
    (assign, ":tb", 1),
    (try_for_range, ":unused", 0, 4),
      (store_and, ":has_t", ":tmask", ":tb"),
      (try_begin),
        (gt, ":has_t", 0),
        (val_add, ":t_pts", 4),
      (end_try),
      (val_mul, ":tb", 2),
    (end_try),
    (val_min, ":t_pts", 15),

    # Herederos activos (pool 16) o votos de Capítulo en Órdenes (fac_kingdom_4/5)
    (assign, ":dyn_pts", 0),
    (try_for_range, ":heir_trp", "trp_sof_pool_heir_01", "trp_sof_pool_chapter_knight_01"),
      (troop_get_slot, ":hpar", ":heir_trp", slot_sof_dynasty_parent_id),
      (try_begin),
        (eq, ":hpar", "trp_player"),
        (val_add, ":dyn_pts", 10),
        (troop_get_slot, ":hdes", ":heir_trp", slot_sof_heir_designated),
        (try_begin),
          (eq, ":hdes", 1),
          (val_add, ":dyn_pts", 5),
        (end_try),
      (end_try),
    (end_try),
    (faction_get_slot, ":cv4", "fac_kingdom_4", slot_sof_faction_chapter_votes),
    (faction_get_slot, ":cv5", "fac_kingdom_5", slot_sof_faction_chapter_votes),
    (store_add, ":cv_sum", ":cv4", ":cv5"),
    (store_mul, ":cv_pts", ":cv_sum", 3),
    (val_add, ":dyn_pts", ":cv_pts"),
    (val_min, ":dyn_pts", 30),

    (store_add, ":leg_score", ":leg_rank_pts", ":leg_trait_pts"),
    (val_add, ":leg_score", ":m_pts"),
    (val_add, ":leg_score", ":t_pts"),
    (val_add, ":leg_score", ":dyn_pts"),
    (val_clamp, ":leg_score", 0, 101),
    (val_min, ":leg_score", 100),

    # Persistir en faction slots 281..284
    (faction_set_slot, ":pf", slot_sof_victory_military_score, ":mil_score"),
    (faction_set_slot, ":pf", slot_sof_victory_economic_score, ":eco_score"),
    (faction_set_slot, ":pf", slot_sof_victory_diplomatic_score, ":dip_score"),
    (faction_set_slot, ":pf", slot_sof_victory_legacy_score, ":leg_score"),

    (assign, reg0, ":mil_score"),
    (assign, reg1, ":eco_score"),
    (assign, reg2, ":dip_score"),
    (assign, reg3, ":leg_score"),
  ]),

  # script_sof_campaign_do_evaluate_act_progression
  # Evalúa avance Acto I -> II -> III -> IV, entrega recompensas únicas y dispara eventos.
  # Output: reg0 = current_act (1..4), reg1 = advanced_flag (0/1)
  ("sof_campaign_do_evaluate_act_progression",
  [
    (assign, ":pf", "fac_player_supporters_faction"),
    (faction_get_slot, ":act", ":pf", slot_sof_campaign_act),
    (try_begin),
      (le, ":act", 0),
      (assign, ":act", SOF_ACT_I_PILGRIM),
      (faction_set_slot, ":pf", slot_sof_campaign_act, ":act"),
    (end_try),
    (faction_get_slot, ":rmask", ":pf", slot_sof_faction_act_rewards_mask),
    (assign, ":advanced", 0),

    # Evaluar Acto I -> II
    (try_begin),
      (eq, ":act", SOF_ACT_I_PILGRIM),
      (call_script, "script_sof_campaign_get_act_requirements", SOF_ACT_II_BANNER),
      (eq, reg0, 1),
      (assign, ":act", SOF_ACT_II_BANNER),
      (faction_set_slot, ":pf", slot_sof_campaign_act, ":act"),
      (assign, ":advanced", 1),
      (store_and, ":got2", ":rmask", 2),
      (try_begin),
        (eq, ":got2", 0),
        (val_or, ":rmask", 2),
        (faction_set_slot, ":pf", slot_sof_faction_act_rewards_mask, ":rmask"),
        (troop_add_gold, "trp_player", 1500),
        (call_script, "script_change_troop_renown", "trp_player", 25),
      (end_try),
      (call_script, "script_sof_campaign_do_trigger_chronicle", SOF_CHRONICLE_ACT_II, 1),
      (call_script, "script_sof_campaign_do_update_music", 1),
    (end_try),

    # Evaluar Acto II -> III
    (try_begin),
      (eq, ":act", SOF_ACT_II_BANNER),
      (call_script, "script_sof_campaign_get_act_requirements", SOF_ACT_III_CROWN),
      (eq, reg0, 1),
      (assign, ":act", SOF_ACT_III_CROWN),
      (faction_set_slot, ":pf", slot_sof_campaign_act, ":act"),
      (assign, ":advanced", 1),
      (store_and, ":got4", ":rmask", 4),
      (try_begin),
        (eq, ":got4", 0),
        (val_or, ":rmask", 4),
        (faction_set_slot, ":pf", slot_sof_faction_act_rewards_mask, ":rmask"),
        (troop_add_gold, "trp_player", 4000),
        (call_script, "script_change_troop_renown", "trp_player", 50),
      (end_try),
      (call_script, "script_sof_campaign_do_trigger_chronicle", SOF_CHRONICLE_ACT_III, 1),
      (call_script, "script_sof_campaign_do_update_music", 1),
    (end_try),

    # Evaluar Acto III -> IV
    (try_begin),
      (eq, ":act", SOF_ACT_III_CROWN),
      (call_script, "script_sof_campaign_get_act_requirements", SOF_ACT_IV_RECKONING),
      (eq, reg0, 1),
      (assign, ":act", SOF_ACT_IV_RECKONING),
      (faction_set_slot, ":pf", slot_sof_campaign_act, ":act"),
      (assign, ":advanced", 1),
      (store_and, ":got8", ":rmask", 8),
      (try_begin),
        (eq, ":got8", 0),
        (val_or, ":rmask", 8),
        (faction_set_slot, ":pf", slot_sof_faction_act_rewards_mask, ":rmask"),
        (troop_add_gold, "trp_player", 8000),
        (call_script, "script_change_troop_renown", "trp_player", 80),
      (end_try),
      (call_script, "script_sof_campaign_do_trigger_chronicle", SOF_CHRONICLE_ACT_IV, 1),
      (call_script, "script_sof_campaign_do_update_music", 1),
    (end_try),

    (assign, reg0, ":act"),
    (assign, reg1, ":advanced"),
  ]),

  # script_sof_campaign_do_trigger_crisis
  # Activa la Crisis Final (coalición decisiva por Jerusalén o capital del jugador).
  # Input: param1 = force_trigger (0=requiere Acto IV o score >= 75, 1=manual/evento)
  # Output: reg0 = success (0/1), s0 = mensaje
  ("sof_campaign_do_trigger_crisis",
  [
    (store_script_param, ":force", 1),
    (assign, ":pf", "fac_player_supporters_faction"),
    (faction_get_slot, ":state", ":pf", slot_sof_final_crisis_state),
    (faction_get_slot, ":act", ":pf", slot_sof_campaign_act),
    (faction_get_slot, ":mode", ":pf", slot_sof_faction_campaign_mode),
    (call_script, "script_sof_campaign_get_victory_scores"),
    (assign, ":max_score", reg5),

    (assign, reg0, 0),
    (try_begin),
      (neq, ":state", SOF_CRISIS_DORMANT),
      (neq, ":state", SOF_CRISIS_WARNING),
      (str_store_string, s0, "@La Crisis Final ya fue activada o resuelta."),
    (else_try),
      (eq, ":force", 0),
      (lt, ":act", SOF_ACT_IV_RECKONING),
      (lt, ":max_score", 75),
      (str_store_string, s0, "@Aun no se alcanza el Acto IV ni el umbral de 75% en ninguna Via de Victoria."),
    (else_try),
      # Elegir plaza objetivo: Jerusalén (p_town_6) por defecto, o primer centro propio si existe
      (assign, ":target", "p_town_6"),
      (try_for_range, ":cno", "p_town_1", "p_castle_1"),
        (party_slot_eq, ":cno", 7, "trp_player"),
        (eq, ":target", "p_town_6"),
        (assign, ":target", ":cno"),
      (end_try),
      (try_begin),
        (party_slot_eq, "p_town_6", 7, "trp_player"),
        (assign, ":target", "p_town_6"),
      (end_try),

      (store_current_day, ":day"),
      (faction_set_slot, ":pf", slot_sof_final_crisis_state, SOF_CRISIS_ACTIVE),
      (faction_set_slot, ":pf", slot_sof_faction_crisis_phase, SOF_CRISIS_PHASE_INVASION),
      (faction_set_slot, ":pf", slot_sof_faction_crisis_start_day, ":day"),
      (faction_set_slot, ":pf", slot_sof_faction_crisis_strength, 100),
      (faction_set_slot, ":pf", slot_sof_faction_crisis_target_center, ":target"),

      (try_begin),
        (eq, ":mode", SOF_CAMPAIGN_MODE_NARRATIVE),
        (store_add, ":dl", ":day", 45),
        (faction_set_slot, ":pf", slot_sof_faction_crisis_deadline_day, ":dl"),
      (else_try),
        (faction_set_slot, ":pf", slot_sof_faction_crisis_deadline_day, 0),
      (end_try),

      (call_script, "script_sof_campaign_do_trigger_chronicle", SOF_CHRONICLE_CRISIS_DAWN, 1),
      (call_script, "script_sof_campaign_do_update_music", 1),
      (str_store_party_name, s3, ":target"),
      (str_store_string, s0, "@Crisis Final desatada: una gran coalicion marcha sobre {s3}."),
      (assign, reg0, 1),
    (end_try),
    (display_message, "@[Crisis Final] {s0}"),
  ]),

  # script_sof_campaign_do_crisis_countermeasure
  # Ejecuta una contramedida contra la Crisis Final para desgastar la coalición.
  # Input: param1 = action_type (1=Militar, 2=Diplomática, 3=Logística)
  # Output: reg0 = success (0/1), reg1 = remaining_strength (0..100), s0 = resultado
  ("sof_campaign_do_crisis_countermeasure",
  [
    (store_script_param, ":atype", 1),
    (assign, ":pf", "fac_player_supporters_faction"),
    (faction_get_slot, ":state", ":pf", slot_sof_final_crisis_state),
    (faction_get_slot, ":strength", ":pf", slot_sof_faction_crisis_strength),
    (store_troop_gold, ":gold", "trp_player"),

    (assign, reg0, 0),
    (try_begin),
      (neq, ":state", SOF_CRISIS_ACTIVE),
      (neq, ":state", SOF_CRISIS_DESPERATE),
      (str_store_string, s0, "@No hay una Crisis Final activa que contrarrestar."),
    (else_try),
      (assign, ":cost", 2000),
      (assign, ":dmg", 25),
      (try_begin),
        (eq, ":atype", SOF_CRISIS_ACTION_MILITARY),
        (assign, ":cost", 1500),
        (assign, ":dmg", 30),
        (str_store_string, s2, "@Ofensiva contra vanguardia de coalicion"),
      (else_try),
        (eq, ":atype", SOF_CRISIS_ACTION_DIPLOMATIC),
        (assign, ":cost", 2500),
        (assign, ":dmg", 28),
        (str_store_string, s2, "@Pacto y fractura diplomatica de la coalicion"),
      (else_try),
        (assign, ":cost", 2000),
        (assign, ":dmg", 25),
        (str_store_string, s2, "@Fortificacion y convoyes de resistencia"),
      (end_try),

      (try_begin),
        (lt, ":gold", ":cost"),
        (assign, reg5, ":cost"),
        (str_store_string, s0, "@Fondos insuficientes: necesitas {reg5} denares para esta contramedida."),
      (else_try),
        (troop_remove_gold, "trp_player", ":cost"),
        (val_sub, ":strength", ":dmg"),
        (val_max, ":strength", 0),
        (faction_set_slot, ":pf", slot_sof_faction_crisis_strength, ":strength"),

        (try_begin),
          (le, ":strength", 0),
          (faction_set_slot, ":pf", slot_sof_final_crisis_state, SOF_CRISIS_VICTORY),
          (faction_set_slot, ":pf", slot_sof_faction_crisis_phase, SOF_CRISIS_PHASE_RESOLVED),
          (call_script, "script_change_troop_renown", "trp_player", 120),
          (call_script, "script_sof_campaign_do_trigger_chronicle", SOF_CHRONICLE_CRISIS_CLIMAX, 1),
          (call_script, "script_sof_campaign_do_update_music", 1),
          (str_store_string, s0, "@{s2} ejecutada con exito: la coalicion se quiebra y has vencido la Crisis Final."),
        (else_try),
          (le, ":strength", 50),
          (faction_set_slot, ":pf", slot_sof_faction_crisis_phase, SOF_CRISIS_PHASE_COUNTER),
          (assign, reg1, ":strength"),
          (str_store_string, s0, "@{s2} ejecutada: la coalicion retrocede (fuerza restante {reg1}%)."),
        (else_try),
          (assign, reg1, ":strength"),
          (str_store_string, s0, "@{s2} ejecutada: desgaste infligido (fuerza restante {reg1}%)."),
        (end_try),
        (assign, reg0, 1),
      (end_try),
    (end_try),
    (assign, reg1, ":strength"),
    (display_message, "@[Crisis Final] {s0}"),
  ]),

  # script_sof_campaign_do_claim_victory
  # Reclama la victoria definitiva y dispara el epílogo iluminado correspondiente.
  # Input: param1 = victory_type (0=automática/dominante, 1..4)
  # Output: reg0 = success (0/1), reg1 = achieved_type (0..4), s0 = mensaje
  ("sof_campaign_do_claim_victory",
  [
    (store_script_param, ":vtype", 1),
    (assign, ":pf", "fac_player_supporters_faction"),
    (call_script, "script_sof_campaign_do_recalculate_scores"),
    (call_script, "script_sof_campaign_get_victory_scores"),
    (assign, ":dom", reg4),
    (assign, ":best", reg5),
    (faction_get_slot, ":crisis", ":pf", slot_sof_final_crisis_state),
    (faction_get_slot, ":mode", ":pf", slot_sof_faction_campaign_mode),

    (try_begin),
      (this_or_next|lt, ":vtype", SOF_VICTORY_MILITARY),
      (gt, ":vtype", SOF_VICTORY_LEGACY),
      (assign, ":vtype", ":dom"),
    (end_try),

    # Obtener puntaje de la vía elegida
    (assign, ":sel_score", ":best"),
    (try_begin),
      (eq, ":vtype", SOF_VICTORY_MILITARY),
      (faction_get_slot, ":sel_score", ":pf", slot_sof_victory_military_score),
    (else_try),
      (eq, ":vtype", SOF_VICTORY_ECONOMIC),
      (faction_get_slot, ":sel_score", ":pf", slot_sof_victory_economic_score),
    (else_try),
      (eq, ":vtype", SOF_VICTORY_DIPLOMATIC),
      (faction_get_slot, ":sel_score", ":pf", slot_sof_victory_diplomatic_score),
    (else_try),
      (faction_get_slot, ":sel_score", ":pf", slot_sof_victory_legacy_score),
    (end_try),

    # Requisitos: 100% en la vía, o >= 85% tras haber vencido la Crisis Final
    (assign, ":eligible", 0),
    (try_begin),
      (ge, ":sel_score", 100),
      (this_or_next|eq, ":mode", SOF_CAMPAIGN_MODE_SANDBOX),
      (eq, ":crisis", SOF_CRISIS_VICTORY),
      (assign, ":eligible", 1),
    (else_try),
      (ge, ":sel_score", 85),
      (eq, ":crisis", SOF_CRISIS_VICTORY),
      (assign, ":eligible", 1),
    (end_try),

    (assign, reg0, 0),
    (assign, reg1, SOF_VICTORY_NONE),
    (try_begin),
      (eq, ":eligible", 0),
      (assign, reg5, ":sel_score"),
      (str_store_string, s0, "@Aun no cumples el umbral (puntaje actual {reg5}%; en Narrativa exige vencer la Crisis Final)."),
    (else_try),
      (store_current_day, ":day"),
      (faction_set_slot, ":pf", slot_sof_faction_victory_achieved_type, ":vtype"),
      (faction_set_slot, ":pf", slot_sof_faction_victory_achieved_day, ":day"),

      (assign, ":ep_id", SOF_CHRONICLE_EPILOGUE_MILITARY),
      (try_begin),
        (eq, ":vtype", SOF_VICTORY_ECONOMIC),
        (assign, ":ep_id", SOF_CHRONICLE_EPILOGUE_ECONOMIC),
      (else_try),
        (eq, ":vtype", SOF_VICTORY_DIPLOMATIC),
        (assign, ":ep_id", SOF_CHRONICLE_EPILOGUE_DIPLOMATIC),
      (else_try),
        (eq, ":vtype", SOF_VICTORY_LEGACY),
        (assign, ":ep_id", SOF_CHRONICLE_EPILOGUE_LEGACY),
      (end_try),

      (call_script, "script_sof_campaign_do_trigger_chronicle", ":ep_id", 1),
      (call_script, "script_sof_campaign_do_update_music", 1),
      (assign, reg0, 1),
      (assign, reg1, ":vtype"),
      (str_store_string, s0, "@Victoria de Campana alcanzada y Epilogo inscrito en la Cronica del Levante."),
    (end_try),
    (display_message, "@[Victoria] {s0}"),
  ]),

  # script_sof_campaign_do_trigger_chronicle
  # Desbloquea y dispara un manuscrito iluminado / cinemática 3D in-engine.
  # Input: param1 = chronicle_id (1..10), param2 = announce_flag (0/1)
  # Output: reg0 = chronicle_id, s0 = título, s1 = texto, s2 = escena 3D
  ("sof_campaign_do_trigger_chronicle",
  [
    (store_script_param, ":cid", 1),
    (store_script_param, ":announce", 2),
    (assign, ":pf", "fac_player_supporters_faction"),

    (try_begin),
      (ge, ":cid", 1),
      (le, ":cid", 10),
      (assign, ":bit", 1),
      (store_sub, ":shifts", ":cid", 1),
      (try_for_range, ":unused", 0, ":shifts"),
        (val_mul, ":bit", 2),
      (end_try),
      (faction_get_slot, ":mask", ":pf", slot_sof_faction_chronicle_entries_mask),
      (val_or, ":mask", ":bit"),
      (faction_set_slot, ":pf", slot_sof_faction_chronicle_entries_mask, ":mask"),
      (faction_set_slot, ":pf", slot_sof_faction_last_chronicle_id, ":cid"),
    (end_try),

    (call_script, "script_sof_campaign_get_chronicle_entry", ":cid"),
    (assign, ":voice_id", reg1),
    (call_script, "script_sof_campaign_do_dispatch_voice_hook", ":voice_id", ":announce"),

    (try_begin),
      (eq, ":announce", 1),
      (display_message, "@[Manuscrito Iluminado] {s0}: {s1}"),
    (end_try),
    (assign, reg0, ":cid"),
  ]),

  # script_sof_campaign_do_advance_rumor_queue
  # Rota la cola de rumores vivos del Levante.
  # Output: reg0 = new_rumor_index
  ("sof_campaign_do_advance_rumor_queue",
  [
    (assign, ":pf", "fac_player_supporters_faction"),
    (faction_get_slot, ":ridx", ":pf", slot_sof_faction_rumor_queue_index),
    (val_add, ":ridx", 1),
    (store_mod, ":ridx", ":ridx", 12),
    (faction_set_slot, ":pf", slot_sof_faction_rumor_queue_index, ":ridx"),
    (assign, reg0, ":ridx"),
  ]),

  # script_sof_campaign_do_update_music
  # Selecciona situación musical dinámica por Acto, Crisis Final o Epílogo.
  # Input: param1 = force_play (0=solo actualizar situación, 1=reproducir pista)
  # Output: reg0 = music_situation_id (1..6)
  ("sof_campaign_do_update_music",
  [
    (store_script_param, ":force_play", 1),
    (assign, ":pf", "fac_player_supporters_faction"),
    (faction_get_slot, ":act", ":pf", slot_sof_campaign_act),
    (faction_get_slot, ":crisis", ":pf", slot_sof_final_crisis_state),
    (faction_get_slot, ":vic", ":pf", slot_sof_faction_victory_achieved_type),

    (assign, ":msit", SOF_MUSIC_ACT_I_PILGRIM),
    (try_begin),
      (gt, ":vic", SOF_VICTORY_NONE),
      (assign, ":msit", SOF_MUSIC_VICTORY_EPILOGUE),
      (music_set_situation, mtf_sit_victorious),
      (try_begin),
        (eq, ":force_play", 1),
        (play_track, "track_victory", 1),
      (end_try),
    (else_try),
      (this_or_next|eq, ":crisis", SOF_CRISIS_ACTIVE),
      (eq, ":crisis", SOF_CRISIS_DESPERATE),
      (assign, ":msit", SOF_MUSIC_CRISIS_SIEGE),
      (music_set_situation, mtf_sit_siege),
      (try_begin),
        (eq, ":force_play", 1),
        (play_track, "track_battle_for_kerak", 1),
      (end_try),
    (else_try),
      (eq, ":act", SOF_ACT_IV_RECKONING),
      (assign, ":msit", SOF_MUSIC_ACT_IV_RECKONING),
      (music_set_situation, mtf_sit_encounter_hostile),
      (try_begin),
        (eq, ":force_play", 1),
        (play_track, "track_against_the_rock", 1),
      (end_try),
    (else_try),
      (eq, ":act", SOF_ACT_III_CROWN),
      (assign, ":msit", SOF_MUSIC_ACT_III_WAR),
      (music_set_situation, mtf_sit_travel),
      (try_begin),
        (eq, ":force_play", 1),
        (play_track, "track_crusaders", 1),
      (end_try),
    (else_try),
      (eq, ":act", SOF_ACT_II_BANNER),
      (assign, ":msit", SOF_MUSIC_ACT_II_RISE),
      (music_set_situation, mtf_sit_town),
      (try_begin),
        (eq, ":force_play", 1),
        (play_track, "track_ibelin", 1),
      (end_try),
    (else_try),
      (assign, ":msit", SOF_MUSIC_ACT_I_PILGRIM),
      (music_set_situation, mtf_sit_travel),
      (try_begin),
        (eq, ":force_play", 1),
        (play_track, "track_to_jerusalem", 1),
      (end_try),
    (end_try),

    (faction_set_slot, ":pf", slot_sof_faction_music_situation_id, ":msit"),
    (assign, reg0, ":msit"),
  ]),

  # script_sof_campaign_do_dispatch_voice_hook
  # Gancho preparado para la futura capa opcional de voces .ogg (ElevenLabs).
  # No exige archivos .ogg externos: registra el ID y usa fallback sonoro base.
  # Input: param1 = voice_hook_id (0..6), param2 = play_fallback_sfx (0/1)
  # Output: reg0 = voice_hook_id, s0 = nombre lógico .ogg
  ("sof_campaign_do_dispatch_voice_hook",
  [
    (store_script_param, ":vhook", 1),
    (store_script_param, ":play_sfx", 2),
    (assign, ":pf", "fac_player_supporters_faction"),
    (faction_set_slot, ":pf", slot_sof_faction_voice_hook_id, ":vhook"),

    (try_begin),
      (eq, ":play_sfx", 1),
      (try_begin),
        (this_or_next|eq, ":vhook", SOF_VOICE_CRISIS_CALL_TO_ARMS),
        (eq, ":vhook", SOF_VOICE_ACT_IV_CRISIS),
        (play_sound, "snd_vhorn_f"),
      (else_try),
        (gt, ":vhook", SOF_VOICE_NONE),
        (play_sound, "snd_quest_completed"),
      (end_try),
    (end_try),

    (call_script, "script_sof_campaign_get_audio_state"),
    (str_store_string, s0, s1),
    (assign, reg0, ":vhook"),
  ]),

  # -------------------------------------------------------------------------
  # 4. TICKS ESCALONADOS (24h y 168h — Cero try_for_parties frecuentes)
  # -------------------------------------------------------------------------

  # script_sof_campaign_do_daily_tick
  # Recalcula las 4 vías de victoria, evalúa transición de Acto y avanza la Crisis Final.
  ("sof_campaign_do_daily_tick",
  [
    (assign, ":pf", "fac_player_supporters_faction"),
    (call_script, "script_sof_campaign_do_recalculate_scores"),
    (call_script, "script_sof_campaign_do_evaluate_act_progression"),

    (faction_get_slot, ":act", ":pf", slot_sof_campaign_act),
    (faction_get_slot, ":crisis", ":pf", slot_sof_final_crisis_state),
    (faction_get_slot, ":mode", ":pf", slot_sof_faction_campaign_mode),
    (call_script, "script_sof_campaign_get_victory_scores"),
    (assign, ":max_score", reg5),

    # Despertar Crisis Final automáticamente en modo Narrativa al Acto IV o >= 75% Victoria
    (try_begin),
      (eq, ":crisis", SOF_CRISIS_DORMANT),
      (this_or_next|ge, ":act", SOF_ACT_IV_RECKONING),
      (ge, ":max_score", 75),
      (try_begin),
        (eq, ":mode", SOF_CAMPAIGN_MODE_NARRATIVE),
        (faction_set_slot, ":pf", slot_sof_final_crisis_state, SOF_CRISIS_WARNING),
        (faction_set_slot, ":pf", slot_sof_faction_crisis_phase, SOF_CRISIS_PHASE_HERALD),
        (display_message, "@[Crisis Final] Heraldos anuncian que una coalicion rival se reune en el horizonte."),
      (end_try),
    (else_try),
      (eq, ":crisis", SOF_CRISIS_WARNING),
      (eq, ":mode", SOF_CAMPAIGN_MODE_NARRATIVE),
      (call_script, "script_sof_campaign_do_trigger_crisis", 1),
    (else_try),
      (this_or_next|eq, ":crisis", SOF_CRISIS_ACTIVE),
      (eq, ":crisis", SOF_CRISIS_DESPERATE),
      (eq, ":mode", SOF_CAMPAIGN_MODE_NARRATIVE),
      (store_current_day, ":day"),
      (faction_get_slot, ":dl", ":pf", slot_sof_faction_crisis_deadline_day),
      (try_begin),
        (gt, ":dl", 0),
        (store_sub, ":rem", ":dl", ":day"),
        (try_begin),
          (le, ":rem", 0),
          # Vencimiento en Narrativa: pasa a tregua forzada sin bloquear la partida
          (faction_set_slot, ":pf", slot_sof_final_crisis_state, SOF_CRISIS_FALLBACK),
          (faction_set_slot, ":pf", slot_sof_faction_crisis_phase, SOF_CRISIS_PHASE_RESOLVED),
          (display_message, "@[Crisis Final] El plazo expiro; una tregua amarga detiene la invasion y la campana prosigue."),
        (else_try),
          (le, ":rem", 15),
          (eq, ":crisis", SOF_CRISIS_ACTIVE),
          (faction_set_slot, ":pf", slot_sof_final_crisis_state, SOF_CRISIS_DESPERATE),
          (display_message, "@[Crisis Final] Quedan menos de 15 dias: la coalicion prepara el asalto decisivo."),
        (end_try),
      (end_try),
    (end_try),
  ]),

  # script_sof_campaign_do_weekly_tick
  # Rota la cola de rumores vivos y sincroniza la situación musical contextual.
  ("sof_campaign_do_weekly_tick",
  [
    (call_script, "script_sof_campaign_do_advance_rumor_queue"),
    (call_script, "script_sof_campaign_do_update_music", 0),
  ]),
]


# ===========================================================================
# SIMPLE TRIGGERS ESCALONADOS (24h y 168h)
# ===========================================================================
SOF_CAMPAIGN_SIMPLE_TRIGGERS = [
  # Evaluación diaria de puntajes, Actos I-IV y Crisis Final
  (24,
  [
    (call_script, "script_sof_campaign_do_daily_tick"),
  ]),
  # Rotación semanal de rumores vivos y situación musical
  (168,
  [
    (call_script, "script_sof_campaign_do_weekly_tick"),
  ]),
]


# ===========================================================================
# TRIGGERS (vacío; listo para enlace estándar en 1 línea)
# ===========================================================================
SOF_CAMPAIGN_TRIGGERS = []


# ===========================================================================
# MENÚS TEMPORALES DE PRUEBA EN CAMPAMENTO (reemplazados por Spec #10)
# ===========================================================================
SOF_CAMPAIGN_MENUS = [
  ("sof_campaign_camp_hub", 0,
    "Campana,_Actos_y_Victoria_(Spec_#11).^^Estado:_{s2}^Vias_de_Victoria:_{s4}^Crisis_Final:_{s5}_-_{s6}^Rumor_vivo:_{s7}^Audio:_{s8}",
    "none",
    [
      (call_script, "script_sof_campaign_do_recalculate_scores"),
      (call_script, "script_sof_campaign_get_overview"),
      (call_script, "script_sof_campaign_get_victory_scores"),
      (str_store_string, s4, s0),
      (call_script, "script_sof_campaign_get_crisis_status"),
      (str_store_string, s5, s0),
      (str_store_string, s6, s1),
      (call_script, "script_sof_campaign_get_living_rumor", 0),
      (str_store_string, s7, s0),
      (call_script, "script_sof_campaign_get_audio_state"),
      (str_store_string, s8, s0),
    ],
    [
      ("sof_camp_toggle_mode", [], "Alternar_Modo_Campana_Narrativa_/_Sandbox.",
      [
        (faction_get_slot, ":mode", "fac_player_supporters_faction", slot_sof_faction_campaign_mode),
        (try_begin),
          (eq, ":mode", SOF_CAMPAIGN_MODE_NARRATIVE),
          (call_script, "script_sof_campaign_do_set_mode", SOF_CAMPAIGN_MODE_SANDBOX),
        (else_try),
          (call_script, "script_sof_campaign_do_set_mode", SOF_CAMPAIGN_MODE_NARRATIVE),
        (end_try),
        (jump_to_menu, "mnu_sof_campaign_camp_hub"),
      ]),

      ("sof_camp_eval_act", [], "Evaluar_progresion_de_Actos_I-IV.",
      [
        (call_script, "script_sof_campaign_do_evaluate_act_progression"),
        (jump_to_menu, "mnu_sof_campaign_camp_hub"),
      ]),

      ("sof_camp_view_chronicle", [], "Abrir_ultimo_Manuscrito_Iluminado_(Cronica).",
      [
        (jump_to_menu, "mnu_sof_campaign_chronicle_view"),
      ]),

      ("sof_camp_trigger_crisis", [], "Desatar_Crisis_Final_(si_cumple_umbral).",
      [
        (call_script, "script_sof_campaign_do_trigger_crisis", 0),
        (jump_to_menu, "mnu_sof_campaign_camp_hub"),
      ]),

      ("sof_camp_crisis_mil", [], "Contramedida_de_Crisis:_Ofensiva_Militar_(1500d).",
      [
        (call_script, "script_sof_campaign_do_crisis_countermeasure", SOF_CRISIS_ACTION_MILITARY),
        (jump_to_menu, "mnu_sof_campaign_camp_hub"),
      ]),

      ("sof_camp_crisis_dip", [], "Contramedida_de_Crisis:_Fractura_Diplomatica_(2500d).",
      [
        (call_script, "script_sof_campaign_do_crisis_countermeasure", SOF_CRISIS_ACTION_DIPLOMATIC),
        (jump_to_menu, "mnu_sof_campaign_camp_hub"),
      ]),

      ("sof_camp_claim_victory", [], "Reclamar_Victoria_y_Epilogo_(Via_Dominante).",
      [
        (call_script, "script_sof_campaign_do_claim_victory", 0),
        (jump_to_menu, "mnu_sof_campaign_camp_hub"),
      ]),

      ("sof_camp_next_rumor", [], "Escuchar_siguiente_rumor_del_Levante_y_sincronizar_musica.",
      [
        (call_script, "script_sof_campaign_do_advance_rumor_queue"),
        (call_script, "script_sof_campaign_do_update_music", 1),
        (jump_to_menu, "mnu_sof_campaign_camp_hub"),
      ]),

      ("sof_camp_back", [], "Volver_al_campamento.",
      [
        (jump_to_menu, "mnu_camp"),
      ]),
    ]
  ),

  ("sof_campaign_chronicle_view", 0,
    "Manuscrito_Iluminado:_{s0}^^{s1}^^Escena_3D_in-engine:_{s2}^Gancho_voz_(.ogg):_{s3}",
    "none",
    [
      (faction_get_slot, ":last_cid", "fac_player_supporters_faction", slot_sof_faction_last_chronicle_id),
      (try_begin),
        (le, ":last_cid", 0),
        (assign, ":last_cid", SOF_CHRONICLE_ACT_I),
      (end_try),
      (call_script, "script_sof_campaign_get_chronicle_entry", ":last_cid"),
      (call_script, "script_sof_campaign_get_audio_state"),
      (str_store_string, s3, s1),
      (call_script, "script_sof_campaign_get_chronicle_entry", ":last_cid"),
    ],
    [
      ("sof_chronicle_back", [], "Cerrar_manuscrito.",
      [
        (jump_to_menu, "mnu_sof_campaign_camp_hub"),
      ]),
    ]
  ),
]


# ===========================================================================
# DIÁLOGOS DE RUMORES VIVOS EN TABERNAS (SOF_CAMPAIGN_DIALOGS)
# ===========================================================================
SOF_CAMPAIGN_DIALOGS = [
  [anyone, "sof_campaign_tavern_rumors",
    [
      (call_script, "script_sof_campaign_get_living_rumor", 1),
      (call_script, "script_sof_campaign_do_advance_rumor_queue"),
    ],
    "{s0}",
    "tavernkeeper_pretalk", []],
]
