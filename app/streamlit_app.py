import streamlit as st
from app.pages import (
    page_01_project_overview,
    page_02_data_ingestion,
    page_03_data_understanding,
    page_04_data_quality,
    page_05_data_cleaning,
    page_06_eda,
    page_07_text_analysis,
    page_08_feature_engineering,
    page_09_model_training,
    page_10_model_comparison,
    page_11_explainable_ai,
    page_12_ai_assistant_demo,
    page_13_final_report,
)

PAGES = {
    "01 Project Overview": page_01_project_overview,
    "02 Data Ingestion from SQL": page_02_data_ingestion,
    "03 Data Understanding": page_03_data_understanding,
    "04 Data Quality Check": page_04_data_quality,
    "05 Data Cleaning": page_05_data_cleaning,
    "06 Exploratory Data Analysis": page_06_eda,
    "07 Text Analysis": page_07_text_analysis,
    "08 Feature Engineering": page_08_feature_engineering,
    "09 Model Training": page_09_model_training,
    "10 Model Comparison": page_10_model_comparison,
    "11 Explainable AI": page_11_explainable_ai,
    "12 AI Assistant Demo": page_12_ai_assistant_demo,
    "13 Final Business Report": page_13_final_report,
}


def main():
    st.set_page_config(
        page_title="SwissLegal Intelligence Lab",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    st.sidebar.title("SwissLegal Intelligence Lab")
    selected_page = st.sidebar.radio("Choose a section", list(PAGES.keys()))

    page_module = PAGES[selected_page]
    page_module.render()

    st.sidebar.markdown("---")
    st.sidebar.markdown("Built for a professional GitHub portfolio. Step through a real Data Science case.")


if __name__ == "__main__":
    main()
