@echo off
setlocals

:: ...existing code...
pushd %~dp0\..
if not exist ".venv" (
    python -m venv .venv
)

.venv\Scripts\python.exe -m pip install --upgrade pip
.venv\Scripts\python.exe -m pip install -r "%~dp0\..\requirements.txt"

echo Dependencias instaladas.
echo Ejecutar: .venv\Scripts\activate.bat ^& python app/main.py
popd
endlocal