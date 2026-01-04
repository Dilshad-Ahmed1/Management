"""
Economics Analysis - Demand-Supply Equilibrium Simulator
Unit IV: Principles of Management and Economics

This module demonstrates microeconomic principles applied to automobile spare parts inventory:
- Demand and Supply curves with equilibrium analysis
- Price Elasticity of Demand calculations
- Market equilibrium shifts simulation
- Pricing strategy recommendations
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta

# Page configuration
st.set_page_config(page_title="Economics Analysis", layout="wide", page_icon="📊")

# Custom CSS for economic analysis styling
st.markdown("""
<style>
    /* Header gradient banner */
    .economics-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 30px;
        border-radius: 15px;
        color: white;
        margin-bottom: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    /* Economic theory boxes */
    .theory-box {
        background: linear-gradient(to right, #f8f9fa, #e9ecef);
        border-left: 5px solid #667eea;
        padding: 15px;
        border-radius: 8px;
        margin: 15px 0;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    }
    
    /* Card styling */
    .econ-card {
        background: white;
        border-radius: 12px;
        padding: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin: 10px 0;
        transition: transform 0.3s ease;
    }
    
    .econ-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 12px rgba(0, 0, 0, 0.15);
    }
    
    /* Elasticity badges */
    .elastic-badge {
        display: inline-block;
        padding: 5px 15px;
        border-radius: 20px;
        font-weight: bold;
        margin: 5px;
    }
    
    .elastic { background: #28a745; color: white; }
    .unit-elastic { background: #ffc107; color: black; }
    .inelastic { background: #dc3545; color: white; }
    
    /* Pulsing equilibrium point */
    @keyframes pulse-equilibrium {
        0%, 100% { transform: scale(1); opacity: 1; }
        50% { transform: scale(1.3); opacity: 0.7; }
    }
    
    .equilibrium-pulse {
        animation: pulse-equilibrium 2s infinite;
    }
    
    /* Formula display */
    .formula-box {
        background: #f8f9fa;
        border: 2px solid #667eea;
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
        font-family: 'Courier New', monospace;
    }
</style>
""", unsafe_allow_html=True)

# Load data functions
@st.cache_data
def load_inventory_data():
    import os
    try:
        # Try multiple paths
        for path in ['../inventory.csv', 'inventory.csv', 'Python_files/inventory.csv']:
            if os.path.exists(path):
                df = pd.read_csv(path)
                if 'Category' not in df.columns:
                    categories = ['Fluids', 'Maintenance', 'Engine', 'Brakes', 'Electrical', 'Tires']
                    df['Category'] = [categories[i % len(categories)] for i in range(len(df))]
                return df
        raise FileNotFoundError("inventory.csv not found")
    except Exception as e:
        st.warning(f"Using sample data: {e}")
        return pd.DataFrame({
            'Product': ['Engine oil', 'Polish', 'Air filter', 'Disc pad', 'Spark plug', 
                       'Car batteries', 'Headlight bulbs', 'Brake fluid'],
            'Quantity': [25, 34, 20, 15, 25, 25, 10, 12],
            'Category': ['Fluids', 'Maintenance', 'Engine', 'Brakes', 'Engine', 
                        'Electrical', 'Electrical', 'Fluids']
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

# Load data
inventory_df = load_inventory_data()
rfid_df = load_rfid_data()

# Header
st.markdown("""
<div class="economics-header">
    <h1>📊 Demand-Supply Equilibrium Analysis</h1>
    <h3>Microeconomics Principles Applied to Inventory Management</h3>
    <p style="opacity: 0.9;">Understanding market dynamics, price elasticity, and strategic pricing for automobile spare parts</p>
</div>
""", unsafe_allow_html=True)

# Sidebar - Economic Theory
with st.sidebar:
    st.markdown("### 📚 Economic Theory Guide")
    
    with st.expander("📖 Unit IV Concepts"):
        st.markdown("""
        **Demand & Supply**
        - Law of Demand: Inverse price-quantity relationship
        - Law of Supply: Direct price-quantity relationship
        - Equilibrium: Where Qd = Qs
        
        **Price Elasticity**
        - Measures responsiveness to price changes
        - Critical for pricing strategy
        
        **Market Equilibrium**
        - Natural balance point
        - Maximizes economic welfare
        """)
    
    with st.expander("💡 Key Formulas"):
        st.latex(r"PED = \frac{\% \Delta Q}{\% \Delta P}")
        st.latex(r"Equilibrium: Q_d = Q_s")
        st.latex(r"Revenue = Price \times Quantity")
    
    st.markdown("---")
    st.info("💡 **Tip:** Adjust sliders to see real-time market dynamics!")

# SECTION 1: DEMAND-SUPPLY CURVE VISUALIZATION
st.markdown("## 1️⃣ Demand-Supply Equilibrium Visualization")

col_eq1, col_eq2 = st.columns([3, 1])

with col_eq2:
    st.markdown("### 🎛️ Market Parameters")
    
    # Demand shift factor
    demand_shift = st.slider(
        "Demand Shift Factor (%)",
        min_value=-50,
        max_value=50,
        value=0,
        help="Positive = Demand increase (right shift), Negative = Demand decrease (left shift)"
    )
    
    # Supply shift factor
    supply_shift = st.slider(
        "Supply Shift Factor (%)",
        min_value=-50,
        max_value=50,
        value=0,
        help="Positive = Supply increase (right shift), Negative = Supply decrease (left shift)"
    )
    
    # Price controls
    st.markdown("### 💰 Price Controls")
    enable_floor = st.checkbox("Enable Price Floor")
    if enable_floor:
        price_floor = st.slider("Price Floor ($)", 0, 100, 30)
    
    enable_ceiling = st.checkbox("Enable Price Ceiling")
    if enable_ceiling:
        price_ceiling = st.slider("Price Ceiling ($)", 0, 100, 70)
    
    # Scenario presets
    st.markdown("### 🎬 Scenario Presets")
    scenario = st.selectbox(
        "Select Scenario:",
        ["Custom", "Festival Season", "Supply Chain Disruption", 
         "New Competitor Entry", "Economic Recession"]
    )

with col_eq1:
    # Create demand and supply curves
    # Base equilibrium: Pe = 50, Qe = 50
    
    # Quantity range
    Q = np.linspace(0, 100, 100)
    
    # Base demand curve: P = 100 - Q (downward sloping)
    # Base supply curve: P = Q (upward sloping)
    
    # Apply scenario presets
    if scenario == "Festival Season":
        demand_shift = 30
        supply_shift = 0
    elif scenario == "Supply Chain Disruption":
        demand_shift = 0
        supply_shift = -30
    elif scenario == "New Competitor Entry":
        demand_shift = 0
        supply_shift = 40
    elif scenario == "Economic Recession":
        demand_shift = -25
        supply_shift = 0
    
    # Adjusted curves with shifts
    demand_factor = 1 + (demand_shift / 100)
    supply_factor = 1 + (supply_shift / 100)
    
    # Demand curve (shifts horizontally)
    P_demand = 100 - Q / demand_factor
    
    # Supply curve (shifts horizontally)
    P_supply = Q / supply_factor
    
    # Find equilibrium (where demand = supply)
    # 100 - Q/demand_factor = Q/supply_factor
    Q_equilibrium = 100 / (1/demand_factor + 1/supply_factor)
    P_equilibrium = Q_equilibrium / supply_factor
    
    # Create figure
    fig_equilibrium = go.Figure()
    
    # Demand curve
    fig_equilibrium.add_trace(go.Scatter(
        x=Q,
        y=P_demand,
        mode='lines',
        name='Demand Curve',
        line=dict(color='#3498db', width=3),
        fill='tonexty',
        fillcolor='rgba(52, 152, 219, 0.1)',
        hovertemplate='Quantity: %{x:.1f}<br>Price: $%{y:.1f}<extra></extra>'
    ))
    
    # Supply curve
    fig_equilibrium.add_trace(go.Scatter(
        x=Q,
        y=P_supply,
        mode='lines',
        name='Supply Curve',
        line=dict(color='#27ae60', width=3),
        fill='tonexty',
        fillcolor='rgba(39, 174, 96, 0.1)',
        hovertemplate='Quantity: %{x:.1f}<br>Price: $%{y:.1f}<extra></extra>'
    ))
    
    # Consumer surplus area (area above price, below demand)
    Q_surplus = np.linspace(0, Q_equilibrium, 50)
    P_demand_surplus = 100 - Q_surplus / demand_factor
    
    fig_equilibrium.add_trace(go.Scatter(
        x=np.concatenate([Q_surplus, [Q_equilibrium, 0]]),
        y=np.concatenate([P_demand_surplus, [P_equilibrium, P_equilibrium]]),
        fill='toself',
        fillcolor='rgba(52, 152, 219, 0.3)',
        line=dict(width=0),
        name='Consumer Surplus',
        showlegend=True,
        hoverinfo='skip'
    ))
    
    # Producer surplus area (area below price, above supply)
    P_supply_surplus = Q_surplus / supply_factor
    
    fig_equilibrium.add_trace(go.Scatter(
        x=np.concatenate([Q_surplus, [Q_equilibrium, 0]]),
        y=np.concatenate([P_supply_surplus, [P_equilibrium, P_equilibrium]]),
        fill='toself',
        fillcolor='rgba(39, 174, 96, 0.3)',
        line=dict(width=0),
        name='Producer Surplus',
        showlegend=True,
        hoverinfo='skip'
    ))
    
    # Equilibrium point (pulsing dot)
    fig_equilibrium.add_trace(go.Scatter(
        x=[Q_equilibrium],
        y=[P_equilibrium],
        mode='markers',
        name='Equilibrium (E)',
        marker=dict(color='red', size=15, symbol='circle'),
        hovertemplate='<b>Equilibrium Point</b><br>Qe: %{x:.1f}<br>Pe: $%{y:.1f}<extra></extra>'
    ))
    
    # Equilibrium dashed lines
    fig_equilibrium.add_trace(go.Scatter(
        x=[Q_equilibrium, Q_equilibrium],
        y=[0, P_equilibrium],
        mode='lines',
        line=dict(color='gray', width=1, dash='dash'),
        showlegend=False,
        hoverinfo='skip'
    ))
    
    fig_equilibrium.add_trace(go.Scatter(
        x=[0, Q_equilibrium],
        y=[P_equilibrium, P_equilibrium],
        mode='lines',
        line=dict(color='gray', width=1, dash='dash'),
        showlegend=False,
        hoverinfo='skip'
    ))
    
    # Price floor/ceiling
    if enable_floor:
        fig_equilibrium.add_hline(
            y=price_floor,
            line_dash="dot",
            line_color="orange",
            annotation_text=f"Price Floor: ${price_floor}",
            annotation_position="right"
        )
    
    if enable_ceiling:
        fig_equilibrium.add_hline(
            y=price_ceiling,
            line_dash="dot",
            line_color="purple",
            annotation_text=f"Price Ceiling: ${price_ceiling}",
            annotation_position="right"
        )
    
    # Layout
    fig_equilibrium.update_layout(
        title='Market Equilibrium for Automobile Spare Parts',
        xaxis_title='Quantity (Units)',
        yaxis_title='Price ($)',
        height=500,
        hovermode='closest',
        showlegend=True,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        ),
        xaxis=dict(range=[0, 100]),
        yaxis=dict(range=[0, 100])
    )
    
    st.plotly_chart(fig_equilibrium, use_container_width=True)
    
    # Display equilibrium values
    col_e1, col_e2, col_e3 = st.columns(3)
    with col_e1:
        st.metric("Equilibrium Price (Pe)", f"${P_equilibrium:.2f}")
    with col_e2:
        st.metric("Equilibrium Quantity (Qe)", f"{Q_equilibrium:.1f} units")
    with col_e3:
        # Calculate shortage/surplus
        if enable_floor and price_floor > P_equilibrium:
            # Surplus at price floor
            Q_demand_floor = (100 - price_floor) * demand_factor
            Q_supply_floor = price_floor * supply_factor
            surplus = Q_supply_floor - Q_demand_floor
            st.metric("Surplus", f"{surplus:.1f} units", delta="Excess Supply")
        elif enable_ceiling and price_ceiling < P_equilibrium:
            # Shortage at price ceiling
            Q_demand_ceiling = (100 - price_ceiling) * demand_factor
            Q_supply_ceiling = price_ceiling * supply_factor
            shortage = Q_demand_ceiling - Q_supply_ceiling
            st.metric("Shortage", f"{shortage:.1f} units", delta="Excess Demand")
        else:
            st.metric("Market Status", "Equilibrium", delta="Balanced")

# Economic explanation
st.markdown("""
<div class="theory-box">
    <h4>📖 Economic Concept: Market Equilibrium</h4>
    <p><b>Equilibrium Point (E)</b> occurs where quantity demanded equals quantity supplied (Qd = Qs). 
    At this point, there is no shortage or surplus, and the market clears efficiently.</p>
    <ul>
        <li><b>Consumer Surplus</b> (Blue): Benefit consumers receive by paying less than their maximum willingness to pay</li>
        <li><b>Producer Surplus</b> (Green): Benefit producers receive by selling above their minimum acceptable price</li>
        <li><b>Total Welfare</b>: Consumer Surplus + Producer Surplus (maximized at equilibrium)</li>
    </ul>
</div>
""", unsafe_allow_html=True)

# SECTION 2: PRICE ELASTICITY CALCULATOR
st.markdown("---")
st.markdown("## 2️⃣ Price Elasticity of Demand Calculator")

col_ped1, col_ped2 = st.columns([2, 1])

with col_ped1:
    st.markdown("### 🧮 Calculate PED")
    
    col_in1, col_in2 = st.columns(2)
    
    with col_in1:
        initial_price = st.number_input("Initial Price ($)", min_value=1.0, max_value=200.0, value=50.0, step=1.0)
        new_price = st.number_input("New Price ($)", min_value=1.0, max_value=200.0, value=45.0, step=1.0)
    
    with col_in2:
        initial_quantity = st.number_input("Initial Quantity", min_value=1.0, max_value=1000.0, value=100.0, step=1.0)
        new_quantity = st.number_input("New Quantity", min_value=1.0, max_value=1000.0, value=120.0, step=1.0)
    
    # Calculate PED using midpoint method
    # PED = [(Q2 - Q1) / ((Q2 + Q1)/2)] / [(P2 - P1) / ((P2 + P1)/2)]
    
    delta_Q = new_quantity - initial_quantity
    avg_Q = (new_quantity + initial_quantity) / 2
    percent_change_Q = (delta_Q / avg_Q) * 100
    
    delta_P = new_price - initial_price
    avg_P = (new_price + initial_price) / 2
    percent_change_P = (delta_P / avg_P) * 100
    
    if percent_change_P != 0:
        PED = percent_change_Q / percent_change_P
    else:
        PED = 0
    
    PED_abs = abs(PED)
    
    # Determine elasticity type
    if PED_abs > 1:
        elasticity_type = "Elastic"
        elasticity_color = "#28a745"
        elasticity_description = "Demand is sensitive to price changes"
        elasticity_class = "elastic"
    elif PED_abs == 1:
        elasticity_type = "Unit Elastic"
        elasticity_color = "#ffc107"
        elasticity_description = "Proportional change"
        elasticity_class = "unit-elastic"
    else:
        elasticity_type = "Inelastic"
        elasticity_color = "#dc3545"
        elasticity_description = "Demand is stable despite price changes"
        elasticity_class = "inelastic"
    
    # Display step-by-step calculation
    st.markdown("### 📊 Step-by-Step Calculation")
    
    st.markdown(f"""
    <div class="formula-box">
        <b>Step 1:</b> Calculate % Change in Quantity<br>
        % ΔQ = [(Q₂ - Q₁) / ((Q₂ + Q₁)/2)] × 100<br>
        % ΔQ = [({new_quantity} - {initial_quantity}) / (({new_quantity} + {initial_quantity})/2)] × 100<br>
        % ΔQ = <b>{percent_change_Q:.2f}%</b>
        <br><br>
        <b>Step 2:</b> Calculate % Change in Price<br>
        % ΔP = [(P₂ - P₁) / ((P₂ + P₁)/2)] × 100<br>
        % ΔP = [({new_price} - {initial_price}) / (({new_price} + {initial_price})/2)] × 100<br>
        % ΔP = <b>{percent_change_P:.2f}%</b>
        <br><br>
        <b>Step 3:</b> Calculate Price Elasticity of Demand<br>
        PED = (% ΔQ) / (% ΔP)<br>
        PED = {percent_change_Q:.2f}% / {percent_change_P:.2f}%<br>
        PED = <b>{PED:.3f}</b>
    </div>
    """, unsafe_allow_html=True)
    
    # Results
    col_r1, col_r2, col_r3 = st.columns(3)
    with col_r1:
        st.metric("Price Elasticity (PED)", f"{PED:.3f}")
    with col_r2:
        st.metric("|PED| (Absolute)", f"{PED_abs:.3f}")
    with col_r3:
        st.markdown(f'<span class="elastic-badge {elasticity_class}">{elasticity_type}</span>', 
                   unsafe_allow_html=True)

with col_ped2:
    st.markdown("### 🎯 Elasticity Gauge")
    
    # Create gauge chart
    fig_gauge = go.Figure(go.Indicator(
        mode="gauge+number",
        value=PED_abs,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "Elasticity Type", 'font': {'size': 16}},
        gauge={
            'axis': {'range': [0, 3], 'tickwidth': 1},
            'bar': {'color': elasticity_color, 'thickness': 0.75},
            'bgcolor': "white",
            'borderwidth': 2,
            'bordercolor': "gray",
            'steps': [
                {'range': [0, 1], 'color': '#ffcccc', 'name': 'Inelastic'},
                {'range': [1, 1.1], 'color': '#ffffcc', 'name': 'Unit'},
                {'range': [1.1, 3], 'color': '#ccffcc', 'name': 'Elastic'}
            ],
            'threshold': {
                'line': {'color': "black", 'width': 2},
                'thickness': 0.75,
                'value': 1
            }
        }
    ))
    
    fig_gauge.update_layout(
        height=300,
        margin=dict(l=20, r=20, t=40, b=20),
        font={'size': 12}
    )
    
    st.plotly_chart(fig_gauge, use_container_width=True)
    
    st.info(f"**{elasticity_description}**")
    
    # Direction arrow
    if PED > 0:
        st.markdown("📈 **Normal Good** (Inverse relationship)")
    else:
        st.markdown("📉 **Giffen Good** (Unusual case)")

# SECTION 3: SPARE PARTS PRICING ANALYSIS TABLE
st.markdown("---")
st.markdown("## 3️⃣ Spare Parts Pricing Analysis")

# Generate pricing data for each product
pricing_data = []

for idx, row in inventory_df.iterrows():
    product = row['Product']
    quantity = row['Quantity']
    
    # Simulate current price
    current_price = np.random.uniform(20, 100)
    
    # Simulate elasticity (products with higher quantity tend to be more elastic)
    simulated_ped = np.random.uniform(0.5, 2.0)
    
    # Determine elasticity category
    if abs(simulated_ped) > 1:
        ped_category = "Elastic"
        ped_badge_class = "elastic"
    elif abs(simulated_ped) == 1:
        ped_category = "Unit Elastic"
        ped_badge_class = "unit-elastic"
    else:
        ped_category = "Inelastic"
        ped_badge_class = "inelastic"
    
    # Suggested price (optimize revenue)
    if abs(simulated_ped) > 1:
        # Elastic: lower price to increase revenue
        suggested_price = current_price * 0.95
        price_strategy = "Reduce"
    else:
        # Inelastic: can increase price
        suggested_price = current_price * 1.05
        price_strategy = "Increase"
    
    # Demand trend
    trend_value = np.random.choice([-1, 0, 1], p=[0.3, 0.4, 0.3])
    if trend_value > 0:
        demand_trend = "↑ Rising"
        trend_color = "green"
    elif trend_value < 0:
        demand_trend = "↓ Falling"
        trend_color = "red"
    else:
        demand_trend = "→ Stable"
        trend_color = "orange"
    
    # Revenue impact
    revenue_current = current_price * quantity
    revenue_suggested = suggested_price * quantity * (1.1 if price_strategy == "Reduce" else 1.05)
    revenue_impact = ((revenue_suggested - revenue_current) / revenue_current) * 100
    
    # Risk assessment
    if ped_category == "Elastic" and demand_trend == "↓ Falling":
        risk_level = "High"
        risk_color = "red"
    elif ped_category == "Inelastic" and demand_trend == "↑ Rising":
        risk_level = "Low"
        risk_color = "green"
    else:
        risk_level = "Medium"
        risk_color = "yellow"
    
    pricing_data.append({
        'Product': product,
        'Current Price': f"${current_price:.2f}",
        'Suggested Price': f"${suggested_price:.2f}",
        'PED': f"{simulated_ped:.2f}",
        'Elasticity': ped_category,
        'Demand Trend': demand_trend,
        'Revenue Impact': f"{revenue_impact:+.1f}%",
        'Risk': risk_level,
        'Strategy': price_strategy
    })

pricing_df = pd.DataFrame(pricing_data)

# Display table with color coding
st.markdown("### 💰 Product Pricing Recommendations")

# Add sorting options
col_sort1, col_sort2 = st.columns([3, 1])
with col_sort2:
    sort_by = st.selectbox("Sort by:", ["Product", "Elasticity", "Revenue Impact", "Risk"])

# Apply sorting
if sort_by == "Revenue Impact":
    pricing_df_sorted = pricing_df.sort_values(by='Revenue Impact', ascending=False)
elif sort_by == "Elasticity":
    pricing_df_sorted = pricing_df.sort_values(by='PED', ascending=False)
elif sort_by == "Risk":
    risk_order = {"Low": 0, "Medium": 1, "High": 2}
    pricing_df_sorted = pricing_df.copy()
    pricing_df_sorted['Risk_Order'] = pricing_df_sorted['Risk'].map(risk_order)
    pricing_df_sorted = pricing_df_sorted.sort_values(by='Risk_Order').drop('Risk_Order', axis=1)
else:
    pricing_df_sorted = pricing_df.sort_values(by='Product')

# Display as interactive table
st.dataframe(
    pricing_df_sorted,
    use_container_width=True,
    hide_index=True,
    height=400
)

# Summary cards
col_sum1, col_sum2, col_sum3, col_sum4 = st.columns(4)

with col_sum1:
    elastic_count = len(pricing_df[pricing_df['Elasticity'] == 'Elastic'])
    st.metric("Elastic Products", elastic_count, help="Products sensitive to price changes")

with col_sum2:
    inelastic_count = len(pricing_df[pricing_df['Elasticity'] == 'Inelastic'])
    st.metric("Inelastic Products", inelastic_count, help="Products with stable demand")

with col_sum3:
    high_risk = len(pricing_df[pricing_df['Risk'] == 'High'])
    st.metric("High Risk Items", high_risk, delta="Needs attention", delta_color="inverse")

with col_sum4:
    opportunities = len(pricing_df[pricing_df['Risk'] == 'Low'])
    st.metric("Opportunities", opportunities, delta="Leverage", delta_color="normal")

# Economic theory explanation
st.markdown("""
<div class="theory-box">
    <h4>📖 Economic Concept: Price Elasticity & Revenue Optimization</h4>
    <p><b>Price Elasticity of Demand (PED)</b> measures how sensitive quantity demanded is to price changes:</p>
    <ul>
        <li><b>Elastic (|PED| > 1)</b>: Revenue ↑ when price ↓ (lower prices increase total revenue)</li>
        <li><b>Unit Elastic (|PED| = 1)</b>: Revenue unchanged with price changes</li>
        <li><b>Inelastic (|PED| < 1)</b>: Revenue ↑ when price ↑ (can raise prices without losing many customers)</li>
    </ul>
    <p><b>Strategic Insight:</b> For elastic products, competitive pricing is crucial. For inelastic products, 
    there's pricing power to increase margins.</p>
</div>
""", unsafe_allow_html=True)

# Navigation buttons
st.markdown("---")
col_nav1, col_nav2, col_nav3 = st.columns([1, 2, 1])

with col_nav1:
    if st.button("⬅️ Back to Dashboard"):
        st.info("Navigate using the sidebar menu")

with col_nav3:
    if st.button("Next: Strategic Analysis ➡️"):
        st.info("Navigate to Strategic Analysis in the sidebar")

# Footer
st.markdown("---")
st.markdown(f"*Economics Analysis Dashboard | Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M')}*")
st.markdown("*Based on Unit IV: Principles of Management and Economics*")
