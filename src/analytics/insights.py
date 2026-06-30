import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
import os

def generate_automated_insights(df):
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key or api_key == "your_api_key_here":
        st.error("Please set a valid GOOGLE_API_KEY in your .env file to use AI features.")
        return None

    try:
        llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=api_key)
        
        # Prepare context
        stats = df.describe().to_string()
        columns = ", ".join(df.columns)
        sample_data = df.head(3).to_string()
        
        prompt = PromptTemplate(
            input_variables=["columns", "stats", "sample_data"],
            template="""
            You are an expert Data Analyst and Business Consultant.
            Analyze the following dataset information and provide 5 key automated business insights.
            
            Dataset Columns: {columns}
            
            Descriptive Statistics:
            {stats}
            
            Sample Data:
            {sample_data}
            
            Please provide:
            1. Potential Trends
            2. Anomalies or Outliers to investigate
            3. Business Recommendations
            4. Interesting Correlations (if apparent)
            
            Format the output nicely using Markdown with clear headings and bullet points.
            """
        )
        
        chain = prompt | llm
        
        with st.spinner("Analyzing data and generating insights..."):
            response = chain.invoke({
                "columns": columns,
                "stats": stats,
                "sample_data": sample_data
            })
            return response.content

    except Exception as e:
        st.error(f"Failed to generate insights: {e}")
        return None
