#!/usr/bin/env python3
"""Compile the Python 3 Warband Module System in src/ into a target directory."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = REPO_ROOT / "src"

PROCESS_STAGES = [
    "process_init.py",
    "process_global_variables.py",
    "process_strings.py",
    "process_skills.py",
    "process_music.py",
    "process_animations.py",
    "process_meshes.py",
    "process_sounds.py",
    "process_skins.py",
    "process_factions.py",
    "process_particle_sys.py",
    "process_quests.py",
    "process_info_pages.py",
    "process_postfx.py",
    "process_map_icons.py",
    "process_items.py",
    "process_scenes.py",
    "process_troops.py",
    "process_scene_props.py",
    "process_tableau_materials.py",
    "process_presentations.py",
    "process_party_tmps.py",
    "process_parties.py",
    "process_scripts.py",
    "process_mission_tmps.py",
    "process_game_menus.py",
    "process_simple_triggers.py",
    "process_dialogs.py",
    "process_global_variables_unused.py",
]


def seed_baseline_tables(seed_dir: Path, out_dir: Path) -> None:
    """Seed variables.txt and quick_strings.txt so existing indices never drift."""
    for name in ("variables.txt", "quick_strings.txt"):
        src_file = seed_dir / name
        if not src_file.is_file():
            raise FileNotFoundError(f"Missing baseline seed file: {src_file}")
        shutil.copy2(src_file, out_dir / name)

    # process_global_variables expects variable_uses.txt aligned with variables.txt
    var_lines = [ln for ln in (out_dir / "variables.txt").read_text(encoding="utf-8").splitlines() if ln.strip()]
    (out_dir / "variable_uses.txt").write_text("".join("1\n" for _ in var_lines), encoding="utf-8")


def write_module_info(out_dir: Path) -> None:
    export_str = out_dir.resolve().as_posix().rstrip("/") + "/"
    (SRC_DIR / "module_info.py").write_text(f'export_dir = "{export_str}"\n', encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Compile src/ Warband Module System into .txt files.")
    parser.add_argument("--out", type=Path, default=REPO_ROOT / "build", help="Output directory (default: build/)")
    parser.add_argument("--seed-from", type=Path, default=REPO_ROOT / "module", help="Baseline dir for variables.txt & quick_strings.txt")
    args = parser.parse_args(argv)

    out_dir = args.out.resolve()
    seed_dir = args.seed_from.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    write_module_info(out_dir)

    t0 = time.monotonic()
    for stage in PROCESS_STAGES:
        proc = subprocess.run([sys.executable, stage], cwd=SRC_DIR, check=False)
        if proc.returncode != 0:
            print(f"Build failed at {stage} (exit {proc.returncode})", file=sys.stderr)
            return proc.returncode
        if stage == "process_init.py":
            seed_baseline_tables(seed_dir, out_dir)

    txt_files = sorted(out_dir.glob("*.txt"))
    elapsed = time.monotonic() - t0
    print(f"Build complete: {len(txt_files)} .txt files in {out_dir} ({elapsed:.2f}s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
