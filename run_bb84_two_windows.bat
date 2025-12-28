@echo off
setlocal

REM --- Set project folder to the folder where this BAT file lives
set "PROJ=%~dp0"

REM --- Use venv python directly (no Activate.ps1)
set "PY=%PROJ%venv\Scripts\python.exe"

REM --- Ensure channel folder exists
if not exist "%PROJ%channel" mkdir "%PROJ%channel"

REM --- Start ALICE window
start "BB84 - Alice" cmd /k ""%PY%" "%PROJ%alice.py""

REM --- Start BOB window (wait for Alice outputs)
start "BB84 - Bob" cmd /k ^
"echo Waiting for Alice channel files... & ^
:loop & ^
if not exist "%PROJ%channel\alice_states.npy" (timeout /t 1 >nul & goto loop) & ^
if not exist "%PROJ%channel\encoding_basis.npy" (timeout /t 1 >nul & goto loop) & ^
echo Running Bob... & ^
"%PY%" "%PROJ%bob.py" & ^
echo. & echo Bob finished. Press any key to close. & pause >nul"

endlocal
