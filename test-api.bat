@echo off
echo ========================================
echo   Testing Financial Analyst AI API
echo ========================================

REM Test API health
echo 🔍 Testing API health...
powershell -Command "try { $response = Invoke-RestMethod -Uri 'http://localhost:8000/health' -TimeoutSec 5; Write-Host '✅ API Health Check: PASSED' -ForegroundColor Green; Write-Host 'Response:' $response.status } catch { Write-Host '❌ API Health Check: FAILED' -ForegroundColor Red; Write-Host 'Error:' $_.Exception.Message }"

echo.
echo 🔍 Testing stock analysis...
powershell -Command "try { $response = Invoke-RestMethod -Uri 'http://localhost:8000/analyze' -Method POST -ContentType 'application/json' -Body '{\"symbol\":\"AAPL\"}' -TimeoutSec 15; Write-Host '✅ Stock Analysis: PASSED' -ForegroundColor Green; Write-Host 'Company:' $response.company; Write-Host 'Price:' $response.latest_price } catch { Write-Host '❌ Stock Analysis: FAILED' -ForegroundColor Red; Write-Host 'Error:' $_.Exception.Message }"

echo.
echo ========================================
echo   Test Complete
echo ========================================
pause
