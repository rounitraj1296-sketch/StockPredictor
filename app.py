import streamlit as st
from controllers.main_controller import run_app

# ==================================
# PAGE CONFIG
# ==================================
st.set_page_config(
    page_title="AI Trading Dashboard",
    layout="wide"
)

# ==================================
# MAIN DASHBOARD
# ==================================
run_app()
