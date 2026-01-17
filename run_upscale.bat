@echo off
if "%~1"=="" (
    echo ICOファイルをこのバッチファイルにドラッグ＆ドロップしてください。
    pause
    exit /b
)

python "%~dp0upscale_ico.py" "%~1"
pause
