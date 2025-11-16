#!/usr/bin/env bash
set -e

# Added: Quick install instructions (PowerShell / CMD / WSL)
# PowerShell:
#   python -m venv .venv
#   .\.venv\Scripts\Activate.ps1
#   pip install --upgrade pip
#   pip install -r "c:\Users\ander\Desktop\apoi proyect\requirements.txt"
# CMD:
#   python -m venv .venv
#   .\.venv\Scripts\activate.bat
#   pip install -r "c:\Users\ander\Desktop\apoi proyect\requirements.txt"
# WSL / Linux:
#   python3 -m venv .venv
#   source .venv/bin/activate
#   pip install -r "c:\Users\ander\Desktop\apoi proyect\requirements.txt"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$SCRIPT_DIR/.."
cd "$PROJECT_ROOT"

if [ ! -d ".venv" ]; then
  python3 -m venv .venv
fi

.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r "$PROJECT_ROOT/requirements.txt"

echo "Dependencias instaladas. Ejecuta: source .venv/bin/activate && python app/main.py"