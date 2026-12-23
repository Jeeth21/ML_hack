@echo off
echo ===================================================
echo   ShikshaSetu v2.0 - React + Three.js + FastAPI
echo ===================================================
echo.
echo Starting FastAPI Backend on http://localhost:8000 ...
start "ShikshaSetu FastAPI Backend" cmd /k "uvicorn backend.main:app --reload --port 8000"

echo Starting React + Vite Frontend on http://localhost:5173 ...
start "ShikshaSetu React Frontend" cmd /k "cd frontend && npm run dev"

echo.
echo Backend Swagger Docs : http://localhost:8000/docs
echo Frontend Application : http://localhost:5173
echo Legacy Streamlit App : streamlit run member4_dashboard/app.py
