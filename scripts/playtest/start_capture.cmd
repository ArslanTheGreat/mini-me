@echo off
rem Double-click this file on the Windows PC that has Roblox Studio open.
rem It starts the capture bridge and a cloudflared tunnel, then prints the two
rem values to save in Freebuff under Settings > Project settings > Secrets.
setlocal
cd /d "%~dp0..\.."
where py >nul 2>nul
if errorlevel 1 goto use_python
py -3 scripts\playtest\start_capture.py %*
goto done
:use_python
python scripts\playtest\start_capture.py %*
:done
echo.
pause
