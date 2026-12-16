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
# Não publica com tradução faltando.
python3 tools/checar_traducoes.py
mkdir -p build/linux build/windows build/android build/macos
godot --headless --path . --export-release "Linux" build/linux/OverFlow.x86_64
godot --headless --path . --export-release "Windows Desktop" build/windows/OverFlow.exe
# Mac universal (Intel e Apple Silicon), assinatura ad-hoc, sem notarização da Apple.
godot --headless --path . --export-release "macOS" build/macos/OverFlow.zip
# APK de release assinado com a chave guardada fora do repositório; sem ela,
# sai um APK de teste (com anúncios de teste).
CHAVE="$HOME/.android-keys/overflow-release.env"
if [ -f "$CHAVE" ]; then
  set -a; source "$CHAVE"; set +a
  godot --headless --path . --export-release "Android" build/android/OverFlow.apk
else
  godot --headless --path . --export-debug "Android" build/android/OverFlow.apk
fi
rm -f build/android/*.idsig
butler push build/linux "$ITCH_USER/$ITCH_GAME:linux" --userversion "$VERSAO"
butler push build/windows "$ITCH_USER/$ITCH_GAME:windows" --userversion "$VERSAO"
butler push build/android/OverFlow.apk "$ITCH_USER/$ITCH_GAME:android" --userversion "$VERSAO"
butler push build/macos/OverFlow.zip "$ITCH_USER/$ITCH_GAME:mac" --userversion "$VERSAO"
# Modelo de tradução para a comunidade, sempre junto com a versão do jogo.
butler push docs/traducao/modelo.csv "$ITCH_USER/$ITCH_GAME:modelo-de-traducao" --userversion "$VERSAO"
butler status "$ITCH_USER/$ITCH_GAME"
