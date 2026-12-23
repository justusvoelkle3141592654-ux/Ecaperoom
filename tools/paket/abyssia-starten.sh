#!/bin/sh
# Start unter Linux und macOS. Voraussetzung: Node.js ab Version 20.
cd "$(dirname "$0")" || exit 1
command -v node >/dev/null || { echo "Bitte zuerst Node.js installieren: https://nodejs.org"; exit 1; }
exec node spiel/server.mjs --oeffnen
