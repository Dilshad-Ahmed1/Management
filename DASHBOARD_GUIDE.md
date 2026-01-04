# Dashboard Pages Usage Guide

## 🎯 Overview
This application now includes two advanced Streamlit dashboard pages with interactive visualizations and real-time analytics.

## 📊 KPI Dashboard (`pages/Dashboard.py`)

### Features:
1. **4 Animated KPI Cards:**
   - **Total Stock Value** - Shows total inventory value with delta indicator
   - **Items Below Reorder Point** - Red warning with pulsing animation for critical alerts
   - **Forecast Accuracy %** - Color-coded (green/yellow/red) based on performance
   - **RFID Scans Today** - Real-time scan count with trend indicator

2. **Inventory Health Gauge:**
   - Circular gauge chart (0-100%) showing overall inventory health
   - Color-coded zones (red/yellow/green)
   - Delta comparison to target

3. **Real-Time Activity Feed:**
   - Last 10 RFID scan events
   - Timestamps and product names
   - Styled as a notification panel

4. **Inventory Breakdown Charts:**
   - Bar chart of stock levels by product
   - Pie chart of inventory distribution

5. **Custom Styling:**
   - Gradient backgrounds (blue, red, green, orange)
   - Hover animations and shadows
   - Dark/Light theme toggle

## 📈 Analytics Hub (`pages/Analytics_Hub.py`)

### Features:

#### 1. Demand Heatmap
- Product demand by day of week (Y-axis) vs hour of day (X-axis)
- Warm color gradient (yellow to dark red)
- Interactive hover tooltips
- Category filter dropdown

#### 2. Product Correlation Matrix
- Shows which products are frequently ordered together
- Diverging color palette (red/blue)
- Interactive drill-down functionality
- Correlation values displayed in cells

#### 3. Animated Time Series
- Demand forecast visualization (actual vs predicted)
- Shaded confidence interval
- Play/pause animation controls
- Accuracy metrics (MAE, RMSE)

#### 4. Treemap Visualization
- Inventory distribution by category and product
- Box size by quantity
- Color by stock status (green=healthy, yellow=low, red=critical)
- Click-to-zoom functionality

#### 5. Key Insights Panel
- Peak demand times analysis
- Product bundling opportunities
- Stock alerts and recommendations

## 🚀 How to Run

### From the Streamlit App:
1. Start the main application:
   ```bash
   cd Python_files
   streamlit run Home.py
   ```

2. Navigate to the dashboard pages using:
   - The sidebar navigation in Streamlit
   - Or directly access via sidebar menu

### Direct Access to Individual Pages:
```bash
# KPI Dashboard
streamlit run pages/Dashboard.py

# Analytics Hub
streamlit run pages/Analytics_Hub.py
```

## 📁 File Structure
```
Python_files/
├── Home.py (Updated with navigation links)
├── inventory.csv (Data source)
├── rfid_data.csv (RFID scan data)
├── pages/
│   ├── Dashboard.py (KPI Dashboard)
│   └── Analytics_Hub.py (Analytics Hub)
```

## 🎨 Theme Toggle
- Available in the sidebar of both dashboard pages
- Toggle between light and dark modes
- Smooth transitions

## 📊 Data Sources
- **inventory.csv**: Product inventory data
- **rfid_data.csv**: RFID scan history with timestamps

## 💡 Tips
- Click on any chart element for interactivity
- Use the category filters to focus on specific product groups
- Hover over visualizations for detailed tooltips
- The treemap supports click-to-zoom for detailed exploration
- All charts are responsive and mobile-friendly

## 🔧 Customization
You can customize:
- Color schemes via the sidebar settings
- KPI thresholds in the code
- Animation speeds
- Reorder point values
- Forecast parameters

## 📝 Notes
- Data is cached for performance
- Sample/synthetic data is generated if CSV files are missing
- Real-time updates when data files are modified
- All visualizations use Plotly for interactivity

## 🐛 Troubleshooting
If you encounter issues:
1. Ensure all dependencies are installed: `pip install -r requirements.txt`
2. Check that CSV files exist in the correct location
3. Verify you're running from the `Python_files` directory
4. Clear Streamlit cache: Menu → Clear Cache

Enjoy your new interactive dashboards! 🎉
