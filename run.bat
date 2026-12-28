@echo off
REM run.bat - avtomaticheskiy zapusk proekta na Windows:
REM 1) sozdaet virtualnoe okruzhenie (esli ego net)
REM 2) aktiviruet ego
REM 3) ustanavlivaet zavisimosti iz requirements.txt
REM 4) zapuskaet prilozhenie

cd /d "%~dp0"

set VENV_DIR=venv
set APP=hello_window.py

REM --- 1. Sozdanie virtualnogo okruzheniya ---
if not exist "%VENV_DIR%\Scripts\activate.bat" (
    echo >> Virtualnoe okruzhenie ne naideno. Sozdayu...
    py -3 -m venv %VENV_DIR%
)

REM --- 2. Aktivaciya virtualnogo okruzheniya ---
echo >> Aktiviruyu virtualnoe okruzhenie...
call "%VENV_DIR%\Scripts\activate.bat"

REM --- 3. Ustanovka zavisimostey ---
if exist requirements.txt (
    echo >> Ustanavlivayu zavisimosti...
    pip install --quiet -r requirements.txt
)

REM --- 4. Zapusk prilozheniya ---
echo >> Zapuskayu %APP%...
python %APP%
