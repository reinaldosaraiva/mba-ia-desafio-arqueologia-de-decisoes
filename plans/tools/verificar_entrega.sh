#!/usr/bin/env bash
# Verificação mecânica da entrega, com as checagens do enunciado que dá para fazer por comando.
# Uso: bash plans/tools/verificar_entrega.sh [adrs|indice|hld|c4|tudo]
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
python3 plans/tools/verificar_entrega.py "$@"
