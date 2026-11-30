#!/usr/bin/env bash
# Mirror ./module into the game's Modules folder so the mod can be tested.
# Usage: GAME_MODULES="/path/to/Mount&Blade Warband/Modules" ./tools/sync.sh
set -euo pipefail

SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)/module"

if [[ -n "${GAME_MODULES:-}" ]]; then
    MODULES="$GAME_MODULES"
elif [[ -d "$HOME/.steam/steam/steamapps/common/MountBlade Warband/Modules" ]]; then
    MODULES="$HOME/.steam/steam/steamapps/common/MountBlade Warband/Modules"
else
    MODULES="$HOME/.local/share/bottles/bottles/Mound-and-Blade/drive_c/Program Files (x86)/Mount&Blade Warband/Modules"
fi

DEST="$MODULES/Sands of Faith V2"

if [[ ! -d "$MODULES" ]]; then
    echo "Modules folder not found: $MODULES" >&2
    echo "Set GAME_MODULES to the Warband Modules folder and retry." >&2
    exit 1
fi

mkdir -p "$DEST"
rsync -a --delete --info=progress2 "$SRC/" "$DEST/"
echo "Synced: $SRC"
echo "     -> $DEST"
