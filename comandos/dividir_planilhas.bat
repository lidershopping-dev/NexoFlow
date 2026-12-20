@echo off
chcp 65001 >nul
for %%I in ("%~dp0..") do set "NEXOFLOW_HOME=%%~fI"
set "PYTHONPATH=%NEXOFLOW_HOME%;%NEXOFLOW_HOME%\app;%PYTHONPATH%"
echo [ERRO] DS_GOOGLE_SHEETS_DESATIVADO. Use nexo armazenamento postgres --help.
exit /b 2
