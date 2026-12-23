@echo off
echo ===================================================
echo   ShikshaSetu - Bridging Students to Success
echo ===================================================
echo.
echo [1/4] Running Member 1 - Regression Pipeline...
python member1_regression\regression.py
if errorlevel 1 exit /b 1

echo.
echo [2/4] Running Member 2 - Classification Pipeline...
python member2_classification\classification.py
if errorlevel 1 exit /b 1

echo.
echo [3/4] Running Member 3 - Clustering Pipeline...
python member3_clustering\clustering.py
if errorlevel 1 exit /b 1

echo.
echo [4/4] Launching Member 4 - ShikshaSetu Dashboard...
streamlit run member4_dashboard\app.py
