import streamlit as st
import pandas as pd

def render_cleaning_page():
    st.markdown("<h2 class='sub-header'>2. Data Cleaning</h2>", unsafe_allow_html=True)
    
    if 'current_df' not in st.session_state:
        st.warning("Please upload a dataset in the 'Data Upload & Preview' section first.")
        return

    df = st.session_state['current_df']
    
    st.write("Perform data cleaning operations on your dataset.")
    
    # Show current state
    st.markdown("### Current Data Overview")
    st.write(f"**Shape:** {df.shape[0]} rows, {df.shape[1]} columns")
    st.write(f"**Total Missing Values:** {df.isna().sum().sum()}")
    st.write(f"**Total Duplicates:** {df.duplicated().sum()}")
    
    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Handling Missing Values")
        missing_strategy = st.selectbox(
            "Select strategy",
            ["None", "Drop rows with missing values", "Fill with Mean (Numeric)", "Fill with Median (Numeric)", "Fill with Mode", "Fill with 0"]
        )
        
        if st.button("Apply Missing Value Strategy"):
            try:
                new_df = df.copy()
                if missing_strategy == "Drop rows with missing values":
                    new_df = new_df.dropna()
                elif missing_strategy == "Fill with Mean (Numeric)":
                    numeric_cols = new_df.select_dtypes(include=['number']).columns
                    new_df[numeric_cols] = new_df[numeric_cols].fillna(new_df[numeric_cols].mean())
                elif missing_strategy == "Fill with Median (Numeric)":
                    numeric_cols = new_df.select_dtypes(include=['number']).columns
                    new_df[numeric_cols] = new_df[numeric_cols].fillna(new_df[numeric_cols].median())
                elif missing_strategy == "Fill with Mode":
                    for col in new_df.columns:
                        new_df[col] = new_df[col].fillna(new_df[col].mode()[0])
                elif missing_strategy == "Fill with 0":
                    new_df = new_df.fillna(0)
                    
                st.session_state['current_df'] = new_df
                st.success(f"Applied: {missing_strategy}")
                st.rerun()
            except Exception as e:
                st.error(f"Error applying strategy: {e}")

    with col2:
        st.markdown("### Handling Duplicates")
        if st.button("Remove Duplicate Rows"):
            try:
                new_df = df.drop_duplicates()
                st.session_state['current_df'] = new_df
                st.success("Removed duplicate rows!")
                st.rerun()
            except Exception as e:
                st.error(f"Error removing duplicates: {e}")
                
        st.markdown("### Reset Data")
        if st.button("Reset to Original Data", type="secondary"):
            st.session_state['current_df'] = st.session_state['raw_df'].copy()
            st.success("Reset to original uploaded data!")
            st.rerun()

    st.divider()
    st.markdown("### Cleaned Data Preview")
    st.dataframe(st.session_state['current_df'].head(15), use_container_width=True)

