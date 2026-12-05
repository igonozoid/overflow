#!/usr/bin/env bash
# Gera o APK de teste no próprio computador, sem GitHub Actions.
# Com o celular ligado no USB (depuração USB ativada), também instala nele.
# Uso: tools/apk.sh [instalar]
set -e
cd "$(dirname "$0")/.."
mkdir -p build/android
godot --headless --path . --export-debug "Android" build/android/OverFlow.apk
echo "APK pronto: build/android/OverFlow.apk"
if [ "$1" = "instalar" ]; then
  ~/Android/Sdk/platform-tools/adb install -r build/android/OverFlow.apk
fi
