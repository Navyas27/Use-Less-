@echo off
SET GIT="C:\Program Files\Git\cmd\git.exe"
%GIT% add .
%GIT% commit -m "Add Vercel deployment config, serverless entry point, and static product images"
%GIT% push origin main
echo Done! Check https://github.com/Navyas27/Use-Less-
pause
