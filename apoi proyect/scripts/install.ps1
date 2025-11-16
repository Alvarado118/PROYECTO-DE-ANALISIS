param(
    [string]$ProjectRoot = (Split-Path -Parent $MyInvocation.MyCommand.Definition + "\..")
)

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

fastapi
uvicorn[standard]
sqlalchemy
alembic
psycopg2-binary
python-dotenv

Write-Output "Project root: $ProjectRoot"
Set-Location $ProjectRoot

if (-Not (Test-Path ".venv")) {
    python -m venv .venv
}

# Use the venv's python to install (no need to Activate)
$venvPython = Join-Path $ProjectRoot ".venv\Scripts\python.exe"
if (-Not (Test-Path $venvPython)) {
    Write-Error "No se encontró python en .venv. Asegúrate de tener python en PATH."
    exit 1
}

& $venvPython -m pip install --upgrade pip
& $venvPython -m pip install -r "$ProjectRoot\requirements.txt"

Write-Output "Dependencias instaladas. Para ejecutar:"
Write-Output "  PowerShell: .\.venv\Scripts\Activate.ps1 ; python app/main.py"
Write-Output "  o: uvicorn app.main:app --reload --host 127.0.0.1 --port 8000"