@echo off
echo.
echo ========================================================
echo        Starting Use(Less) Local Environment 
echo ========================================================
echo.

:: Ensure Node is accessible
set "PATH=C:\Program Files\nodejs;%PATH%"

echo [1/3] Starting FastAPI backend...
start cmd /k "cd backend && .\venv\Scripts\uvicorn.exe app.main:app --host localhost --port 8000 --reload"

echo [2/3] Starting chat server...
start cmd /k "cd chat-server && node index.js"

echo [3/3] Starting React frontend...
start cmd /k "cd frontend && npm run dev"

echo.
echo ========================================================
echo   All services have been launched!
echo.
echo   Frontend: http://localhost:5173
echo   API:      http://localhost:8000
echo   API Docs: http://localhost:8000/docs
echo   Chat:     http://localhost:3001
echo.
echo   To stop the application, close the three black windows.
echo ========================================================
echo.
pause
