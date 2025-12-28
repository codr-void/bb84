@echo off
setlocal EnableExtensions

REM ==============================================================
REM BB84 QKD Demo Menu (Windows)
REM
REM Put this BAT file in your BB84 project folder (same level as:
REM   venv\, alice.py, bob.py, run_bb84_full.py, run_bb84_eve_demo.py, channel\
REM ===============================================================

set "PROJ=%~dp0"
set "PY=%PROJ%venv\Scripts\python.exe"

if not exist "%PY%" (
  echo ERROR: venv python not found at:
  echo   %PY%
  echo.
  echo Fix: create the venv in this folder:
  echo   python -m venv venv
  echo   venv\Scripts\activate
  echo   pip install amazon-braket-sdk numpy
  echo.
  pause
  exit /b 1
)

if not exist "%PROJ%channel" mkdir "%PROJ%channel"

:menu
cls
echo ==========================================
echo   BB84 QKD Demo (Braket Local Simulation)
echo   Project: %PROJ%
echo ==========================================
echo.
echo  1^) Two-window demo (Alice + Bob)
echo  2^) Full pipeline (QBER + Golay + Privacy Amplification)
echo  3^) Clean (channel outputs + caches)
echo  4^) Eve demo (intercept-resend attack)
echo  0^) Exit
echo.
set /p CHOICE=Choose an option [0-4] :

if "%CHOICE%"=="1" goto run_two
if "%CHOICE%"=="2" goto run_full
if "%CHOICE%"=="3" goto clean
if "%CHOICE%"=="4" goto eve
if "%CHOICE%"=="0" goto end

echo Invalid choice. Press any key...
pause >nul
goto menu

:run_two
cls
echo Starting two windows...
start "BB84 - Alice" cmd /k ""%PY%" "%PROJ%alice.py""
start "BB84 - Bob" cmd /k ^
"echo Waiting for Alice channel files... & ^
:loop & ^
if not exist ""%PROJ%channel\alice_states.npy"" (timeout /t 1 >nul & goto loop) & ^
if not exist ""%PROJ%channel\encoding_basis.npy"" (timeout /t 1 >nul & goto loop) & ^
echo Running Bob... & ^
""%PY%"" ""%PROJ%bob.py"" & ^
echo. & echo Bob finished. Press any key to close. & pause >nul"
echo.
echo Windows opened. Press any key to return to menu...
pause >nul
goto menu

:run_full
cls
echo Running full pipeline...
"%PY%" "%PROJ%run_bb84_full.py"
echo.
pause
goto menu

:eve
cls
echo Running Eve intercept-resend demo...
"%PY%" "%PROJ%run_bb84_eve_demo.py"
echo.
pause
goto menu

:clean
cls
echo Cleaning channel outputs and caches...
if exist "%PROJ%channel\*.npy" del /q "%PROJ%channel\*.npy"
if exist "%PROJ%__pycache__" rmdir /s /q "%PROJ%__pycache__"
if exist "%PROJ%utils\__pycache__" rmdir /s /q "%PROJ%utils\__pycache__"
echo Done.
pause
goto menu

:end
echo Bye!
endlocal
exit /b 0
