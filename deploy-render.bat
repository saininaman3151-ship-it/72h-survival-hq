@echo off
cd /d "%~dp0"
git init
git config user.email "survival@72h.local"
git config user.name "72H Bot"
git add .
git commit -m "72h dashboard deploy"
echo.
echo ========================================
echo NEXT STEPS (run these commands):
echo ========================================
echo 1. Go to https://github.com and create a NEW repo named "72h-survival-hq"
echo 2. Then run these commands:
echo.
echo    git remote add origin https://github.com/YOUR_USERNAME/72h-survival-hq.git
echo    git branch -M main
echo    git push -u origin main
echo.
echo 3. Go to https://render.com
echo    - Click "New +" > "Static Site"
echo    - Connect your GitHub repo "72h-survival-hq"
echo    - Build Command: (leave empty)
echo    - Publish Directory: .
echo    - Click "Create Static Site"
echo.
echo 4. Your live URL will be: https://72h-survival-hq.onrender.com
echo.
pause