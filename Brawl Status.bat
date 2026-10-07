@echo off
cd /d "%~dp0research"
"%~dp0.venv\Scripts\python.exe" -m brawltool.status_server
if errorlevel 1 pause
