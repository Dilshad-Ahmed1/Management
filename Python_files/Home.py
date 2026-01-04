import streamlit as st
import pandas as pd
import management as mg
import forecast as fc

def load_credentials(file_path):
    df = pd.read_csv(file_path)
    credentials = {row['username']: row['password'] for _, row in df.iterrows()}
    return credentials

def main():
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False

    if 'page' not in st.session_state:
        st.session_state.page = 'login'

    if st.session_state.page == 'login':
        login_page()
    elif st.session_state.page == 'main':
        show_main_page()
    elif st.session_state.page == 'inventory':
        mg.show_inventory_page()
    elif st.session_state.page == 'view_items':
        mg.show_items()
    elif st.session_state.page == 'rfid':
        mg.show_recent_arrivals()
    elif st.session_state.page == 'forecast':
        fc.show_forecast_page()

def login_page():
    st.title("Forecast Based Planning — Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type='password')

    if st.button("Login"):
        credentials = load_credentials('passwords.csv')
        if username in credentials and credentials[username] == password:
            st.session_state.logged_in = True
            st.session_state.page = 'main'
            st.session_state.username = username
            st.success("Logged in")
            return
        else:
            st.error("Incorrect username or password")

def show_main_page():
    username = st.session_state.get('username', 'User')
    
    # Theme toggle in sidebar
    with st.sidebar:
        st.markdown("### 🎨 Theme Settings")
        if 'theme' not in st.session_state:
            st.session_state.theme = 'light'
        
        if st.button("🌓 Toggle Dark/Light Mode"):
            st.session_state.theme = 'dark' if st.session_state.theme == 'light' else 'light'
            st.rerun()
        
        st.markdown("---")
        st.markdown("### 📊 Analytics Dashboards")
        if st.button("📈 KPI Dashboard"):
            st.switch_page("pages/Dashboard.py")
        if st.button("🔍 Analytics Hub"):
            st.switch_page("pages/Analytics_Hub.py")
        
        st.markdown("---")
        st.markdown("### 🎓 Management & Economics")
        if st.button("📊 Economics Analysis"):
            st.switch_page("pages/economics_analysis.py")
        if st.button("🎯 Strategic Analysis"):
            st.switch_page("pages/strategic_analysis.py")
        
        st.markdown("---")
        st.info("""
        **💡 Quick Guide:**
        
        Use Streamlit's sidebar menu to navigate between pages, or click the cards below.
        """)
    
    st.markdown(
        "<div style='background: linear-gradient(90deg,#0d47a1,#42a5f5); padding:14px; border-radius:8px'>"
        f"<h2 style='color: white; margin:0'>Hi {username},</h2>"
        "<h3 style='color: #fff; margin:2px 0 6px 0'>Forecast Based Planning of Automobile Parts — Dashboard</h3>"
        "<p style='color: rgba(255,255,255,0.95); margin:0'>Demand-supply alignment, forecast-driven replenishment and multi-service operations analysis.</p>"
        "</div>",
        unsafe_allow_html=True,
    )
    
    # Main navigation buttons
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Inventory & Stock Management"):
            st.session_state.page = 'inventory'
            return
        st.info("Open the inventory module to view, edit and align stock with forecasted demand.")
    with col2:
        if st.button("Forecast & Planning"):
            st.session_state.page = 'forecast'
            return
        st.info("Access demand signals, forecasting tools and planning guidance for multi-service operations.")
    
    # Additional navigation row for analytics pages
    st.markdown("### 📊 Advanced Analytics & Dashboards")
    col3, col4 = st.columns(2)
    
    with col3:
        st.markdown("""
        <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    padding: 20px; border-radius: 10px; margin: 10px 0;'>
            <h4 style='color: white; margin: 0;'>📊 KPI Dashboard</h4>
            <p style='color: rgba(255,255,255,0.9); margin: 10px 0;'>
            View real-time metrics, inventory health scores, and RFID activity feed
            </p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("**Navigate to:** `pages/Dashboard.py` in the sidebar")
    
    with col4:
        st.markdown("""
        <div style='background: linear-gradient(135deg, #fa709a 0%, #fee140 100%); 
                    padding: 20px; border-radius: 10px; margin: 10px 0;'>
            <h4 style='color: white; margin: 0;'>📈 Analytics Hub</h4>
            <p style='color: rgba(255,255,255,0.9); margin: 10px 0;'>
            Explore demand heatmaps, correlations, forecasts, and treemap visualizations
            </p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("**Navigate to:** `pages/Analytics_Hub.py` in the sidebar")
    
    # Economics and Strategic Analysis section
    st.markdown("### 🎓 Management & Economics Analysis")
    col5, col6 = st.columns(2)
    
    with col5:
        st.markdown("""
        <div style='background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%); 
                    padding: 20px; border-radius: 10px; margin: 10px 0;'>
            <h4 style='color: white; margin: 0;'>📊 Economics Analysis</h4>
            <p style='color: rgba(255,255,255,0.9); margin: 10px 0;'>
            Demand-supply equilibrium, price elasticity calculator, and market dynamics
            </p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("**Navigate to:** `pages/economics_analysis.py` in the sidebar")
    
    with col6:
        st.markdown("""
        <div style='background: linear-gradient(135deg, #ee0979 0%, #ff6a00 100%); 
                    padding: 20px; border-radius: 10px; margin: 10px 0;'>
            <h4 style='color: white; margin: 0;'>🎯 Strategic Analysis</h4>
            <p style='color: rgba(255,255,255,0.9); margin: 10px 0;'>
            BCG Matrix, Porter's Five Forces, and competitive strategy recommendations
            </p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("**Navigate to:** `pages/strategic_analysis.py` in the sidebar")

if __name__ == "__main__":
    main()
