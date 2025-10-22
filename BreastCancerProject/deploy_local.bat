@echo off
echo ================================
echo Breast Cancer Predictor
echo Local Deployment Script
echo ================================
echo.

echo [1/3] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo.

echo [2/3] Training model...
python train_model.py
if errorlevel 1 (
    echo ERROR: Failed to train model
    pause
    exit /b 1
)
echo.

echo [3/3] Starting Streamlit app...
echo.
echo ================================
echo App will open in your browser
echo URL: http://localhost:8501
echo Press Ctrl+C to stop the server
echo ================================
echo.

streamlit run app.py

