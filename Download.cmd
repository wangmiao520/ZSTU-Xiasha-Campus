@echo off
setlocal
rem MIT - wangmiao520 - Xiasha Campus v1.1.0
set "helper=%~dp0download.py"
set "bundled=%ProgramFiles%\Blender Foundation\Blender 4.4\4.4\python\bin\python.exe"
if not exist "%helper%" (
    echo Extract the source ZIP first. download.py is missing.
    pause
    exit /b 1
)
if exist "%bundled%" (
    "%bundled%" -I -X utf8 "%helper%" --output "%~dp0."
) else (
    py -3 -I -X utf8 "%helper%" --output "%~dp0."
)
set "status=%errorlevel%"
if not "%status%"=="0" echo Use Python 3.9+ or Blender 4.4. Run again to resume.
pause
exit /b %status%
