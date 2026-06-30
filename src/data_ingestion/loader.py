import streamlit as st
import pandas as pd
import io

def render_upload_page():
    st.markdown("<h2 class='sub-header'>1. Data Upload & Preview</h2>", unsafe_allow_html=True)
    st.write("Upload your dataset (CSV or Excel) to begin the analysis.")

    uploaded_file = st.file_uploader("Choose a file", type=["csv", "xlsx", "xls"])

    if uploaded_file is not None:
        try:
            # Determine file type and load accordingly
            file_extension = uploaded_file.name.split('.')[-1].lower()
            
            with st.spinner("Loading data..."):
                if file_extension == 'csv':
                    df = pd.read_csv(uploaded_file)
                elif file_extension in ['xlsx', 'xls']:
                    df = pd.read_excel(uploaded_file)
                else:
                    st.error("Unsupported file format!")
                    return

            # Save to session state
            st.session_state['raw_df'] = df
            st.session_state['current_df'] = df.copy() # This will be modified during cleaning

            st.success(f"Successfully loaded '{uploaded_file.name}'!")

        except Exception as e:
            st.error(f"Error loading file: {e}")
            return

    # If we have data in session state, show the preview
    if 'current_df' in st.session_state:
        df = st.session_state['current_df']
        
        st.markdown("### Dataset Overview")
        
        # Metrics
        col1, col2, col3 = st.columns(3)
        col1.metric("Rows", df.shape[0])
        col2.metric("Columns", df.shape[1])
        col3.metric("Missing Values", df.isna().sum().sum())
        
        # Previews
        tab1, tab2, tab3 = st.tabs(["Data Preview", "Column Types", "Missing Values Summary"])
        
        with tab1:
            st.dataframe(df.head(15), use_container_width=True)
            
        with tab2:
            dtypes_df = pd.DataFrame(df.dtypes, columns=['Data Type']).reset_index()
            dtypes_df.rename(columns={'index': 'Column Name'}, inplace=True)
            dtypes_df['Data Type'] = dtypes_df['Data Type'].astype(str)
            st.dataframe(dtypes_df, use_container_width=True)
            
        with tab3:
            missing_df = pd.DataFrame(df.isna().sum(), columns=['Missing Count']).reset_index()
            missing_df.rename(columns={'index': 'Column Name'}, inplace=True)
            missing_df['Missing Percentage (%)'] = round((missing_df['Missing Count'] / len(df)) * 100, 2)
            st.dataframe(missing_df, use_container_width=True)
