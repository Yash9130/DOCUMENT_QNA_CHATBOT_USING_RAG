@echo off

echo ===========================================
echo Starting Enterprise Document QnA Chatbot...
echo ===========================================

echo.
echo Starting Backend...
start cmd /k "cd /d backend && ..\myenv\Scripts\python -m uvicorn fastapi_app:app --host 127.0.0.1 --port 8000 --reload"

timeout /t 5 >nul

echo.
echo Starting Frontend...
start cmd /k "cd /d frontend && ..\myenv\Scripts\python -m streamlit run app.py"

echo.
echo ===========================================
echo Backend  : http://127.0.0.1:8000
echo Frontend : http://localhost:8501
echo ===========================================
pause