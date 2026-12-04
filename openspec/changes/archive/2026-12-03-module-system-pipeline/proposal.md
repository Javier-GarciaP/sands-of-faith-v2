# Proposal

## Why

*Sands of Faith v2.3* only distributes compiled `.txt` data files (such as `scripts.txt`, `menus.txt`, `presentations.txt`, and `conversation.txt`), with no public `.py` Module System source code. Editing numeric opcodes directly in `module/*.txt` is fragile and makes complex gameplay, diplomacy, and UI changes impractical.

We validated in an isolated spike that a cross-platform **.NET 10** CLI decompiler paired with a **Python 3** Warband Module System compiler can recover readable `.py` source files for the entire mod and recompile them natively on Linux.

## What Changes

- Add a cross-platform **.NET 10** Warband Decompiler CLI under `tools/decomp_cli/` (adapted from `cuellius/decomp` Core without Win32/WPF dependencies) and fix the 5 round-trip discrepancies identified during the initial spike.
- Add the decompiled **Python 3** Warband Module System source tree under `src/` (`header_*.py`, `process_*.py`, `module_*.py`, `ID_*.py`) while preserving baseline `variables.txt` and `quick_strings.txt` ordering.
- Add build and verification scripts in `tools/` (`tools/build.py` and `tools/verify_roundtrip.py`) so every build can be checked token-for-token (with float equivalence) against the baseline `module/*.txt` files.
- Keep `module/` identical to the baseline *Sands of Faith v2.3* data until round-trip parity and an in-game smoke test via `tools/sync.sh` pass cleanly.
- No gameplay, faction, UI, or asset changes are included in this change.

## Capabilities

### New Capabilities
- `module-system-pipeline`: Decompiles *Sands of Faith v2.3* `.txt` files into maintainable Python 3 Module System source under `src/`, compiles `src/` back to `module/`, and verifies 100% token-for-token parity against baseline `module/*.txt` plus clean game startup.

### Modified Capabilities
- None (no existing specs in `openspec/specs/`).

## Impact

- New tooling and source directories: `tools/decomp_cli/`, `tools/build.py`, `tools/verify_roundtrip.py`, and `src/`.
- `module/` remains untouched during setup and must match baseline token-for-token after the initial pipeline run (`variable_uses.txt` usage counters excepted).
- Unblocks all future V2 feature specs (commoner progression, household/advisors, companion loyalty, living diplomacy/dynasty, and UI improvements).
