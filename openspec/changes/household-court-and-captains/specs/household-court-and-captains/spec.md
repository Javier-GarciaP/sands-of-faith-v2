# Especificación: Casa, Corte Cultural, Guarniciones, Compañeros y Capitanes (Specs #7 y #8)

## Requisitos Funcionales

### R1. Ayudante de Campamento (Rango 1+)
- Disponible desde Rango 1 (`SOF_RANK_COMMONER`) mediante activación en campamento.
- Permite depositar y retirar denares en un cofre de campaña (`slot_sof_camp_chest_gold`), ordenar forrajeo limpio (incrementa `slot_sof_party_forage` y `slot_sof_party_water` sin saquear aldeas) y elegir política de raciones (`Normal`, `Generosa`, `Racionada`) con efectos diarios sobre moral y consumo.

### R2. Corte Cultural y Poderes Únicos por Cargo
- La corte detecta automáticamente la cultura del reino del jugador (`fac_kingdom_3` Rum y `fac_kingdom_6` Ayubí → Islámica; resto → Cruzada), permitiendo también consultarla vía API.
- Cinco sillas de corte almacenadas en `slot_sof_faction_seneschal..chamberlain` (`235–238, 240`):
  - **Cruzada:** Senescal, Condestable, Mariscal, Canciller, Chambelán.
  - **Islámica:** Wazir, Atabeg, Hajib, Qadi, Muhtasib.
- Si no se indica un compañero, el cargo se cubre automáticamente desde el pool `trp_sof_pool_advisor_01..12` con salario semanal real descontado cada 168 horas.
- Cada cargo activo desbloquea un poder único con cooldown de 7 días (`slot_sof_faction_office_power_cd_day`).

### R3. Consejero Proactivo (Paz vs. Guerra)
- Evalúa si la facción del jugador está en guerra o en paz, su oro, sus guarniciones y si hay audiencias pendientes.
- Genera hasta 2 recomendaciones priorizadas (`slot_sof_faction_advisor_rec_1` y `rec_2`).
- Cada recomendación puede ejecutarse como **Aprobar** (acción directa completa) o **Delegar** (gestión delegada por el consejero).

### R4. Reclutadores Regionales, Guarniciones y Patrullas
- **Reclutadores:** límite escalonado por rango (`1` en Rango 2–3, `2` en Rango 4, `3` en Rango 5–6); bloqueados si `$freelancer_state == 1`; usan `pt_dplmc_recruiter` y cobran coste real.
- **Patrullas:** límite escalonado (`1` en Rango 3, `2` en Rango 4, `4` en Rango 5–6); bloqueadas si `$freelancer_state == 1`; usan `pt_patrol_party` con `slot 300 = trp_player` para que `prsnt_budget_report` cobre el 100 % de salarios.
- Toda validación o eliminación de partidas exige `(gt, ":party_id", 0)` y `(party_is_active, ":party_id")`.

### R5. Audiencias de Corte (`#37`), Convivencia Cultural (`#38`) y Refugiados (`#40`)
- Cada semana (si el jugador posee al menos 1 feudo o Rango >= 4) puede generarse un caso pendiente (`1..4`) en el tribunal cultural (*Cour des Bourgeois* / *Mazalim*).
- Cada caso ofrece 3 resoluciones con compensaciones claras sobre oro, honor, convivencia (`slot_sof_village_coexistence`) y refugiados (`slot_sof_village_refugee_count`).
- La política de convivencia (`slot_sof_faction_coexistence_policy`: Equilibrada, Tolerancia *Qadi/Ra'is*, Asimilación estricta) modifica semanalmente la cohesión y la llegada pacífica de refugiados a feudos en paz.

### R6. Lealtad Gradual de Compañeros (Spec #8)
- Los compañeros (`trp_npc1..19`) arrancan con confianza/respeto/vínculo moderados (`15/15/15`), nunca lealtad máxima instantánea.
- Ganar **Confianza** (`410`), **Respeto** (`411`) y **Vínculo** (`412`) requiere favores personales (cooldown 5 días), victorias limpias o permanencia honorable en la hueste.

### R7. Capitanes Plebeyos con Hueste Propia (Spec #8)
- Disponible en Rango >= 4 (`SOF_RANK_BARON`) y fuera de *Freelancer*.
- Tope sano: `3` capitanes en Rango 4, `4` en Rango 5 y `5` en Rango 6.
- Usa `trp_sof_pool_captain_01..08` o compañeros con vínculo `>= 60`.
- Configura rol táctico (`Patrulla`, `Forrajeo/Vanguardia`, `Socorro Móvil`) y reparto de botín (`10–40 %`), registra `slot_sof_captain_party_id` y marca `slot 300 = trp_player`.
- Disolución segura con guardia `(gt, ":party_id", 0)`.

### R8. Ascenso a Barón / Comendador y Corrección de Bugs Base (Spec #8)
- Exige Rango 6 (`SOF_RANK_MONARCH` o líder de facción) y vínculo `>= 80` (o capitán veterano).
- Corrige `member_fief_grant` en `src/module_dialogs.py` para bloquear la concesión a meros vasallos y corrige `val_add "$g_companions_banner_id" 0` → `1` para evitar estandartes duplicados.
- Aplica una fricción manejable (`-2` relación con señores nobles tradicionales de la facción) al elevar plebeyos.

## Criterios de Aceptación
1. `python3 tools/build.py` compila los 32 `.txt` en `build/` sin errores.
2. `python3 tools/verify_baseline_fixes.py` devuelve `OK` (0 colisiones en `src/sof_constants.py`, índices base `0..N-1` y pools intactos).
3. `src/module_presentations.py` permanece con `0` líneas modificadas.
4. Todas las consultas y acciones se exponen mediante `script_sof_court_get_*` y `script_sof_court_do_*`.
