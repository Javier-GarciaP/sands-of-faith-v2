# module-system-pipeline Specification

## Purpose

Provides a repeatable decompilation, compilation, and round-trip verification workflow so *Sands of Faith V2* can be developed from readable source files on Linux while guaranteeing 100% behavioral and positional parity with the baseline *Sands of Faith v2.3* module data.

## Requirements

### Requirement: Full mod decompilation into editable source files
The pipeline SHALL decompile all 27 compiled data files of the baseline *Sands of Faith v2.3* module into editable Python source modules without requiring a Windows host or GUI interaction.

#### Scenario: Clean baseline decompilation
- **WHEN** the decompiler runs against the baseline module folder targeting the source output directory
- **THEN** all 27 data files are parsed without error and produce syntactically valid Python source files alongside matching identifier definitions (`ID_*.py`)

### Requirement: Full compilation back to Warband module format
The pipeline SHALL compile the Python source tree back into Warband-compatible `.txt` module files natively using Python 3, preserving the baseline global variable ordering (`variables.txt`) and quick-string ordering (`quick_strings.txt`).

#### Scenario: Clean build from source
- **WHEN** the build command runs on the decompiled source tree
- **THEN** all 31 output `.txt` files are generated with zero compilation failures or missing identifier references

#### Scenario: Variable and quick-string stability
- **WHEN** the compiler runs with baseline `variables.txt` and `quick_strings.txt` seeded in the output target
- **THEN** existing global variable indices and quick-string identifiers remain in their exact baseline positions so saved games and unmodified scripts are not shifted

### Requirement: Automated token-for-token round-trip parity check
The pipeline SHALL provide an automated verification check comparing every compiled `.txt` file against the untouched *Sands of Faith v2.3* baseline token-by-token (allowing floating-point rounding equivalence within `1e-5` and ignoring compiler usage counters in `variable_uses.txt`).

#### Scenario: Baseline parity passes 100%
- **WHEN** the verification script compares a fresh build of the unmodified decompiled source against the baseline `module/*.txt`
- **THEN** all 30 gameplay and data `.txt` files match 100% of their token counts and token values, and the verification command exits with code 0

#### Scenario: Accidental ID shift or opcode mismatch is caught
- **WHEN** a compiled `.txt` file differs in token count or any non-float-equivalent token from baseline
- **THEN** the verification script prints the filename, token index, and context diff, and exits with a non-zero status

### Requirement: In-game startup verification
The rebuilt module files SHALL load cleanly in *Mount & Blade: Warband* (via `tools/sync.sh`) without script opcode errors or startup crashes.

#### Scenario: Smoke test in Warband bottle
- **WHEN** the verified compiled output is synced to the game folder and Warband launches *Sands of Faith V2*
- **THEN** the main menu and a new campaign start without `rgl_log.txt` script/data errors
