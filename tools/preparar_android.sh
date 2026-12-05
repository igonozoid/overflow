#!/usr/bin/env bash
# Instala o template de build do Android (Gradle) em android/build, exigido
# pelo plugin do AdMob. Rode uma vez depois de clonar o repositório.
set -e
cd "$(dirname "$0")/.."
V="$(godot --version | cut -d. -f1-4)"
T="$HOME/.local/share/godot/export_templates/${V}/android_source.zip"
mkdir -p android/build
unzip -q -o "$T" -d android/build
printf '%s' "${V}" > android/.build_version
touch android/build/.gdignore
echo "Template Android ${V} instalado em android/build."
