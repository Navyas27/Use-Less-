@echo off
SET GIT="C:\Program Files\Git\cmd\git.exe"
%GIT% add .
%GIT% commit -m "Add render.yaml and open CORS for deployment"
%GIT% push origin main
echo Done!
