@echo off
REM Batch script to run the URL Threat Detection application

echo ========================================
echo URL Threat Detection System
echo ========================================
echo.

REM Check if Python is available
python.exe --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo.
    echo Please install Python from:
    echo https://www.python.org/downloads/
    echo.
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo Step 1: Installing/Updating dependencies...
python.exe -m pip install --upgrade pip
python.exe -m pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo Step 2: Checking if models are trained...
if not exist "models\cnn_model.h5" (
    echo Models not found. Starting training...
    echo This will download the Kaggle dataset and may take a while...
    python.exe train_models.py
    if %errorlevel% neq 0 (
        echo ERROR: Training failed
        pause
        exit /b 1
    )
) else (
    echo Models found! Skipping training.
)

echo.
echo Step 3: Starting Streamlit application...
echo The app will open in your browser automatically.
echo.
python.exe -m streamlit run app.py

pause
