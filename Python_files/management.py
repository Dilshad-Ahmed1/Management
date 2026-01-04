import streamlit as st
import pandas as pd
import time



def load_data(file):
    try:
        df = pd.read_csv(file)

        df.columns = df.columns.str.strip()
    except Exception as e:
        st.error(f"Error loading {file}: {e}")
        return pd.DataFrame(columns=['Product', 'Qty', 'Time'])
    return df


def show_items():
    st.title('Inventory — Forecast Based Planning')
    st.subheader('Product Inventory')
    st.write(
        "Use the table below to view and edit the inventory. This module supports demand-supply alignment by recording stock levels, consumption signals, and adjustments driven by forecast insights."
    )


    df = load_data("inventory.csv")

    if df.empty:
        st.warning("No inventory records found in inventory.csv")
    else:

        if 'Product' not in df.columns or 'Quantity' not in df.columns:
            st.error("Required columns ('Product', 'Quantity') are missing in inventory.csv")
            return


        edited_df = st.data_editor(df, use_container_width=True)


        if not edited_df.equals(df):
            edited_df.to_csv('inventory.csv', index=False)
            st.success('Changes saved to inventory.csv — adjust reorder policies as needed for forecast alignment.')


    # Page navigation
    nav1, nav2 = st.columns([1, 1])
    with nav1:
        if st.button("Back", key="items_back"):
            st.session_state.page = 'inventory'
    with nav2:
        if st.button("Next: Recent arrivals", key="items_next"):
            st.session_state.page = 'rfid'


def show_recent_arrivals():
    st.title("RFID Arrivals — Demand Signals")


    data = load_data("rfid_data.csv")

    if data.empty:
        st.warning("No RFID arrival records found in rfid_data.csv")
    else:

        if 'Product' not in data.columns or 'Qty' not in data.columns or 'Time' not in data.columns:
            st.error("Required columns ('Product', 'Qty', 'Time') are missing in rfid_data.csv")
            return


        data_text = "\n".join([f"{row['Product']}, {row['Qty']}, {row['Time']}" for _, row in data.iterrows()])


        st.text_area("Recent arrivals (RFID feed) — use these demand signals to update forecasts", data_text, height=300)

        current_time = time.strftime('%Y-%m-%d %H:%M:%S')


        st.write(f"Last updated at {current_time} — use these timestamps to derive lead times and service-level metrics.")


        print(f"Data refreshed at {current_time}")
        print(data)

    # Navigation controls
    nav1, nav2 = st.columns([1, 1])
    with nav1:
        if st.button("Back", key="rfid_back"):
            st.session_state.page = 'inventory'
    with nav2:
        if st.button("Next: View Inventory", key="rfid_next"):
            st.session_state.page = 'view_items'





def main():
    if 'page' not in st.session_state:
        st.session_state.page = 'main'

    if st.session_state.page == 'view_items':
        show_items()
    elif st.session_state.page == 'rfid':
        show_recent_arrivals()
    else:
        show_inventory_page()


def show_inventory_page():
    st.title("Inventory & Supply Alignment")


    st.markdown("<br><br><br><br><br>", unsafe_allow_html=True)
    st.write("Open inventory controls to inspect stock, apply adjustments, and align replenishment with forecast outputs.")
    if st.button("View current Inventory"):
        st.session_state.page = 'view_items'

    st.markdown("<br><br><br><br><br>", unsafe_allow_html=True)
    st.write("View recent RFID arrivals which act as near-real-time demand signals for planning")
    if st.button("Recent arrivals"):
        st.session_state.page = 'rfid'

    # Inline navigation
    nav1, nav2 = st.columns([1, 1])
    with nav1:
        if st.button("Back", key="inventory_back"):
            st.session_state.page = 'main'
    with nav2:
        if st.button("Next: Forecast", key="inventory_next"):
            st.session_state.page = 'forecast'

    if st.sidebar.button("Back to Home"):
        st.session_state.page = 'main'


if __name__ == "__main__":
    main()
