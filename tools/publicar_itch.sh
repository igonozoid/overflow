#!/usr/bin/env bash
# Gera os builds e envia ao itch.io com o butler (já logado nesta máquina).
# A página do jogo precisa existir antes (itch.io/game/new, ver docs/itch/PAGINA.md).
# Uso: tools/publicar_itch.sh [versão]
set -euo pipefail
cd "$(dirname "$0")/.."
ITCH_USER="${ITCH_USER:-igonoz}"
ITCH_GAME="${ITCH_GAME:-overflow}"
[ -f .env ] && source .env
VERSAO="${1:-$(grep -oP 'version/name="\K[^"]+' export_presets.cfg | head -1)}"
mkdir -p build/linux build/windows build/android
godot --headless --path . --export-release "Linux" build/linux/OverFlow.x86_64
godot --headless --path . --export-release "Windows Desktop" build/windows/OverFlow.exe
godot --headless --path . --export-debug "Android" build/android/OverFlow.apk
rm -f build/android/*.idsig
butler push build/linux "$ITCH_USER/$ITCH_GAME:linux" --userversion "$VERSAO"
butler push build/windows "$ITCH_USER/$ITCH_GAME:windows" --userversion "$VERSAO"
butler push build/android/OverFlow.apk "$ITCH_USER/$ITCH_GAME:android" --userversion "$VERSAO"
butler status "$ITCH_USER/$ITCH_GAME"
