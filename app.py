import streamlit as st
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="AI-Powered Data Analytics Assistant",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for a premium look
st.markdown("""
<style>
    .main-header {
        font-family: 'Inter', sans-serif;
        color: #1E3A8A;
        font-weight: 800;
        text-align: center;
        margin-bottom: 30px;
    }
    .sub-header {
        font-family: 'Inter', sans-serif;
        color: #3B82F6;
        font-weight: 600;
    }
    .stButton>button {
        background-color: #2563EB;
        color: white;
        border-radius: 8px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #1D4ED8;
        transform: translateY(-2px);
    }
</style>
""", unsafe_allow_html=True)

# Main App Execution
def main():
    st.markdown("<h1 class='main-header'>AI-Powered Data Analytics Assistant 📊</h1>", unsafe_allow_html=True)
    st.markdown("Welcome to your personal AI data assistant. Upload a dataset to get started with cleaning, visualization, predictive modeling, and intelligent insights!")

    # Sidebar Navigation
    st.sidebar.title("Navigation")
    
    # In a real app we might use st.navigation or session_state for complex routing,
    # but a simple selectbox is good for now.
    pages = [
        "1. Data Upload & Preview",
        "2. Data Cleaning",
        "3. Visualization Dashboard",
        "4. Machine Learning",
        "5. AI Insights & Chat",
        "6. Report Generation"
    ]
    
    selected_page = st.sidebar.radio("Go to", pages)
    
    if selected_page == "1. Data Upload & Preview":
        from src.data_ingestion.loader import render_upload_page
        render_upload_page()
    elif selected_page == "2. Data Cleaning":
        from src.preprocessing.clean_data import render_cleaning_page
        render_cleaning_page()
    elif selected_page == "3. Visualization Dashboard":
        from src.visualization.charts import render_visualization_page
        render_visualization_page()
    elif selected_page == "4. Machine Learning":
        from src.ml_models.train_model import render_ml_page
        render_ml_page()
    elif selected_page == "5. AI Insights & Chat":
        from src.llm_engine.chat_with_data import render_ai_insights_page
        render_ai_insights_page()
    elif selected_page == "6. Report Generation":
        from src.reports.generate_report import render_report_page
        render_report_page()

if __name__ == "__main__":
    main()
