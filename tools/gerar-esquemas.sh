#!/usr/bin/env bash
# Gera CLAUDE.md e GEMINI.md a partir de tools/esquema.base.md (fonte única).
set -euo pipefail
cd "$(dirname "$0")/.."
gen() { sed -e "s|{{AGENTE}}|$1|g" -e "s|{{ARQUIVO}}|$2|g" -e "s|{{FERRAMENTA}}|$3|g" tools/esquema.base.md > "$2"; echo "gerado $2"; }
gen claude CLAUDE.md "Claude Code"
gen gemini GEMINI.md "Gemini CLI"
