@echo off
cd /d "%~dp0"
java -jar SimuEngine.jar
if errorlevel 1 (
  echo Revisa que Java 17 o superior este instalado y en PATH.
  pause
)
