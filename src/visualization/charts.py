import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from src.analytics.statistics import get_descriptive_stats, get_correlation_matrix

def render_visualization_page():
    st.markdown("<h2 class='sub-header'>3. Visualization Dashboard</h2>", unsafe_allow_html=True)
    
    if 'current_df' not in st.session_state:
        st.warning("Please upload and clean a dataset first.")
        return

    df = st.session_state['current_df']

    tab1, tab2 = st.tabs(["📊 Exploratory Data Analysis", "📈 Descriptive Statistics"])

    with tab2:
        st.markdown("### Descriptive Statistics")
        st.dataframe(get_descriptive_stats(df), use_container_width=True)

        st.markdown("### Correlation Matrix")
        corr_matrix = get_correlation_matrix(df)
        if corr_matrix is not None:
            fig = px.imshow(corr_matrix, text_auto=True, aspect="auto", color_continuous_scale='RdBu_r')
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No numeric columns available for correlation.")

    with tab1:
        st.markdown("### Dynamic Visualizations")
        
        numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
        categorical_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
        all_cols = df.columns.tolist()

        chart_type = st.selectbox("Select Chart Type", ["Bar Chart", "Histogram", "Scatter Plot", "Box Plot", "Pie Chart"])

        if chart_type == "Bar Chart":
            x_axis = st.selectbox("X-axis", categorical_cols if categorical_cols else all_cols)
            y_axis = st.selectbox("Y-axis (Numeric)", numeric_cols)
            if st.button("Generate Chart"):
                fig = px.bar(df, x=x_axis, y=y_axis, title=f"{y_axis} by {x_axis}")
                st.plotly_chart(fig, use_container_width=True)

        elif chart_type == "Histogram":
            x_axis = st.selectbox("Column", numeric_cols)
            bins = st.slider("Number of Bins", min_value=5, max_value=100, value=20)
            if st.button("Generate Chart"):
                fig = px.histogram(df, x=x_axis, nbins=bins, title=f"Distribution of {x_axis}")
                st.plotly_chart(fig, use_container_width=True)

        elif chart_type == "Scatter Plot":
            x_axis = st.selectbox("X-axis", numeric_cols, index=0)
            y_axis = st.selectbox("Y-axis", numeric_cols, index=1 if len(numeric_cols) > 1 else 0)
            color_col = st.selectbox("Color by (Optional)", ["None"] + categorical_cols)
            if st.button("Generate Chart"):
                color = None if color_col == "None" else color_col
                fig = px.scatter(df, x=x_axis, y=y_axis, color=color, title=f"{y_axis} vs {x_axis}")
                st.plotly_chart(fig, use_container_width=True)

        elif chart_type == "Box Plot":
            y_axis = st.selectbox("Y-axis (Numeric)", numeric_cols)
            x_axis = st.selectbox("X-axis (Categorical) (Optional)", ["None"] + categorical_cols)
            if st.button("Generate Chart"):
                x = None if x_axis == "None" else x_axis
                fig = px.box(df, x=x, y=y_axis, title=f"Box Plot of {y_axis}" + (f" by {x_axis}" if x else ""))
                st.plotly_chart(fig, use_container_width=True)
                
        elif chart_type == "Pie Chart":
            names = st.selectbox("Names (Categorical)", categorical_cols)
            values = st.selectbox("Values (Numeric)", numeric_cols)
            if st.button("Generate Chart"):
                # Aggregate for pie chart
                pie_df = df.groupby(names)[values].sum().reset_index()
                fig = px.pie(pie_df, names=names, values=values, title=f"Distribution of {values} by {names}", hole=0.3)
                st.plotly_chart(fig, use_container_width=True)

