@echo off
echo ========================================
echo AI Co-Pilot: Driving Decision Agent
echo ========================================
echo.

echo Step 1: Training AI Model...
python train_model.py
echo.

if %ERRORLEVEL% NEQ 0 (
    echo Error training model!
    pause
    exit /b 1
)

echo Step 2: Launching Dashboard...
echo.
echo Dashboard will open in your browser at http://localhost:8501
echo Press Ctrl+C to stop the application
echo.

streamlit run app.py

pause
