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
    st.markdown(
        "<div style='background: linear-gradient(90deg,#0d47a1,#42a5f5); padding:14px; border-radius:8px'>"
        f"<h2 style='color: white; margin:0'>Hi {username},</h2>"
        "<h3 style='color: #fff; margin:2px 0 6px 0'>Forecast Based Planning of Automobile Parts — Dashboard</h3>"
        "<p style='color: rgba(255,255,255,0.95); margin:0'>Demand-supply alignment, forecast-driven replenishment and multi-service operations analysis.</p>"
        "</div>",
        unsafe_allow_html=True,
    )
    col1, b, col2 = st.columns(3)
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

if __name__ == "__main__":
    main()
