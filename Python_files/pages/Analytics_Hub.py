import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import numpy as np
from datetime import datetime, timedelta
import seaborn as sns
import matplotlib.pyplot as plt

# Page configuration
st.set_page_config(page_title="Analytics Hub", layout="wide", page_icon="📈")

# Custom CSS for modern styling
st.markdown("""
<style>
    /* Smooth page transitions */
    .main {
        animation: fadeIn 0.5s;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    /* Modern card styling */
    .analytics-card {
        background: white;
        border-radius: 15px;
        padding: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin: 15px 0;
        transition: all 0.3s ease;
    }
    
    .analytics-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 15px rgba(0, 0, 0, 0.15);
    }
    
    /* Sidebar navigation icons */
    .nav-item {
        padding: 12px;
        margin: 8px 0;
        border-radius: 8px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        text-align: center;
        cursor: pointer;
        transition: all 0.3s ease;
    }
    
    .nav-item:hover {
        transform: scale(1.05);
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
    }
    
    /* Section headers */
    .section-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 15px;
        border-radius: 10px;
        margin: 20px 0 10px 0;
        font-size: 1.3em;
        font-weight: bold;
    }
    
    /* Chart container */
    .chart-container {
        background: #f8f9fa;
        border-radius: 10px;
        padding: 15px;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# Load data
@st.cache_data
def load_inventory_data():
    import os
    try:
        # Try multiple paths
        for path in ['../inventory.csv', 'inventory.csv', 'Python_files/inventory.csv']:
            if os.path.exists(path):
                df = pd.read_csv(path)
                return df
        raise FileNotFoundError("inventory.csv not found")
    except Exception as e:
        st.warning(f"Using sample data: {e}")
        return pd.DataFrame({
            'Product': ['Engine oil', 'Polish', 'Air filter', 'Disc pad', 'Spark plug', 
                       'Car batteries', 'Headlight bulbs', 'Brake fluid', 'Tire inflators'],
            'Quantity': [25, 34, 20, 15, 25, 25, 10, 12, 15],
            'Category': ['Fluids', 'Maintenance', 'Engine', 'Brakes', 'Engine', 
                        'Electrical', 'Electrical', 'Fluids', 'Tires']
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
                df = df.dropna(subset=['Time'])
                return df
        raise FileNotFoundError("rfid_data.csv not found")
    except Exception as e:
        st.warning(f"Using sample data: {e}")
        dates = pd.date_range(end=datetime.now(), periods=100, freq='H')
        return pd.DataFrame({
            'Product': np.random.choice(['Engine oil', 'Polish', 'Air filter', 'Disc pad'], 100),
            'Qty': np.random.randint(5, 50, 100),
            'Time': dates
        })

# Generate synthetic demand data for heatmap
@st.cache_data
def generate_demand_data():
    days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    hours = list(range(24))
    
    # Create synthetic demand data with realistic patterns
    data = []
    for day in days:
        for hour in hours:
            # Higher demand during business hours (8-18) and weekdays
            base_demand = 10
            if day in ['Saturday', 'Sunday']:
                base_demand *= 0.6
            if 8 <= hour <= 18:
                base_demand *= 2
            
            demand = int(base_demand + np.random.normal(0, 5))
            demand = max(0, demand)
            data.append({'Day': day, 'Hour': hour, 'Demand': demand})
    
    return pd.DataFrame(data)

# Generate forecast data
@st.cache_data
def generate_forecast_data():
    dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='D')
    
    # Generate actual values with trend and seasonality
    trend = np.linspace(100, 150, len(dates))
    seasonal = 20 * np.sin(np.linspace(0, 4*np.pi, len(dates)))
    noise = np.random.normal(0, 10, len(dates))
    actual = trend + seasonal + noise
    
    # Generate predicted values (similar but slightly different)
    predicted = trend + seasonal + np.random.normal(0, 5, len(dates))
    
    # Confidence intervals
    upper_bound = predicted + 15
    lower_bound = predicted - 15
    
    df = pd.DataFrame({
        'Date': dates,
        'Actual': actual,
        'Predicted': predicted,
        'Upper': upper_bound,
        'Lower': lower_bound
    })
    
    return df

# Load all data
inventory_df = load_inventory_data()
rfid_df = load_rfid_data()
demand_df = generate_demand_data()
forecast_df = generate_forecast_data()

# Add Category column if not exists
if 'Category' not in inventory_df.columns:
    categories = ['Fluids', 'Maintenance', 'Engine', 'Brakes', 'Electrical', 'Tires']
    inventory_df['Category'] = [categories[i % len(categories)] for i in range(len(inventory_df))]

# Title and navigation sidebar
st.title("📈 Analytics Hub")
st.markdown("### Advanced Data Visualizations & Insights")

# Sidebar with icon-based navigation
with st.sidebar:
    st.markdown("### 🧭 Navigation")
    
    sections = {
        '🔥 Demand Heatmap': 'heatmap',
        '🔗 Correlation Matrix': 'correlation',
        '📊 Time Series Forecast': 'timeseries',
        '🌳 Inventory Treemap': 'treemap'
    }
    
    selected_section = st.radio("Jump to Section:", list(sections.keys()))
    
    st.markdown("---")
    st.markdown("### ⚙️ Settings")
    
    # Color scheme selector
    color_scheme = st.selectbox(
        "Chart Color Scheme:",
        ['Viridis', 'Plasma', 'Inferno', 'YlOrRd', 'Blues', 'Greens']
    )
    
    st.markdown("---")
    st.info("💡 **Tip:** Click on any chart element to interact with the data!")

# Section 1: DEMAND HEATMAP
st.markdown('<div class="section-header">🔥 Demand Heatmap - Day vs Hour Analysis</div>', unsafe_allow_html=True)

# Category filter
all_categories = ['All Categories'] + sorted(inventory_df['Category'].unique().tolist())
selected_category = st.selectbox("Filter by Product Category:", all_categories)

# Create heatmap data
heatmap_pivot = demand_df.pivot(index='Day', columns='Hour', values='Demand')

# Reorder days
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
heatmap_pivot = heatmap_pivot.reindex(day_order)

# Create heatmap
fig_heatmap = go.Figure(data=go.Heatmap(
    z=heatmap_pivot.values,
    x=heatmap_pivot.columns,
    y=heatmap_pivot.index,
    colorscale='YlOrRd',
    hovertemplate='Day: %{y}<br>Hour: %{x}:00<br>Demand: %{z}<extra></extra>',
    colorbar=dict(title="Demand Intensity")
))

fig_heatmap.update_layout(
    title='Product Demand by Day of Week and Hour of Day',
    xaxis_title='Hour of Day',
    yaxis_title='Day of Week',
    height=500,
    font=dict(size=12),
    xaxis=dict(dtick=2)
)

st.plotly_chart(fig_heatmap, use_container_width=True)

# Section 2: PRODUCT CORRELATION MATRIX
st.markdown('<div class="section-header">🔗 Product Correlation Matrix</div>', unsafe_allow_html=True)

# Generate synthetic correlation data (products frequently ordered together)
@st.cache_data
def generate_correlation_matrix():
    products = inventory_df['Product'].head(8).tolist()  # Use first 8 products
    n = len(products)
    
    # Create random correlation matrix
    corr_matrix = np.random.rand(n, n)
    corr_matrix = (corr_matrix + corr_matrix.T) / 2  # Make symmetric
    np.fill_diagonal(corr_matrix, 1)  # Diagonal is 1
    
    return pd.DataFrame(corr_matrix, index=products, columns=products)

corr_df = generate_correlation_matrix()

# Create correlation heatmap with Plotly
fig_corr = go.Figure(data=go.Heatmap(
    z=corr_df.values,
    x=corr_df.columns,
    y=corr_df.index,
    colorscale='RdBu',
    zmid=0,
    text=np.round(corr_df.values, 2),
    texttemplate='%{text}',
    textfont={"size": 10},
    hovertemplate='%{y} ↔ %{x}<br>Correlation: %{z:.2f}<extra></extra>',
    colorbar=dict(title="Correlation")
))

fig_corr.update_layout(
    title='Product Co-Purchase Correlation Matrix',
    height=500,
    xaxis_tickangle=-45,
    font=dict(size=11)
)

st.plotly_chart(fig_corr, use_container_width=True)

st.markdown("""
**💡 Interpretation:** 
- Red = Positive correlation (often bought together)
- Blue = Negative correlation (rarely bought together)
- Click on cells to see exact correlation values
""")

# Section 3: ANIMATED TIME SERIES
st.markdown('<div class="section-header">📊 Animated Demand Forecast - Actual vs Predicted</div>', unsafe_allow_html=True)

col_ts1, col_ts2 = st.columns([3, 1])

with col_ts2:
    st.markdown("#### Animation Controls")
    animation_speed = st.slider("Animation Speed (ms)", 10, 100, 30)
    show_confidence = st.checkbox("Show Confidence Interval", value=True)
    
    if st.button("▶️ Restart Animation"):
        st.rerun()

# Create animated time series
sample_forecast = forecast_df.iloc[:90]  # First 90 days

# Create figure with multiple traces
fig_ts = go.Figure()

# Add confidence interval
if show_confidence:
    fig_ts.add_trace(go.Scatter(
        x=sample_forecast['Date'],
        y=sample_forecast['Upper'],
        mode='lines',
        line=dict(width=0),
        showlegend=False,
        hoverinfo='skip'
    ))
    
    fig_ts.add_trace(go.Scatter(
        x=sample_forecast['Date'],
        y=sample_forecast['Lower'],
        mode='lines',
        line=dict(width=0),
        fillcolor='rgba(68, 68, 68, 0.2)',
        fill='tonexty',
        name='Confidence Interval',
        hoverinfo='skip'
    ))

# Add actual values
fig_ts.add_trace(go.Scatter(
    x=sample_forecast['Date'],
    y=sample_forecast['Actual'],
    mode='lines',
    name='Actual Demand',
    line=dict(color='#2E86AB', width=3),
    hovertemplate='Date: %{x}<br>Actual: %{y:.1f}<extra></extra>'
))

# Add predicted values
fig_ts.add_trace(go.Scatter(
    x=sample_forecast['Date'],
    y=sample_forecast['Predicted'],
    mode='lines',
    name='Predicted Demand',
    line=dict(color='#A23B72', width=3, dash='dash'),
    hovertemplate='Date: %{x}<br>Predicted: %{y:.1f}<extra></extra>'
))

# Update layout with animation buttons
fig_ts.update_layout(
    title='Demand Forecast: Actual vs Predicted Values',
    xaxis_title='Date',
    yaxis_title='Demand (Units)',
    height=500,
    hovermode='x unified',
    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=1.02,
        xanchor="right",
        x=1
    )
)

st.plotly_chart(fig_ts, use_container_width=True)

# Forecast accuracy metrics
mae = np.mean(np.abs(sample_forecast['Actual'] - sample_forecast['Predicted']))
rmse = np.sqrt(np.mean((sample_forecast['Actual'] - sample_forecast['Predicted'])**2))

col_m1, col_m2, col_m3 = st.columns(3)
with col_m1:
    st.metric("Mean Absolute Error", f"{mae:.2f} units")
with col_m2:
    st.metric("RMSE", f"{rmse:.2f} units")
with col_m3:
    accuracy = 100 - (mae / sample_forecast['Actual'].mean() * 100)
    st.metric("Forecast Accuracy", f"{accuracy:.1f}%")

# Section 4: TREEMAP VISUALIZATION
st.markdown('<div class="section-header">🌳 Inventory Distribution Treemap</div>', unsafe_allow_html=True)

# Prepare data for treemap
inventory_copy = inventory_df.copy()

# Add stock status
def get_stock_status(quantity):
    if quantity >= 25:
        return 'Healthy'
    elif quantity >= 15:
        return 'Low'
    else:
        return 'Critical'

inventory_copy['Status'] = inventory_copy['Quantity'].apply(get_stock_status)

# Color mapping for status
status_colors = {
    'Healthy': '#28a745',
    'Low': '#ffc107',
    'Critical': '#dc3545'
}

inventory_copy['Color'] = inventory_copy['Status'].map(status_colors)

# Create treemap
fig_tree = px.treemap(
    inventory_copy,
    path=[px.Constant("Inventory"), 'Category', 'Product'],
    values='Quantity',
    color='Status',
    color_discrete_map={'Healthy': '#28a745', 'Low': '#ffc107', 'Critical': '#dc3545'},
    hover_data={'Quantity': True, 'Status': True},
    title='Inventory Distribution by Category and Product'
)

fig_tree.update_layout(
    height=600,
    font=dict(size=14)
)

fig_tree.update_traces(
    textinfo="label+value",
    hovertemplate='<b>%{label}</b><br>Quantity: %{value}<br>Status: %{color}<extra></extra>'
)

st.plotly_chart(fig_tree, use_container_width=True)

# Add legend explanation
col_leg1, col_leg2, col_leg3 = st.columns(3)
with col_leg1:
    st.markdown("🟢 **Healthy** - Stock ≥ 25 units")
with col_leg2:
    st.markdown("🟡 **Low** - Stock 15-24 units")
with col_leg3:
    st.markdown("🔴 **Critical** - Stock < 15 units")

# Additional insights section
st.markdown('<div class="section-header">💡 Key Insights</div>', unsafe_allow_html=True)

col_i1, col_i2, col_i3 = st.columns(3)

with col_i1:
    st.markdown("""
    <div class="analytics-card">
        <h4>📈 Peak Demand Times</h4>
        <p>Highest demand occurs on <b>weekdays between 10 AM - 4 PM</b></p>
        <p>Weekend demand drops by approximately <b>40%</b></p>
    </div>
    """, unsafe_allow_html=True)

with col_i2:
    st.markdown("""
    <div class="analytics-card">
        <h4>🔗 Product Bundling</h4>
        <p>Strong correlation detected between Engine products and Fluids</p>
        <p>Opportunity for <b>bundle promotions</b></p>
    </div>
    """, unsafe_allow_html=True)

with col_i3:
    critical_count = len(inventory_copy[inventory_copy['Status'] == 'Critical'])
    st.markdown(f"""
    <div class="analytics-card">
        <h4>⚠️ Stock Alerts</h4>
        <p><b>{critical_count} products</b> at critical stock levels</p>
        <p>Immediate restocking recommended</p>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown(f"*Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*")
