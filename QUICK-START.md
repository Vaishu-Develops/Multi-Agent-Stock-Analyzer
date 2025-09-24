# 🚀 Quick Start Guide - Financial Analyst AI

## ⚡ **Fastest Method (Manual - Always Works)**

### **Step 1: Start API Server**
```powershell
# Open PowerShell/Terminal 1
cd D:\FinancialAnalyst
python api_server.py
```
**Wait for**: `INFO: Uvicorn running on http://0.0.0.0:8000`

### **Step 2: Start Frontend**
```powershell
# Open PowerShell/Terminal 2
cd D:\FinancialAnalyst\frontend\frontend-main
npm run dev
```
**Wait for**: `Local: http://localhost:5173/`

### **Step 3: Open App**
- Open browser: http://localhost:5173
- Test with stock symbol: AAPL, MSFT, GOOGL

---

## 🔧 **Alternative Methods**

### **Method 1: PowerShell Script (Recommended)**
```powershell
cd D:\FinancialAnalyst
.\start-all.ps1
```

### **Method 2: Batch File**
```cmd
cd D:\FinancialAnalyst
start-all.bat
```

### **Method 3: VS Code Tasks**
1. Open VS Code in project folder
2. Press `Ctrl+Shift+P`
3. Type "Tasks: Run Task"
4. Select "Start All Servers"

---

## 🛠️ **Troubleshooting**

### **Problem: API 500 Errors with Batch Files**
**Solution**: Use manual method (Step 1 & 2 above)

### **Problem: "Module not found" errors**
**Solution**: 
```powershell
conda activate finance-ai-env
pip install fastapi uvicorn yfinance pydantic python-dotenv
```

### **Problem: Frontend won't start**
**Solution**:
```powershell
cd D:\FinancialAnalyst\frontend\frontend-main
npm install --legacy-peer-deps
npm run dev
```

### **Problem: CORS errors**
**Solution**: Make sure both servers are running on correct ports
- API: http://localhost:8000
- Frontend: http://localhost:5173

---

## ✅ **Verification Steps**

1. **Check API**: http://localhost:8000/health
2. **Check Frontend**: http://localhost:5173
3. **Test Analysis**: Enter "AAPL" in the app

---

## 🎯 **Daily Workflow**

### **Starting Work:**
1. Open 2 terminals
2. Run API command in Terminal 1
3. Run Frontend command in Terminal 2
4. Open http://localhost:5173

### **Stopping Work:**
1. Press `Ctrl+C` in both terminals
2. Close terminals

**The manual method always works and avoids batch file issues!** 🎉
