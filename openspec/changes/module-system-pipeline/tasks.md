# Tasks

## 1. Cross-Platform Decompiler CLI (`tools/decomp_cli/`)

- [ ] 1.1 Port `cuellius/decomp` Core (without WPF `Windows/` or Direct3D `Shaders/`) into `tools/decomp_cli/` with pure `.NET 10` file I/O (UTF-8 no BOM, `/` separators) and upstream `LICENSE`, and verify `dotnet build tools/decomp_cli/DecompCli.csproj -c Release` succeeds with 0 errors.
- [ ] 1.2 Fix the 5 decompiler round-trip edge cases in `tools/decomp_cli/Core/` (string backslash escaping, duplicate `itm_*` index preservation, duplicate `tf_woman` skin resolution, `psf_billboard_drop` bitmask ordering, exact float bridge angles in `Parties.cs`, and `UnPack2f`/`UnPack4f` byte order in `Animations.cs`), and verify `dotnet build` + running the CLI against `module/` exits with code 0.

## 2. Python 3 Module System Source & Build Runner (`src/`, `tools/build.py`)

- [ ] 2.1 Vendor the Python 3 Warband Module System headers and `process_*.py` compilers into `src/`, add extended registers (`s64..s127`, `pos64..pos127`, `pos500`, `pos650`, `reg64..reg127`), `sokf_weapon_knock_back_collision`, and `header_troops` import fix, and verify `python3 -m py_compile src/process_*.py` passes.
- [ ] 2.2 Generate the full decompiled `src/module_*.py` and `src/ID_*.py` files from baseline `module/`, verify AST parsing of all `src/module_*.py` files passes with 0 errors, and update `.gitignore` to ignore `build/` and `__pycache__/`.
- [ ] 2.3 Implement `tools/build.py` to seed baseline `variables.txt` and `quick_strings.txt`, run all 29 `process_*.py` stages into a staging output directory (`build/` by default, or `--out`), and verify `python3 tools/build.py` exits with code 0 producing all 31 `.txt` files.

## 3. Automated Round-Trip Parity & Documentation

- [ ] 3.1 Implement `tools/verify_roundtrip.py` (with unit self-checks for token normalization and float tolerance `<= 1e-5`, skipping compiler usage counters in `variable_uses.txt`), run it comparing `build/` against baseline `module/`, and verify all 30 gameplay `.txt` files pass 100% parity (exit code 0).
- [ ] 3.2 Update `README.md` and `AGENTS.md` with the exact `tools/build.py`, `tools/verify_roundtrip.py`, and `tools/sync.sh` workflow, and verify the documented commands execute cleanly and `git diff main -- module/` remains empty.

## 4. In-Game Smoke Test

- [ ] 4.1 Run `tools/sync.sh` (or sync verified build output) into the Warband bottle `Modules/Sands of Faith V2`, launch Warband and start a new campaign, and verify `rgl_log.txt` contains zero script opcode or load errors.

## Workflow follow-up

- Review diffs across all tasks, open a PR from `feature/module-system-pipeline` to `dev` once approved, and run `/opsx:archive` after testing.
