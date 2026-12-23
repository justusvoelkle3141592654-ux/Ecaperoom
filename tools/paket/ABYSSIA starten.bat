@echo off
chcp 65001 >nul
title ABYSSIA
cd /d "%~dp0"
set "N=%~dp0laufzeit\node.exe"
if not exist "%N%" set "N=node"
"%N%" "%~dp0spiel\server.mjs" --oeffnen
echo.
echo ABYSSIA wurde beendet. Falls oben ein Fehler steht: Bitte ANLEITUNG.txt lesen.
pause
