#!/usr/bin/env bash
# Crea dist/ con un .zip por skill (para subir en Claude.ai > Personalizar > Skills)
# y sustanciador.plugin con el plugin completo (las 6 skills juntas, para Cowork).
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf dist
mkdir -p dist
for dir in skills/*/; do
  name=$(basename "$dir")
  (cd skills && zip -qr "../dist/${name}.zip" "$name" -x '*/__pycache__/*' '*/test_*.py' '*.DS_Store')
done
zip -qr dist/sustanciador.plugin .claude-plugin skills plantillas README.md CONECTORES.md -x '*/__pycache__/*' '*.DS_Store' '*/test_*.py'
cp plantillas/tablero-del-despacho.xlsx evals/casos/S1-expediente-altamira.md dist/
ls -1 dist
