#!/usr/bin/env python3
"""Verifica la integridad de Spec #2 (baseline-stability-fixes):
1. Cero colisiones y rangos válidos en src/sof_constants.py.
2. Preservación 100 % exacta de los IDs posicionales base (0..N-1) frente a la
   línea base v2.3 (module/ antes de compilar o git HEAD) en build/.
3. Presencia exacta de los pools reservados (115 tropas, 42 ítems, 8 plantillas, 8 escenas).
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = REPO_ROOT / "src"
sys.path.insert(0, str(SRC_DIR))

import sof_constants as sc  # noqa: E402


def check_constants() -> list[str]:
    """Comprueba rangos libres y ausencia de duplicados en src/sof_constants.py."""
    errors: list[str] = []
    domains = {
        "troop": (400, 499, {}),
        "party": (600, 699, {}),
        "faction": (220, 299, {}),
    }

    for name, val in vars(sc).items():
        if not name.startswith("slot_sof_") or not isinstance(val, int):
            continue
        if name.startswith("slot_sof_faction_") or name in {
            "slot_sof_campaign_act",
            "slot_sof_victory_military_score",
            "slot_sof_victory_economic_score",
            "slot_sof_victory_diplomatic_score",
            "slot_sof_victory_legacy_score",
            "slot_sof_final_crisis_state",
        }:
            dom = "faction"
        elif any(
            name.startswith(p)
            for p in (
                "slot_sof_party_",
                "slot_sof_village_",
                "slot_sof_center_",
                "slot_sof_siege_",
                "slot_sof_naval_",
                "slot_sof_port_",
                "slot_sof_relic_",
                "slot_sof_relief_",
            )
        ):
            dom = "party"
        else:
            dom = "troop"

        lo, hi, seen = domains[dom]
        if not (lo <= val <= hi):
            errors.append(f"{name}={val} fuera del rango {dom} ({lo}..{hi})")
        elif val in seen:
            errors.append(f"Colisión en dominio {dom}: {name} y {seen[val]} usan {val}")
        else:
            seen[val] = name

    return errors


def extract_ids(text: str, prefix: str) -> list[str]:
    """Extrae los IDs posicionales de un .txt compilado de Warband."""
    pattern = re.compile(rf"^\s*({re.escape(prefix)}[^\s]+)\s")
    return [m.group(1) for line in text.splitlines() if (m := pattern.match(line))]


def load_baseline_text(filename: str, ref: str) -> str:
    """Lee la versión base v2.3 de module/<filename> desde git (o disco si ref=='disk')."""
    if ref == "disk":
        return (REPO_ROOT / "module" / filename).read_text(encoding="utf-8")
    proc = subprocess.run(
        ["git", "show", f"{ref}:module/{filename}"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    return proc.stdout


def check_positional_pools(build_dir: Path, baseline_ref: str) -> list[str]:
    """Verifica que 0..N-1 no cambien y que los pools reservados existan al final."""
    errors: list[str] = []
    specs = [
        ("troops.txt", "trp_", sc.SOF_BASE_TROOPS_COUNT, sc.SOF_POOL_TROOPS_COUNT),
        ("item_kinds1.txt", "itm_", sc.SOF_BASE_ITEMS_COUNT, sc.SOF_POOL_ITEMS_COUNT),
        ("party_templates.txt", "pt_", sc.SOF_BASE_PARTY_TEMPLATES_COUNT, sc.SOF_POOL_PARTY_TEMPLATES_COUNT),
        ("scenes.txt", "scn_", sc.SOF_BASE_SCENES_COUNT, sc.SOF_POOL_SCENES_COUNT),
    ]

    for filename, prefix, base_count, pool_count in specs:
        base_ids = extract_ids(load_baseline_text(filename, baseline_ref), prefix)
        new_ids = extract_ids((build_dir / filename).read_text(encoding="utf-8"), prefix)

        if len(base_ids) != base_count:
            errors.append(f"{filename}: baseline tiene {len(base_ids)} IDs, esperado {base_count}")
            continue
        expected_total = base_count + pool_count
        if len(new_ids) != expected_total:
            errors.append(f"{filename}: build tiene {len(new_ids)} IDs, esperado {expected_total}")
            continue

        # 1) Preservación 100 % exacta de 0..base_count-1
        for idx, (old_id, cur_id) in enumerate(zip(base_ids, new_ids[:base_count])):
            if old_id != cur_id:
                errors.append(f"{filename}[{idx}]: desplazado {old_id} -> {cur_id}")
                break

        # 2) Todos los nuevos IDs deben pertenecer al pool sof_pool_
        pool_ids = new_ids[base_count:]
        bad_pool = [pid for pid in pool_ids if not pid.startswith(f"{prefix}sof_pool_")]
        if bad_pool:
            errors.append(f"{filename}: IDs fuera de convención sof_pool_: {bad_pool[:3]}")

    # 3) Preservación 100 % exacta de los 1022 índices base de scripts.txt (evita shifts por merges)
    base_scripts = [ln.split()[0] for ln in load_baseline_text("scripts.txt", baseline_ref).splitlines()[2::2] if ln.strip()]
    new_scripts = [ln.split()[0] for ln in (build_dir / "scripts.txt").read_text(encoding="utf-8").splitlines()[2::2] if ln.strip()]
    for idx, (old_s, cur_s) in enumerate(zip(base_scripts, new_scripts)):
        if old_s != cur_s:
            errors.append(f"scripts.txt[{idx}]: desplazado {old_s} -> {cur_s}")
            break

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verifica constantes, pools y compatibilidad posicional de Spec #2.")
    parser.add_argument("--build-dir", type=Path, default=REPO_ROOT / "build", help="Directorio compilado (default: build/)")
    parser.add_argument("--baseline-ref", default="main", help="Ref de git con la base v2.3 limpia (default: main)")
    args = parser.parse_args(argv)

    errors = check_constants() + check_positional_pools(args.build_dir.resolve(), args.baseline_ref)
    if errors:
        print("FALLO en verificación de Spec #2:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("OK: src/sof_constants.py sin colisiones, índices base v2.3 100 % preservados y pools reservados verificados.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
