import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from io import BytesIO
import json
import base64
from PIL import Image
from pathlib import Path


def show_forecast_page():
        st.set_page_config(
                page_title="Inventory Management",
                page_icon=":chart:",
                layout="wide",
                initial_sidebar_state="expanded",
        )

        # Load data used to generate plots
        try:
                rfid_df = pd.read_csv("rfid_data.csv")
                rfid_df.columns = rfid_df.columns.str.strip()
        except Exception:
                rfid_df = pd.DataFrame(columns=["Product", "Qty", "Time"])

        # helper: ensure Qty numeric and Time datetime
        if "Qty" in rfid_df.columns:
                rfid_df["Qty"] = pd.to_numeric(rfid_df["Qty"], errors="coerce").fillna(0)
        if "Time" in rfid_df.columns:
                rfid_df["Time"] = pd.to_datetime(rfid_df["Time"], errors="coerce")

        def plot_top_n(df, n=20):
                agg = (
                        df.groupby("Product", dropna=True)["Qty"].sum().sort_values(ascending=False).head(n)
                )
                fig: Figure = plt.figure(figsize=(8, 6))
                ax = fig.add_subplot(1, 1, 1)
                agg.plot(kind="bar", ax=ax, color="tab:blue")
                ax.set_title(f"Top {n} Best Selling Parts (by Qty)")
                ax.set_ylabel("Quantity")
                ax.set_xlabel("Product")
                plt.xticks(rotation=45, ha="right")
                plt.tight_layout()
                return fig

        def load_images_from_notebook(nb_path, limit=10):
                imgs = []
                try:
                        nb_text = Path(nb_path).read_text(encoding='utf-8')
                        nb = json.loads(nb_text)
                        for cell in nb.get('cells', []):
                                outputs = cell.get('outputs', []) if isinstance(cell, dict) else []
                                for out in outputs:
                                        if not isinstance(out, dict):
                                                continue
                                        data = out.get('data') or {}
                                        b64 = data.get('image/png')
                                        if b64:
                                                # some notebooks store as list of strings
                                                if isinstance(b64, list):
                                                        b64 = ''.join(b64)
                                                try:
                                                        img_bytes = base64.b64decode(b64)
                                                        img = Image.open(BytesIO(img_bytes)).convert('RGB')
                                                        imgs.append(img)
                                                except Exception:
                                                        continue
                                        if len(imgs) >= limit:
                                                return imgs
                except Exception:
                        return imgs
                return imgs

        # Try to load images from the notebook; this uses the project's notebook outputs if available
        notebook_images = load_images_from_notebook(Path(__file__).resolve().parents[0].parent / 'finalel (1).ipynb')

        def plot_sales_timeseries(df):
                if df.empty or "Time" not in df.columns:
                        fig = plt.figure(figsize=(8, 4))
                        plt.text(0.5, 0.5, "No time series data available", ha="center")
                        return fig
                ts = df.dropna(subset=["Time"]).set_index("Time").resample("W")["Qty"].sum()
                fig = plt.figure(figsize=(10, 4))
                ax = fig.add_subplot(1, 1, 1)
                ts.plot(ax=ax, marker="o")
                ax.set_title("Weekly Demand (from RFID arrivals)")
                ax.set_ylabel("Quantity per week")
                ax.set_xlabel("Week")
                plt.tight_layout()
                return fig

                # Page header/banner
                st.markdown(
                        "<div style='background: linear-gradient(90deg,#8e2de2,#4a00e0); padding:12px; border-radius:8px; margin-bottom:8px'>"
                        "<h2 style='color:#fff; margin:0'>Forecast Based Planning of Automobile Parts</h2>"
                        "<div style='color: rgba(255,255,255,0.9)'>Principles of Management and Economics — Demand-Supply Alignment & Multi-service Operations</div>"
                        "</div>",
                        unsafe_allow_html=True,
                )

        col1, col2, col3, col4 = st.columns([1, 1, 1, 1])
        with col1:
                st.markdown(
                        "<h2 style='text-align: center; color: white; background-color: #007bff'>Top 20 Demand Drivers (Automobile Parts)</h2>",
                        unsafe_allow_html=True,
                )
                button1 = st.button("Click to view", key="btn1")
        with col2:
                st.markdown(
                        "<h2 style='text-align: center; color: white; background-color: #ff69b4'>Top 50 Demand Drivers (Detailed)</h2>",
                        unsafe_allow_html=True,
                )
                button2 = st.button("Click to view", key="btn2")
        with col3:
                st.markdown(
                        "<h2 style='text-align: center; color: white; background-color: #33cc33'>Demand Forecasting & Planning</h2>",
                        unsafe_allow_html=True,
                )
                button3 = st.button("Click to view", key="btn3")
        with col4:
                st.markdown(
                        "<h2 style='text-align: center; color: white; background-color: #ff9900'>Weekly Demand Signals</h2>",
                        unsafe_allow_html=True,
                )
                button4 = st.button("Click to view", key="btn4")

        if button1:
                st.title("Top 20 Demand Drivers — Summary")
                if len(notebook_images) >= 1:
                        st.image(notebook_images[2], use_column_width=True)
                else:
                        fig = plot_top_n(rfid_df, n=20)
                        st.pyplot(fig)
                st.write(
                        "These top 20 parts account for the majority of demand volume. In the Principles of Management and Economics context, use this insight to design tiered replenishment policies, prioritize service levels, and align multi-service capacity to demand."
                )
        elif button2:
                st.title("Top 50 Demand Drivers — Detailed View")
                if len(notebook_images) >= 2:
                        st.image(notebook_images[1], use_column_width=True)
                else:
                        fig = plot_top_n(rfid_df, n=50)
                        st.pyplot(fig)
                st.write(
                        "Detailed distribution of demand across top 50 SKUs. Use this to study long-tail effects, SKU rationalization, and cost-to-serve trade-offs when planning across services."
                )
        elif button3:
                st.title("Demand Forecasting & Planning")
                if len(notebook_images) >= 3:
                        st.image(notebook_images[8], use_column_width=True)
                else:
                        fig = plot_sales_timeseries(rfid_df)
                        st.pyplot(fig)
                st.write(
                        "Weekly demand trends and seasonality inform forecasting models. Translate these patterns into replenishment plans, pricing, and service allocation decisions to improve supply alignment."
                )
        elif button4:
                st.title("Weekly Demand Signals & Metrics")
                if len(notebook_images) >= 5:
                        # show two notebook images if available
                        st.image(notebook_images[3], use_column_width=True)
                        st.image(notebook_images[4], use_column_width=True)
                        
                else:
                        fig = plot_sales_timeseries(rfid_df)
                        st.pyplot(fig)
                st.write(
                        'Weekly aggregated demand helps estimate safety stock, reorder points, and service-level trade-offs in multi-service operations.'
                )

        st.text("Forecast Based Planning of Automobile Parts and Demand-Supply Alignment in Multi-service Operations")
        st.text(
                "This project demonstrates how demand signals, forecasting, and inventory policies interact to support operational decisions across multiple service lines. It covers forecasting methods, performance metrics (service level, fill rate), and managerial implications for supply allocation and economic trade-offs."
        )

        # Inline navigation: Back / Next
        nav_l, nav_r = st.columns([1, 1])
        with nav_l:
            if st.button("Back", key="forecast_back"):
                st.session_state.page = 'main'
        with nav_r:
            if st.button("Next: Inventory", key="forecast_next"):
                st.session_state.page = 'inventory'

        if st.sidebar.button("Back to Home"):
                st.session_state.page = "main"


if __name__ == "__main__":
        show_forecast_page()
