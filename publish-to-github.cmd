@echo off
REM ============================================================
REM  Publishes the Valuation Models to GitHub.
REM  First create an EMPTY public repo (no README/license/gitignore):
REM     https://github.com/SixSigmaEngineer/valuation-models
REM  Then double-click this file.
REM ============================================================
setlocal
cd /d "%~dp0"
where git >nul 2>nul || (echo ERROR: git not installed. https://git-scm.com/download/win & pause & exit /b 1)

if exist ".git" rd /s /q ".git"
git init
git config user.name "Kyle Kramer"
git config user.email "kfkramer1@gmail.com"
git add -A
git commit -m "Valuation Models: 73 valuation models in Python + Excel"
git branch -M main
git remote add origin https://github.com/SixSigmaEngineer/valuation-models.git
git push -u origin main
if errorlevel 1 (
  echo.
  echo !! Push failed. Create the empty repo on GitHub first, then re-run.
)
echo.
echo Done. Refresh the GitHub page to confirm.
pause
