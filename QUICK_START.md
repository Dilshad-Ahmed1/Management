# 🚀 QUICK START GUIDE
## Get Your Dashboard Running in 60 Seconds

---

## ⚡ ONE-CLICK LAUNCH (Windows)

**Double-click this file:**
```
launch_app.bat
```

✅ That's it! The app will validate and launch automatically.

---

## 🖥️ MANUAL LAUNCH

### **Step 1: Open Terminal**
Press `Win + R`, type `cmd`, press Enter

### **Step 2: Navigate to Project**
```bash
cd D:\Management
```

### **Step 3: Run Application**
```bash
streamlit run Python_files\Home.py
```

### **Step 4: Open Browser**
The dashboard opens automatically at: **http://localhost:8501**

---

## 🔐 LOGIN

Use credentials from `Python_files/passwords.csv`

**Example:**
- Username: `admin`
- Password: `[check your CSV file]`

---

## 🧭 NAVIGATION

After login, you'll see the main dashboard with buttons:

### **Core Modules:**
1. **Inventory & Stock Management** → Manage products
2. **Forecast & Planning** → Demand forecasting

### **Analytics Dashboards:**
3. **📈 KPI Dashboard** → Real-time metrics & gauges
4. **🔍 Analytics Hub** → Heatmaps & correlations
5. **📊 Economics Analysis** → Supply-demand curves
6. **🎯 Strategic Analysis** → BCG Matrix & Porter's Five Forces

Click any button or use the sidebar to navigate between pages.

---

## ⚠️ TROUBLESHOOTING

### **Problem: Port Already in Use**
```bash
# Run on different port:
streamlit run Python_files\Home.py --server.port 8502
```

### **Problem: Module Not Found**
```bash
# Install dependencies:
pip install -r requirements.txt
```

### **Problem: CSV Not Found**
- Ensure CSV files are in `D:\Management\Python_files\`
- App will use sample data as fallback (non-critical)

---

## ✅ VALIDATION (Optional)

Before launching, verify everything is configured correctly:

```bash
python validate_and_run.py
```

Should show: **5/5 checks passed ✓**

---

## 🛑 STOPPING THE SERVER

Press **Ctrl + C** in the terminal window.

---

## 📊 DASHBOARD FEATURES

### **KPI Dashboard**
- 4 animated metric cards
- Inventory health gauge
- Real-time RFID feed

### **Analytics Hub**
- Demand heatmap (Day × Hour)
- Correlation matrix
- Animated time series
- Category treemap

### **Economics Analysis**
- Demand-Supply curves
- Price elasticity calculator
- Equilibrium simulator
- Scenario presets

### **Strategic Analysis**
- BCG Matrix (4 quadrants)
- Porter's Five Forces
- Product lifecycle
- Strategy advisor

---

## 💾 DATA FILES

All data stored in `Python_files/`:
- `inventory.csv` - Product stock levels
- `rfid_data.csv` - Scan events
- `passwords.csv` - User credentials
- `members_info.csv` - User details

Edit these files to update dashboard data.

---

## 📞 NEED HELP?

1. Run validation: `python validate_and_run.py`
2. Check `DEBUGGING_REPORT.md` for detailed troubleshooting
3. Verify all files are in correct directories

---

## 🎉 YOU'RE READY!

**Launch command:**
```
launch_app.bat
```

**OR**

```
streamlit run Python_files\Home.py
```

Enjoy your Management Dashboard! 📊
