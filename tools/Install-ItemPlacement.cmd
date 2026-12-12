@echo off
python -B "%~dp0install_item_placement.py" install --launcher %*
set "result=%errorlevel%"
if "%~1"=="" pause
exit /b %result%
