# 🚀 Quick Start Guide

## Step 1: Install Dependencies (if not already installed)

```bash
cd d:\Management
pip install -r requirements.txt
```

## Step 2: Launch the Dashboard

### Option A: Using the launcher script (Windows)
```bash
launch_dashboard.bat
```

### Option B: Manual launch
```bash
cd Python_files
streamlit run Home.py
```

## Step 3: Navigate to Dashboards

Once Streamlit opens in your browser:

1. **Login** (if required)
2. In the **sidebar**, you'll see:
   - 📊 **Dashboard** - Click to view KPI metrics
   - 📈 **Analytics_Hub** - Click to view advanced analytics

## 🎯 What You'll See

### 📊 Dashboard Page Features:
- ✅ 4 animated KPI cards with gradients
- ✅ Circular health gauge (0-100%)
- ✅ Real-time RFID activity feed
- ✅ Stock level charts
- ✅ Theme toggle

### 📈 Analytics Hub Features:
- ✅ Demand heatmap (day × hour)
- ✅ Product correlation matrix
- ✅ Animated forecast time series
- ✅ Interactive treemap
- ✅ Key insights panel

## 🎨 Customize

- Toggle **Dark/Light mode** in the sidebar
- Select different **color schemes** in Analytics Hub
- Filter by **product category** in heatmap
- Adjust **animation speed** in time series

## 📝 Data Files

The dashboards read from:
- `Python_files/inventory.csv`
- `Python_files/rfid_data.csv`

If these files are missing, synthetic sample data will be generated automatically.

## 🔧 Troubleshooting

### Import errors?
```bash
pip install -r requirements.txt
```

### Port already in use?
```bash
streamlit run Home.py --server.port 8502
```

### Clear cache?
In the Streamlit app: **☰ Menu → Clear Cache**

## 📚 Documentation

- Full feature guide: [DASHBOARD_GUIDE.md](DASHBOARD_GUIDE.md)
- Implementation details: [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md)
- Verification: Run `python verify_dashboard.py`

## ✅ Verification

To verify everything is set up correctly:
```bash
python verify_dashboard.py
```

You should see:
```
✓ All checks passed! Dashboard is ready to run.
```

---

**Enjoy your new interactive dashboards! 🎉**

For questions or issues, refer to the detailed documentation files.
