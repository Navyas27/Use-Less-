$ErrorActionPreference = "Stop"

Write-Host "🚀 Starting Use(Less) with SQLite..."

# Fix PATH for Node in this session just in case
$env:Path = "C:\Program Files\nodejs;" + [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")

Write-Host "▶ Starting FastAPI backend in a new window..."
Start-Process -FilePath "cmd.exe" -ArgumentList "/k", ".\venv\Scripts\uvicorn.exe app.main:app --host localhost --port 8000 --reload" -WorkingDirectory ".\backend"

Write-Host "▶ Starting chat server in a new window..."
Start-Process -FilePath "cmd.exe" -ArgumentList "/k", "`"C:\Program Files\nodejs\node.exe`" index.js" -WorkingDirectory ".\chat-server"

Write-Host "▶ Starting frontend in a new window..."
Start-Process -FilePath "cmd.exe" -ArgumentList "/k", "set PATH=C:\Program Files\nodejs;%PATH% & npm run dev" -WorkingDirectory ".\frontend"

Write-Host "`n✅ All services have been launched!"
Write-Host "   Frontend: http://localhost:5173"
Write-Host "   API:      http://localhost:8000"
Write-Host "   API Docs: http://localhost:8000/docs"
Write-Host "   Chat:     http://localhost:3001"
Write-Host "`nYou can close this setup window. To stop the application, just close the three black terminal windows that just opened."

Start-Sleep -Seconds 5
