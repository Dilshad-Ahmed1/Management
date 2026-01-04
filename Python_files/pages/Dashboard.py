import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import numpy as np

# Page configuration
st.set_page_config(page_title="KPI Dashboard", layout="wide", page_icon="📊")

# Custom CSS for animated KPI cards and styling
st.markdown("""
<style>
    /* KPI Card Base Styling */
    .kpi-card {
        padding: 20px;
        border-radius: 15px;
        margin: 10px 0;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    
    .kpi-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 15px rgba(0, 0, 0, 0.2);
    }
    
    /* Gradient Backgrounds */
    .kpi-blue {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }
    
    .kpi-red {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
    }
    
    .kpi-green {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        color: white;
    }
    
    .kpi-orange {
        background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
        color: white;
    }
    
    /* Pulsing Animation for Critical Alerts */
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.7; }
    }
    
    .pulse-alert {
        animation: pulse 2s infinite;
    }
    
    /* Activity Feed Styling */
    .activity-feed {
        background: linear-gradient(to bottom, #f8f9fa, #e9ecef);
        border-radius: 10px;
        padding: 15px;
        margin: 10px 0;
        max-height: 600px;
        overflow-y: auto;
    }
    
    .activity-item {
        background: white;
        border-left: 4px solid #667eea;
        padding: 10px;
        margin: 8px 0;
        border-radius: 5px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        transition: all 0.2s ease;
    }
    
    .activity-item:hover {
        transform: translateX(5px);
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.15);
    }
    
    .activity-time {
        font-size: 0.8em;
        color: #6c757d;
        font-weight: bold;
    }
    
    .activity-product {
        font-weight: bold;
        color: #495057;
        margin: 5px 0;
    }
    
    .activity-qty {
        color: #28a745;
        font-size: 0.9em;
    }
    
    /* Theme Toggle Styling */
    .theme-toggle {
        position: fixed;
        top: 60px;
        right: 20px;
        z-index: 999;
    }
    
    /* Metric Value Styling */
    .big-metric {
        font-size: 2.5em;
        font-weight: bold;
        margin: 10px 0;
    }
    
    .metric-label {
        font-size: 1.1em;
        opacity: 0.9;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* Gauge Chart Container */
    .gauge-container {
        background: white;
        border-radius: 15px;
        padding: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin: 20px 0;
    }
</style>
""", unsafe_allow_html=True)

# Load data
@st.cache_data
def load_inventory_data():
    import os
    try:
        # Try multiple paths - pages subfolder or parent directory
        for path in ['../inventory.csv', 'inventory.csv', 'Python_files/inventory.csv']:
            if os.path.exists(path):
                df = pd.read_csv(path)
                return df
        raise FileNotFoundError("inventory.csv not found")
    except Exception as e:
        st.warning(f"Could not load inventory.csv: {e}. Using sample data.")
        # Sample data if file not found
        return pd.DataFrame({
            'Product': ['Engine oil', 'Polish', 'Air filter', 'Disc pad', 'Spark plug'],
            'Quantity': [25, 34, 20, 15, 25]
        })

@st.cache_data
def load_rfid_data():
    import os
    try:
        # Try multiple paths
        for path in ['../rfid_data.csv', 'rfid_data.csv', 'Python_files/rfid_data.csv']:
            if os.path.exists(path):
                df = pd.read_csv(path)
                df['Time'] = pd.to_datetime(df['Time'], errors='coerce')
                # Remove rows with invalid timestamps
                df = df.dropna(subset=['Time'])
                return df
        raise FileNotFoundError("rfid_data.csv not found")
    except Exception as e:
        st.warning(f"Could not load rfid_data.csv: {e}. Using sample data.")
        # Sample data
        return pd.DataFrame({
            'Product': ['Clutch clamp spring', '3m Engine oil'],
            'Qty': [100, 50],
            'Time': pd.to_datetime(['2024-07-05 06:53:25', '2024-07-05 06:53:30'])
        })

# Load data
inventory_df = load_inventory_data()
rfid_df = load_rfid_data()

# Calculate KPI values
def calculate_kpis():
    # Assume average price per unit for stock value calculation
    avg_price = 50  # dollars per unit
    total_stock_value = inventory_df['Quantity'].sum() * avg_price
    
    # Items below reorder point (assume reorder point is 20)
    reorder_point = 20
    items_below_reorder = len(inventory_df[inventory_df['Quantity'] < reorder_point])
    
    # Forecast accuracy (simulated)
    forecast_accuracy = np.random.uniform(85, 95)
    
    # RFID scans today
    today = datetime.now().date()
    if not rfid_df.empty:
        rfid_today = rfid_df[rfid_df['Time'].dt.date == today]
        scans_today = len(rfid_today)
    else:
        scans_today = np.random.randint(10, 50)
    
    return total_stock_value, items_below_reorder, forecast_accuracy, scans_today

# Main dashboard
st.title("📊 KPI Dashboard")
st.markdown("### Real-time Inventory Performance Metrics")

# Calculate KPIs
total_value, below_reorder, accuracy, scans = calculate_kpis()

# Previous values for delta (simulated)
prev_total_value = total_value * 0.95
prev_scans = scans - 5

