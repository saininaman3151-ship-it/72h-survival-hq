@echo off
title 72H DEPLOY TO RENDER
cd /d "%~dp0"

echo ========================================
echo 72H SURVIVAL HQ - DEPLOY TO RENDER
echo ========================================
echo.
echo This will:
echo 1. Initialize git repo
echo 2. Commit all files
echo 3. Push to GitHub (you need to create repo first)
echo 4. Deploy to Render (free, live URL forever)
echo.

REM Check if git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Git not installed. Install from https://git-scm.com/
    pause
    exit /b 1
)

echo Step 1: Initialize git...
git init >nul 2>&1
git config user.email "deploy@72h.local"
git config user.name "72H Deploy"
git add .
git commit -m "72h survival hq deploy" >nul 2>&1

echo Step 2: Create GitHub repo
echo.
echo ACTION REQUIRED: Go to https://github.com/new
echo Repository name: 72h-survival-hq
echo Description: 72H Survival HQ Dashboard
echo Public/Private: your choice
echo DO NOT initialize with README, .gitignore, or license
echo Click "Create repository"
echo.
set /p GH_USER=Enter your GitHub username:
if "%GH_USER%"=="" (
    echo ERROR: GitHub username required
    pause
    exit /b 1
)

echo.
echo Step 3: Push to GitHub...
git remote add origin https://github.com/%GH_USER%/72h-survival-hq.git
git branch -M main
git push -u origin main

echo.
echo ========================================
echo GITHUB DONE! Now deploy to Render:
echo ========================================
echo.
echo 1. Go to https://render.com
echo 2. Click "New +" > "Static Site"
echo 3. Connect GitHub > Select "72h-survival-hq"
echo 4. Settings:
echo    - Name: 72h-survival-hq
echo    - Build Command: (leave EMPTY)
echo    - Publish Directory: .
echo 5. Click "Create Static Site"
echo.
echo 6. Wait 2-3 minutes for deploy
echo 7. Your LIVE URL: https://72h-survival-hq.onrender.com
echo.
echo PASSWORD: SURVIVE72
echo.
echo ========================================
echo ALSO DEPLOY SEND INTERFACE:
echo ========================================
echo Same steps, but Publish Directory: . (same repo)
echo It will be at: https://72h-survival-hq.onrender.com/send-interface.html
echo.
pause