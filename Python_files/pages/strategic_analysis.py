"""
Strategic Analysis - BCG Matrix & Porter's Five Forces
Unit II: Principles of Management and Economics

This module demonstrates strategic management frameworks applied to automobile spare parts:
- BCG Matrix for product portfolio analysis
- Porter's Five Forces for competitive analysis
- Generic competitive strategies
- Product lifecycle management
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
from io import BytesIO
import base64

# Page configuration
st.set_page_config(page_title="Strategic Analysis", layout="wide", page_icon="🎯")

# Custom CSS for strategic analysis styling
st.markdown("""
<style>
    /* Glassmorphism cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.7);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        padding: 20px;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
        border: 1px solid rgba(255, 255, 255, 0.18);
        margin: 10px 0;
    }
    
    /* Strategic header */
    .strategic-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 30px;
        border-radius: 15px;
        color: white;
        margin-bottom: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    /* BCG quadrant labels */
    .bcg-label {
        font-size: 1.2em;
        font-weight: bold;
        padding: 10px;
        border-radius: 8px;
        margin: 5px;
        text-align: center;
    }
    
    .star { background: #3498db; color: white; }
    .cow { background: #27ae60; color: white; }
    .question { background: #f39c12; color: white; }
    .dog { background: #e74c3c; color: white; }
    
    /* Porter's forces styling */
    .force-box {
        background: linear-gradient(to right, #f8f9fa, #e9ecef);
        border-left: 5px solid;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
        transition: all 0.3s ease;
    }
    
    .force-box:hover {
        transform: translateX(5px);
    }
    
    .force-low { border-color: #27ae60; }
    .force-medium { border-color: #f39c12; }
    .force-high { border-color: #e74c3c; }
    
    /* Strategy cards */
    .strategy-card {
        background: white;
        border-radius: 12px;
        padding: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin: 10px 0;
        transition: transform 0.3s ease;
        border: 2px solid transparent;
    }
    
    .strategy-card:hover {
        transform: translateY(-5px);
        border-color: #667eea;
    }
    
    .best-fit-badge {
        background: linear-gradient(135deg, #ffd700, #ffed4e);
        color: #000;
        padding: 5px 15px;
        border-radius: 20px;
        font-weight: bold;
        display: inline-block;
        margin: 10px 0;
        animation: glow 2s infinite;
    }
    
    @keyframes glow {
        0%, 100% { box-shadow: 0 0 5px #ffd700; }
        50% { box-shadow: 0 0 20px #ffd700; }
    }
    
    /* Lifecycle timeline */
    .lifecycle-stage {
        display: inline-block;
        padding: 8px 15px;
        border-radius: 20px;
        margin: 5px;
        font-weight: bold;
    }
    
    .intro { background: #3498db; color: white; }
    .growth { background: #27ae60; color: white; }
    .maturity { background: #f39c12; color: white; }
    .decline { background: #e74c3c; color: white; }
    
    /* Quote box */
    .quote-box {
        background: #f8f9fa;
        border-left: 4px solid #667eea;
        padding: 15px;
        font-style: italic;
        margin: 15px 0;
        border-radius: 5px;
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
                if 'Category' not in df.columns:
                    categories = ['Fluids', 'Maintenance', 'Engine', 'Brakes', 'Electrical', 'Tires']
                    df['Category'] = [categories[i % len(categories)] for i in range(len(df))]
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

inventory_df = load_inventory_data()
rfid_df = load_rfid_data()

# Header
st.markdown("""
<div class="strategic-header">
    <h1>🎯 Strategic Planning & Competitive Analysis</h1>
    <h3>BCG Matrix & Porter's Five Forces for Inventory Strategy</h3>
    <p style="opacity: 0.9;">Apply strategic management frameworks to optimize product portfolio and competitive positioning</p>
</div>
""", unsafe_allow_html=True)

# Sidebar with management quotes
with st.sidebar:
    st.markdown("### 📚 Strategic Management")
    
    st.markdown("""
    <div class="quote-box">
        "Strategy is about making choices, trade-offs; it's about deliberately choosing to be different."
        <br><b>— Michael Porter</b>
    </div>
    """, unsafe_allow_html=True)
    
    with st.expander("📖 BCG Matrix Theory"):
        st.markdown("""
        **Boston Consulting Group Matrix**
        
        Portfolio analysis tool categorizing products by:
        - **Market Growth Rate** (Y-axis)
        - **Relative Market Share** (X-axis)
        
        **Quadrants:**
        - ⭐ **Stars**: High growth, high share
        - 🐄 **Cash Cows**: Low growth, high share
        - ❓ **Question Marks**: High growth, low share
        - 🐕 **Dogs**: Low growth, low share
        """)
    
    with st.expander("⚔️ Porter's Five Forces"):
        st.markdown("""
        **Competitive Strategy Framework**
        
        Five forces determining industry attractiveness:
        1. Industry Rivalry
        2. Threat of New Entrants
        3. Bargaining Power of Buyers
        4. Threat of Substitutes
        5. Bargaining Power of Suppliers
        
        Higher forces = Lower profitability
        """)
    
    st.markdown("---")
    
    # View toggle
    view_mode = st.radio("Analysis View:", ["Current Position", "Forecasted Position"])

# SECTION 1: BCG MATRIX VISUALIZATION
st.markdown("## 1️⃣ BCG Matrix - Product Portfolio Analysis")

# Calculate BCG metrics for each product
bcg_data = []

for idx, row in inventory_df.iterrows():
    product = row['Product']
    quantity = row['Quantity']
    category = row['Category']
    
    # Calculate market growth rate (simulated from RFID data or random)
    # Higher values = growing market
    market_growth = np.random.uniform(-5, 25)  # -5% to 25% growth
    
    # Calculate relative market share (quantity relative to competitors)
    # Values > 1 mean market leader, < 1 mean follower
    market_share = quantity / 30  # Normalized to average
    
    # Revenue contribution (simulated)
    price = np.random.uniform(20, 100)
    revenue = quantity * price
    
    # Determine BCG quadrant
    growth_threshold = 10  # 10% growth rate
    share_threshold = 1.0  # Market share = 1x
    
    if market_growth >= growth_threshold and market_share >= share_threshold:
        quadrant = "Stars"
        color = "#3498db"
        icon = "⭐"
        strategy = "Invest heavily to maintain market leadership"
    elif market_growth < growth_threshold and market_share >= share_threshold:
        quadrant = "Cash Cows"
        color = "#27ae60"
        icon = "🐄"
        strategy = "Harvest profits and maintain position"
    elif market_growth >= growth_threshold and market_share < share_threshold:
        quadrant = "Question Marks"
        color = "#f39c12"
        icon = "❓"
        strategy = "Analyze and invest selectively or divest"
    else:
        quadrant = "Dogs"
        color = "#e74c3c"
        icon = "🐕"
        strategy = "Consider discontinuation or repositioning"
    
    bcg_data.append({
        'Product': product,
        'Market Growth (%)': market_growth,
        'Relative Market Share': market_share,
        'Revenue': revenue,
        'Quadrant': quadrant,
        'Color': color,
        'Icon': icon,
        'Strategy': strategy,
        'Category': category
    })

bcg_df = pd.DataFrame(bcg_data)

# Create BCG Matrix scatter plot
fig_bcg = go.Figure()

# Add quadrant background rectangles
# Top-left: Stars (blue)
fig_bcg.add_shape(
    type="rect",
    x0=1, y0=10, x1=3, y1=30,
    fillcolor="#3498db",
    opacity=0.1,
    layer="below",
    line_width=0
)

# Top-right: Question Marks (yellow)
fig_bcg.add_shape(
    type="rect",
    x0=0, y0=10, x1=1, y1=30,
    fillcolor="#f39c12",
    opacity=0.1,
    layer="below",
    line_width=0
)

# Bottom-left: Cash Cows (green)
fig_bcg.add_shape(
    type="rect",
    x0=1, y0=-10, x1=3, y1=10,
    fillcolor="#27ae60",
    opacity=0.1,
    layer="below",
    line_width=0
)

# Bottom-right: Dogs (red)
fig_bcg.add_shape(
    type="rect",
    x0=0, y0=-10, x1=1, y1=10,
    fillcolor="#e74c3c",
    opacity=0.1,
    layer="below",
    line_width=0
)

# Add threshold lines
fig_bcg.add_hline(y=10, line_dash="dot", line_color="gray", annotation_text="Growth Threshold")
fig_bcg.add_vline(x=1, line_dash="dot", line_color="gray", annotation_text="Share Threshold")

# Plot products as bubbles
for quadrant in bcg_df['Quadrant'].unique():
    df_quad = bcg_df[bcg_df['Quadrant'] == quadrant]
    
    fig_bcg.add_trace(go.Scatter(
        x=df_quad['Relative Market Share'],
        y=df_quad['Market Growth (%)'],
        mode='markers+text',
        name=quadrant,
        marker=dict(
            size=df_quad['Revenue'] / 100,  # Scale bubble size
            color=df_quad['Color'],
            line=dict(width=2, color='white'),
            opacity=0.7
        ),
        text=df_quad['Product'],
        textposition="top center",
        hovertemplate='<b>%{text}</b><br>' +
                     'Market Growth: %{y:.1f}%<br>' +
                     'Market Share: %{x:.2f}x<br>' +
                     'Quadrant: ' + quadrant + '<br>' +
                     '<extra></extra>'
    ))

# Add quadrant labels
annotations = [
    dict(x=2, y=20, text="⭐ STARS", showarrow=False, font=dict(size=16, color="#3498db", family="Arial Black")),
    dict(x=0.5, y=20, text="❓ QUESTION MARKS", showarrow=False, font=dict(size=16, color="#f39c12", family="Arial Black")),
    dict(x=2, y=0, text="🐄 CASH COWS", showarrow=False, font=dict(size=16, color="#27ae60", family="Arial Black")),
    dict(x=0.5, y=0, text="🐕 DOGS", showarrow=False, font=dict(size=16, color="#e74c3c", family="Arial Black"))
]

fig_bcg.update_layout(
    title='BCG Matrix - Product Portfolio Strategy',
    xaxis_title='Relative Market Share (vs. Competitors)',
    yaxis_title='Market Growth Rate (%)',
    height=600,
    showlegend=True,
    hovermode='closest',
    annotations=annotations,
    xaxis=dict(range=[0, 3]),
    yaxis=dict(range=[-10, 30])
)

st.plotly_chart(fig_bcg, use_container_width=True)

# Portfolio distribution
col_bcg1, col_bcg2 = st.columns([1, 2])

with col_bcg1:
    st.markdown("### 📊 Portfolio Distribution")
    
    # Count products in each quadrant
    quadrant_counts = bcg_df['Quadrant'].value_counts()
    
    fig_pie = px.pie(
        values=quadrant_counts.values,
        names=quadrant_counts.index,
        color=quadrant_counts.index,
        color_discrete_map={
            'Stars': '#3498db',
            'Cash Cows': '#27ae60',
            'Question Marks': '#f39c12',
            'Dogs': '#e74c3c'
        },
        hole=0.4
    )
    
    fig_pie.update_layout(height=300)
    st.plotly_chart(fig_pie, use_container_width=True)
    
    # Portfolio health score
    stars = quadrant_counts.get('Stars', 0)
    cows = quadrant_counts.get('Cash Cows', 0)
    questions = quadrant_counts.get('Question Marks', 0)
    dogs = quadrant_counts.get('Dogs', 0)
    
    # Ideal: balanced portfolio with stars and cash cows
    health_score = (stars * 30 + cows * 25 + questions * 15 + dogs * 5) / len(bcg_df)
    
    st.metric("Portfolio Health Score", f"{health_score:.1f}/100")

with col_bcg2:
    st.markdown("### 📋 Strategic Recommendations by Quadrant")
    
    # Display recommendations for each quadrant
    for quadrant in ['Stars', 'Cash Cows', 'Question Marks', 'Dogs']:
        products = bcg_df[bcg_df['Quadrant'] == quadrant]['Product'].tolist()
        count = len(products)
        
        if count > 0:
            if quadrant == 'Stars':
                st.markdown(f"""
                <div class="strategy-card">
                    <h4>⭐ Stars ({count} products)</h4>
                    <p><b>Products:</b> {', '.join(products)}</p>
                    <p><b>Strategy:</b> Invest heavily to maintain market leadership and capitalize on growth</p>
                    <p><b>Action:</b> Increase inventory, marketing, and distribution</p>
                </div>
                """, unsafe_allow_html=True)
            elif quadrant == 'Cash Cows':
                st.markdown(f"""
                <div class="strategy-card">
                    <h4>🐄 Cash Cows ({count} products)</h4>
                    <p><b>Products:</b> {', '.join(products)}</p>
                    <p><b>Strategy:</b> Harvest profits to fund Stars and Question Marks</p>
                    <p><b>Action:</b> Optimize efficiency, maintain market share</p>
                </div>
                """, unsafe_allow_html=True)
            elif quadrant == 'Question Marks':
                st.markdown(f"""
                <div class="strategy-card">
                    <h4>❓ Question Marks ({count} products)</h4>
                    <p><b>Products:</b> {', '.join(products)}</p>
                    <p><b>Strategy:</b> Analyze carefully - invest selectively or divest</p>
                    <p><b>Action:</b> Conduct market research, test targeted investments</p>
                </div>
                """, unsafe_allow_html=True)
            else:  # Dogs
                st.markdown(f"""
                <div class="strategy-card">
                    <h4>🐕 Dogs ({count} products)</h4>
                    <p><b>Products:</b> {', '.join(products)}</p>
                    <p><b>Strategy:</b> Consider discontinuing or repositioning</p>
                    <p><b>Action:</b> Reduce inventory, evaluate exit strategy</p>
                </div>
                """, unsafe_allow_html=True)

# SECTION 2: PORTER'S FIVE FORCES
st.markdown("---")
st.markdown("## 2️⃣ Porter's Five Forces Analysis")

col_porter1, col_porter2 = st.columns([2, 1])

with col_porter2:
    st.markdown("### 🎛️ Force Intensity Settings")
    
    # Scenario presets
    scenario = st.selectbox(
        "Select Scenario:",
        ["Current Market Conditions", "New Competitor Entry", 
         "Supply Chain Crisis", "Digital Disruption"]
    )
    
    # Set default values based on scenario
    if scenario == "New Competitor Entry":
        default_rivalry = 8
        default_new_entrants = 9
        default_buyers = 6
        default_substitutes = 7
        default_suppliers = 5
    elif scenario == "Supply Chain Crisis":
        default_rivalry = 7
        default_new_entrants = 4
        default_buyers = 8
        default_substitutes = 6
        default_suppliers = 9
    elif scenario == "Digital Disruption":
        default_rivalry = 9
        default_new_entrants = 8
        default_buyers = 7
        default_substitutes = 9
        default_suppliers = 6
    else:  # Current Market
        default_rivalry = 6
        default_new_entrants = 5
        default_buyers = 6
        default_substitutes = 5
        default_suppliers = 6
    
    st.markdown("#### Adjust Force Levels (1-10)")
    
    rivalry = st.slider(
        "🏢 Industry Rivalry",
        1, 10, default_rivalry,
        help="Competition among existing spare parts suppliers"
    )
    
    new_entrants = st.slider(
        "🚪 Threat of New Entrants",
        1, 10, default_new_entrants,
        help="Ease of new competitors entering market"
    )
    
    buyers = st.slider(
        "👥 Bargaining Power of Buyers",
        1, 10, default_buyers,
        help="Negotiating power of service centers/customers"
    )
    
    substitutes = st.slider(
        "🔄 Threat of Substitutes",
        1, 10, default_substitutes,
        help="Alternative parts, refurbished options"
    )
    
    suppliers = st.slider(
        "🏭 Bargaining Power of Suppliers",
        1, 10, default_suppliers,
        help="Power of manufacturers/wholesalers"
    )

with col_porter1:
    st.markdown("### ⚔️ Five Forces Radar Diagram")
    
    # Create radar chart
    forces = ['Industry\nRivalry', 'New\nEntrants', 'Buyer\nPower', 'Substitutes', 'Supplier\nPower']
    values = [rivalry, new_entrants, buyers, substitutes, suppliers]
    
    fig_radar = go.Figure()
    
    fig_radar.add_trace(go.Scatterpolar(
        r=values + [values[0]],  # Close the polygon
        theta=forces + [forces[0]],
        fill='toself',
        fillcolor='rgba(102, 126, 234, 0.4)',
        line=dict(color='#667eea', width=3),
        name='Force Intensity'
    ))
    
    # Add reference circles
    for level in [2, 4, 6, 8]:
        fig_radar.add_trace(go.Scatterpolar(
            r=[level] * (len(forces) + 1),
            theta=forces + [forces[0]],
            mode='lines',
            line=dict(color='lightgray', width=1, dash='dot'),
            showlegend=False,
            hoverinfo='skip'
        ))
    
    fig_radar.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 10],
                tickmode='linear',
                tick0=0,
                dtick=2
            )
        ),
        showlegend=False,
        height=500
    )
    
    st.plotly_chart(fig_radar, use_container_width=True)
    
    # Overall industry attractiveness
    avg_force = np.mean(values)
    
    # Calculate industry attractiveness (inverse of forces)
    attractiveness = 100 - (avg_force * 10)
    
    col_attr1, col_attr2 = st.columns(2)
    with col_attr1:
        st.metric("Average Force Intensity", f"{avg_force:.1f}/10")
    with col_attr2:
        if attractiveness >= 70:
            st.metric("Industry Attractiveness", "High", delta="Favorable")
        elif attractiveness >= 40:
            st.metric("Industry Attractiveness", "Medium", delta="Moderate")
        else:
            st.metric("Industry Attractiveness", "Low", delta="Challenging", delta_color="inverse")

# Force details
st.markdown("### 📊 Force Analysis Details")

col_f1, col_f2 = st.columns(2)

with col_f1:
    # Industry Rivalry
    rivalry_class = "force-high" if rivalry >= 7 else ("force-medium" if rivalry >= 4 else "force-low")
    st.markdown(f"""
    <div class="force-box {rivalry_class}">
        <h4>🏢 Industry Rivalry: {rivalry}/10</h4>
        <p><b>Factors:</b></p>
        <ul>
            <li>Number of competitors in spare parts market</li>
            <li>Price competition intensity</li>
            <li>Product differentiation level</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Threat of Substitutes
    sub_class = "force-high" if substitutes >= 7 else ("force-medium" if substitutes >= 4 else "force-low")
    st.markdown(f"""
    <div class="force-box {sub_class}">
        <h4>🔄 Threat of Substitutes: {substitutes}/10</h4>
        <p><b>Factors:</b></p>
        <ul>
            <li>Availability of refurbished parts</li>
            <li>Alternative repair solutions</li>
            <li>Generic vs. OEM parts</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Supplier Power
    sup_class = "force-high" if suppliers >= 7 else ("force-medium" if suppliers >= 4 else "force-low")
    st.markdown(f"""
    <div class="force-box {sup_class}">
        <h4>🏭 Supplier Power: {suppliers}/10</h4>
        <p><b>Factors:</b></p>
        <ul>
            <li>Supplier concentration</li>
            <li>Switching costs</li>
            <li>Forward integration threat</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col_f2:
    # Threat of New Entrants
    entry_class = "force-high" if new_entrants >= 7 else ("force-medium" if new_entrants >= 4 else "force-low")
    st.markdown(f"""
    <div class="force-box {entry_class}">
        <h4>🚪 New Entrants Threat: {new_entrants}/10</h4>
        <p><b>Factors:</b></p>
        <ul>
            <li>Capital requirements</li>
            <li>Distribution channel access</li>
            <li>Brand loyalty barriers</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Buyer Power
    buyer_class = "force-high" if buyers >= 7 else ("force-medium" if buyers >= 4 else "force-low")
    st.markdown(f"""
    <div class="force-box {buyer_class}">
        <h4>👥 Buyer Power: {buyers}/10</h4>
        <p><b>Factors:</b></p>
        <ul>
            <li>Buyer concentration</li>
            <li>Price sensitivity</li>
            <li>Backward integration threat</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# SECTION 3: COMPETITIVE STRATEGY ADVISOR
st.markdown("---")
st.markdown("## 3️⃣ Porter's Generic Strategies - Recommended Approach")

# Calculate best strategy based on forces
cost_leadership_score = 0
differentiation_score = 0
focus_score = 0

# Cost leadership favored when:
# - High rivalry (need efficiency)
# - High buyer power (price sensitive)
# - High threat of substitutes (price competition)
cost_leadership_score = (rivalry + buyers + substitutes) / 3

# Differentiation favored when:
# - Low threat of substitutes (unique value)
# - Low buyer power (willing to pay premium)
# - Medium rivalry (room for uniqueness)
differentiation_score = ((10 - substitutes) + (10 - buyers) + (rivalry if rivalry <= 6 else 10 - rivalry)) / 3

# Focus favored when:
# - Specific segments exist
# - Not too many new entrants (niche can be defended)
focus_score = ((10 - new_entrants) + suppliers) / 2

strategies = [
    {
        'name': 'Cost Leadership',
        'icon': '💰',
        'score': cost_leadership_score,
        'description': 'Become the lowest-cost producer in the industry',
        'actions': [
            'Optimize supply chain for maximum efficiency',
            'Negotiate bulk purchase discounts',
            'Automate inventory management',
            'Reduce operational overhead'
        ]
    },
    {
        'name': 'Differentiation',
        'icon': '⭐',
        'score': differentiation_score,
        'description': 'Offer unique value that justifies premium pricing',
        'actions': [
            'Stock premium OEM parts exclusively',
            'Provide superior customer service',
            'Offer extended warranties',
            'Build strong brand reputation'
        ]
    },
    {
        'name': 'Focus Strategy',
        'icon': '🎯',
        'score': focus_score,
        'description': 'Target a specific market segment',
        'actions': [
            'Specialize in specific vehicle brands',
            'Focus on commercial fleet customers',
            'Target premium or budget segment',
            'Develop niche expertise'
        ]
    }
]

# Sort by score
strategies.sort(key=lambda x: x['score'], reverse=True)

col_strat1, col_strat2, col_strat3 = st.columns(3)

for idx, (col, strategy) in enumerate(zip([col_strat1, col_strat2, col_strat3], strategies)):
    with col:
        is_best = idx == 0
        badge_html = '<div class="best-fit-badge">⭐ BEST FIT</div>' if is_best else ''
        actions_html = ''.join([f'<li>{action}</li>' for action in strategy['actions']])
        
        html_content = f"""
        <div class="strategy-card">
            <h3>{strategy['icon']} {strategy['name']}</h3>
            {badge_html}
            <p><b>Match Score:</b> {strategy['score']:.1f}/10</p>
            <p>{strategy['description']}</p>
            <p><b>Action Items:</b></p>
            <ul>
                {actions_html}
            </ul>
        </div>
        """
        st.markdown(html_content, unsafe_allow_html=True)

# SECTION 4: PRODUCT LIFECYCLE ANALYSIS
st.markdown("---")
st.markdown("## 4️⃣ Product Lifecycle Stage Analysis")

# Categorize products by lifecycle stage
lifecycle_data = []

for idx, row in inventory_df.iterrows():
    product = row['Product']
    
    # Simulate lifecycle stage based on various factors
    stage_prob = np.random.rand()
    
    if stage_prob < 0.15:
        stage = "Introduction"
        icon = "🚀"
        stage_class = "intro"
        actions = "Build awareness, invest in marketing"
    elif stage_prob < 0.45:
        stage = "Growth"
        icon = "📈"
        stage_class = "growth"
        actions = "Expand distribution, maximize market share"
    elif stage_prob < 0.80:
        stage = "Maturity"
        icon = "📊"
        stage_class = "maturity"
        actions = "Defend market share, optimize efficiency"
    else:
        stage = "Decline"
        icon = "📉"
        stage_class = "decline"
        actions = "Reduce costs, consider exit or rejuvenation"
    
    lifecycle_data.append({
        'Product': product,
        'Stage': stage,
        'Icon': icon,
        'Class': stage_class,
        'Actions': actions
    })

lifecycle_df = pd.DataFrame(lifecycle_data)

# Display by category
for category in inventory_df['Category'].unique():
    cat_products = inventory_df[inventory_df['Category'] == category]['Product'].tolist()
    cat_lifecycle = lifecycle_df[lifecycle_df['Product'].isin(cat_products)]
    
    st.markdown(f"### {category} Products")
    
    cols = st.columns(len(cat_lifecycle))
    
    for col, (_, lc_row) in zip(cols, cat_lifecycle.iterrows()):
        with col:
            st.markdown(f"""
            <div class="glass-card">
                <h4>{lc_row['Icon']} {lc_row['Product']}</h4>
                <span class="lifecycle-stage {lc_row['Class']}">{lc_row['Stage']}</span>
                <p style="margin-top: 10px;"><small>{lc_row['Actions']}</small></p>
            </div>
            """, unsafe_allow_html=True)

# Lifecycle distribution chart
stage_counts = lifecycle_df['Stage'].value_counts()

fig_lifecycle = px.bar(
    x=stage_counts.index,
    y=stage_counts.values,
    color=stage_counts.index,
    color_discrete_map={
        'Introduction': '#3498db',
        'Growth': '#27ae60',
        'Maturity': '#f39c12',
        'Decline': '#e74c3c'
    },
    labels={'x': 'Lifecycle Stage', 'y': 'Number of Products'},
    title='Product Lifecycle Distribution'
)

fig_lifecycle.update_layout(showlegend=False, height=300)
st.plotly_chart(fig_lifecycle, use_container_width=True)

# Navigation
st.markdown("---")
col_nav1, col_nav2, col_nav3 = st.columns([1, 2, 1])

with col_nav1:
    if st.button("⬅️ Back to Economics"):
        st.info("Navigate using the sidebar menu")

with col_nav3:
    if st.button("📊 View Dashboard ➡️"):
        st.info("Navigate to Dashboard in the sidebar")

# Footer
st.markdown("---")
st.markdown(f"*Strategic Analysis Dashboard | Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M')}*")
st.markdown("*Based on Unit II: Principles of Management and Economics - Strategic Management*")
