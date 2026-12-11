@echo off
rem Double-click this file in the folder of ONE Studio window.
rem It starts that window's bridge, adds it to the session list, and prints
rem STUDIO SESSION READY with the place id. Leave the window open.
setlocal
cd /d "%~dp0..\.."
where py >nul 2>nul
if errorlevel 1 goto use_python
py -3 scripts\playtest\studio_hub.py start %*
goto done
:use_python
python scripts\playtest\studio_hub.py start %*
:done
echo.
pause
