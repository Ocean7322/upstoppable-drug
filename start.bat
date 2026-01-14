@echo off
chcp 65001 >nul
title Unstoppable Drugs - Starting...
echo.
echo   ========================================
echo        药不能停 - 服药提醒助手
echo   ========================================
echo.
echo   Starting application...
echo   Open in browser: http://localhost:8501
echo.
echo   Press Ctrl+C to stop
echo   ----------------------------------------
echo.

cd /d "%~dp0"
"%~dp0venv\Scripts\python.exe" -m streamlit run app.py --server.headless true --server.port 8501
pause
