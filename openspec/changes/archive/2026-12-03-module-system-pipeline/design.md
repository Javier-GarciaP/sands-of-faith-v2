# Design

## Context

See [proposal.md](./proposal.md) for motivation. *Sands of Faith v2.3* ships 31 compiled `.txt` files (plus `Data/` and binary assets) with no source `.py` files. In an isolated Paso 0 spike, we compiled a headless Linux CLI wrapper over `cuellius/decomp`'s Core library using `.NET 10`, decompiled all 27 module files, and recompiled them using a Python 3 Warband Module System (`kcolcy/mb_warband_module_system_1174_for_-python3`).

Out of 31 output `.txt` files, 25 already matched 100% token-for-token (or within float equivalence `<= 1e-5`). The remaining 6 files had identical token counts with 5 isolated, root-caused discrepancies (plus `variable_uses.txt`, which only records compiler reference counts).

## Goals / Non-Goals

**Goals:**
- House a maintainable, cross-platform `.NET 10` CLI decompiler in `tools/decomp_cli/` and Python 3 Module System source tree in `src/`.
- Resolve all 5 Paso 0 round-trip discrepancies so every compiled `.txt` matches the untouched *Sands of Faith v2.3* baseline 100% token-for-token (`variable_uses.txt` excepted).
- Provide single-command build (`tools/build.py`) and verification (`tools/verify_roundtrip.py`) scripts before any gameplay edits begin.
- Keep `module/` identical to baseline until parity and in-game Warband startup pass.

**Non-Goals:**
- Decompiling shaders (`.fx`/`.fxo`), `.brf` meshes, textures, or scenes — those assets stay untouched in `module/`.
- Adding any new gameplay features, troops, UI screens, or diplomacy mechanics in this change.
- Refactoring decompiled scripts for style beyond fixing syntax/round-trip fidelity (readability cleanups happen safely in later feature changes once parity is locked).

## Decisions

### 1. Cross-platform `.NET 10` CLI decompiler (`tools/decomp_cli/`) instead of Wine GUI tools
- **Choice:** Port only `Core/` from `cuellius/decomp` (dropping WPF `Windows/` and Direct3D `Shaders/`) and replace Win32 `CreateFile`/`MultiByteToWideChar` P/Invokes with standard `.NET` `System.IO` UTF-8 (no BOM) and path-separator normalization.
- **Alternative:** Running the Windows WPF binary through Bottles/Wine — rejected because it cannot run headlessly in automated CLI checks.

### 2. Python 3 Module System in `src/` with `tools/build.py` orchestrator
- **Choice:** Vendor the Python 3 `header_*.py` and `process_*.py` compiler scripts alongside the decompiled `module_*.py` and `ID_*.py` files in `src/`, driven by a deterministic Python 3 build runner (`tools/build.py`) that compiles into a staging or target directory and writes `module_info.py` cleanly.
- **Alternative:** Python 2.7 + TaleWorlds 1.171 Module System — rejected because Fedora Linux ships Python 3.14 and Python 3 ports generate identical `.txt` outputs.

### 3. Fixing the 5 Paso 0 Round-Trip Discrepancies
1. **Unescaped backslashes (`module_strings.py`, `module_presentations.py`):** Escape `\` properly when emitting Python string literals in the decompiler (fixes `("0x2b", "\\")` and `"@Use a /\\ (caret)...` syntax errors/warnings).
2. **Duplicate item IDs in `ID_items.py` (`scripts.txt`, `conversation.txt`):** *Sands of Faith v2.3* defines duplicate `itm_tutorial_*` identifiers at indices 1..12 and 136..147. Because Python's `from ID_items import *` overwrites earlier index constants with later duplicates, unquoted symbol references (`itm_practice_axe`, etc.) resolve to the wrong index. Fix by emitting quoted string tags (`"itm_..."`) or resolving duplicate IDs deterministically to preserve the exact original index in `Decomp.Core`.
3. **Duplicate skin name `woman` (`troops.txt`):** `skins.txt` defines two female/woman skins, causing `tf_woman` to be emitted twice (`1` and `4`) in `module_troops.py`, where the second assignment overwrites `1` -> `4`. Fix by checking exact skin index mapping (`tf_female = 1` vs `4`) in `Troops.cs` / `Skins.cs`.
4. **`psf_billboard_drop` bitmask overlap (`particle_systems.txt`):** `psf_billboard_drop` (`0x300`) overlaps `psf_billboard_2d` (`0x100`) and `psf_billboard_3d` (`0x200`). `ParticleSystems.cs` currently checks `(dwFlag & dwFlags[i]) != 0` without masking or consuming matched bits, turning `0x3200` (`12800`) into `0x3300` (`13056`). Fix by checking exact combined mask `(dwFlag & 0x300) == 0x300` before individual billboard bits and clearing matched bits.
5. **Bridge rotation precision & `pack2f`/`pack4f` byte order (`parties.txt`, `actions.txt`):**
   - `Parties.cs` calls `Math.Round(dAngle * (180 / Math.PI))`, losing fractional degrees (e.g., `-0.781907` rad becomes `-0.785398` rad). Emit exact float degrees instead of rounding.
   - `Animations.cs` (`UnPack2f` / `UnPack4f`) swaps byte order relative to `header_animations.py`'s `pack2f(a, b)` (e.g., `26341 = 0x66E5` recompiled as `58726 = 0xE566`). Align `UnPack2f`/`UnPack4f` byte extraction order with `header_animations.py`.
6. **Extended registers and missing headers (`header_common.py`, `header_scene_props.py`, `module_dialogs.py`):** Define `s64..s127`, `pos64..pos127`, `pos500`, `pos650`, `reg64..reg127`, and `sokf_weapon_knock_back_collision = 0x10000000`, and include `from header_troops import *` in `module_dialogs.py`.
7. **Seeding `variables.txt` and `quick_strings.txt`:** `tools/build.py` copies the baseline `variables.txt` and `quick_strings.txt` into the build output directory before running `process_*.py` so existing global variable and quick-string indices never drift.

## Risks / Trade-offs

- **Risk: Decompiler upstream license or large generated diff in `src/`** → Keep `tools/decomp_cli/` cleanly separated from `src/`, include upstream `LICENSE` from `cuellius/decomp`, and isolate `src/` in its own clean commit.
- **Risk: Save-game breakage if `variables.txt` is regenerated from scratch** → `tools/build.py` always seeds `variables.txt` (and `quick_strings.txt`) from the current `module/` before running `process_global_variables.py`, and `verify_roundtrip.py` fails loudly on any unexpected shift.
- **Risk: Compiling directly into `module/` during iteration could overwrite clean baseline before verification** → `tools/build.py` defaults to building into a staging directory (`build/` gitignored) or validates against a reference copy, and only updates `module/` after verification passes.

## Migration Plan

1. Implement `tools/decomp_cli/` and fix the 5 round-trip issues.
2. Run decompilation into `src/` and add `header_*`/`process_*` fixes.
3. Run `tools/build.py` into staging and `tools/verify_roundtrip.py` against baseline `module/`.
4. Once all 30 gameplay `.txt` files pass 100% parity, sync to Warband via `tools/sync.sh` and perform an in-game smoke test checking `rgl_log.txt`.
5. Rollback is trivial: `git checkout -- module/` restores baseline instantly.