# Create 4 columns for KPI cards
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="kpi-card kpi-blue">
        <div class="metric-label">Total Stock Value</div>
        <div class="big-metric">${total_value:,.0f}</div>
        <div>↑ ${total_value - prev_total_value:,.0f} from last week</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    pulse_class = "pulse-alert" if below_reorder > 3 else ""
    st.markdown(f"""
    <div class="kpi-card kpi-red {pulse_class}">
        <div class="metric-label">⚠️ Below Reorder Point</div>
        <div class="big-metric">{below_reorder}</div>
        <div>Items need restocking</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    # Color based on accuracy
    if accuracy >= 90:
        color_class = "kpi-green"
        indicator = "🟢"
    elif accuracy >= 80:
        color_class = "kpi-orange"
        indicator = "🟡"
    else:
        color_class = "kpi-red"
        indicator = "🔴"
    
    st.markdown(f"""
    <div class="kpi-card {color_class}">
        <div class="metric-label">Forecast Accuracy</div>
        <div class="big-metric">{accuracy:.1f}% {indicator}</div>
        <div>Last 30 days performance</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="kpi-card kpi-orange">
        <div class="metric-label">📡 RFID Scans Today</div>
        <div class="big-metric">{scans}</div>
        <div>↑ {scans - prev_scans} from yesterday</div>
    </div>
    """, unsafe_allow_html=True)

# Add spacing
st.markdown("<br>", unsafe_allow_html=True)

# Create two columns for gauge and activity feed
col_gauge, col_activity = st.columns([2, 1])

with col_gauge:
    st.markdown("### 🎯 Inventory Health Score")
    
    # Calculate health score (0-100%)
    max_stock = 50  # Ideal stock level per product
    stock_health = (inventory_df['Quantity'].mean() / max_stock) * 100
    stock_health = min(stock_health, 100)
    
    # Create circular gauge chart
    fig_gauge = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=stock_health,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "Health Score", 'font': {'size': 24}},
        delta={'reference': 75, 'increasing': {'color': "green"}},
        gauge={
            'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "darkblue"},
            'bar': {'color': "darkblue"},
            'bgcolor': "white",
            'borderwidth': 2,
            'bordercolor': "gray",
            'steps': [
                {'range': [0, 50], 'color': '#ffcccc'},
                {'range': [50, 75], 'color': '#fff9cc'},
                {'range': [75, 100], 'color': '#ccffcc'}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 90
            }
        }
    ))
    
    fig_gauge.update_layout(
        height=400,
        paper_bgcolor="rgba(0,0,0,0)",
        font={'color': "darkblue", 'family': "Arial"}
    )
    
    st.plotly_chart(fig_gauge, use_container_width=True)

with col_activity:
    st.markdown("### 🔔 Recent RFID Activity")
    
    # Get last 10 RFID scans
    if not rfid_df.empty:
        recent_scans = rfid_df.sort_values('Time', ascending=False).head(10)
        
        activity_html = '<div class="activity-feed">'
        
        for idx, row in recent_scans.iterrows():
            time_str = row['Time'].strftime('%H:%M:%S')
            date_str = row['Time'].strftime('%b %d')
            
            activity_html += f"""
            <div class="activity-item">
                <div class="activity-time">🕐 {time_str} - {date_str}</div>
                <div class="activity-product">{row['Product']}</div>
                <div class="activity-qty">Quantity: {row['Qty']} units</div>
            </div>
            """
        
        activity_html += '</div>'
        st.markdown(activity_html, unsafe_allow_html=True)
    else:
        st.info("No recent RFID scan activity")

# Add inventory breakdown chart
st.markdown("### 📦 Current Inventory Breakdown")

col_chart1, col_chart2 = st.columns(2)

with col_chart1:
    # Bar chart of inventory
    fig_bar = px.bar(
        inventory_df, 
        x='Product', 
        y='Quantity',
        title='Stock Levels by Product',
        color='Quantity',
        color_continuous_scale='Blues'
    )
    fig_bar.update_layout(
        showlegend=False,
        height=400,
        xaxis_tickangle=-45
    )
    st.plotly_chart(fig_bar, use_container_width=True)

with col_chart2:
    # Pie chart of inventory distribution
    fig_pie = px.pie(
        inventory_df, 
        values='Quantity', 
        names='Product',
        title='Inventory Distribution',
        hole=0.4
    )
    fig_pie.update_layout(height=400)
    st.plotly_chart(fig_pie, use_container_width=True)

# Add theme toggle state
if 'theme' not in st.session_state:
    st.session_state.theme = 'light'

# Theme toggle button in sidebar
with st.sidebar:
    st.markdown("### 🎨 Theme Settings")
    if st.button("🌓 Toggle Dark/Light Mode"):
        st.session_state.theme = 'dark' if st.session_state.theme == 'light' else 'light'
        st.rerun()
    
    st.markdown("---")
    st.markdown("### 📊 Dashboard Info")
    st.info(f"""
    **Last Updated:** {datetime.now().strftime('%Y-%m-%d %H:%M')}
    
    **Total Products:** {len(inventory_df)}
    
    **Total Inventory:** {inventory_df['Quantity'].sum()} units
    
    **Average Stock:** {inventory_df['Quantity'].mean():.1f} units
    """)
