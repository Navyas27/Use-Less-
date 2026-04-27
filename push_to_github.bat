@echo off
SET GIT="C:\Program Files\Git\cmd\git.exe"
SET REMOTE=https://github.com/Navyas27/Use-Less-.git

echo Initializing repository...
%GIT% init

echo Configuring user...
%GIT% config user.name "Navyas27"
%GIT% config user.email "navyas27@users.noreply.github.com"

echo Adding files...
%GIT% add .

echo Committing...
%GIT% commit -m "Initial commit: Use(Less) peer-to-peer rental platform"

echo Setting remote...
%GIT% branch -M main
%GIT% remote remove origin 2>nul
%GIT% remote add origin %REMOTE%

echo Pushing to GitHub...
%GIT% push -u origin main

echo Done! Check https://github.com/Navyas27/Use-Less-
pause
