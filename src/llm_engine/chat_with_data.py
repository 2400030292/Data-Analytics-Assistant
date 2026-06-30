import streamlit as st
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_experimental.agents.agent_toolkits.pandas.base import create_pandas_dataframe_agent
from src.analytics.insights import generate_automated_insights

def render_ai_insights_page():
    st.markdown("<h2 class='sub-header'>5. AI Insights & Chat With Data</h2>", unsafe_allow_html=True)
    
    if 'current_df' not in st.session_state:
        st.warning("Please upload and clean a dataset first.")
        return

    df = st.session_state['current_df']
    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key or api_key == "your_api_key_here":
        st.warning("Please configure your Google Gemini API Key in the `.env` file to use this module.")
        st.info("You can get an API key from Google AI Studio.")
        return

    tab1, tab2 = st.tabs(["🤖 Chat With Data", "💡 Automated Insights"])

    with tab2:
        st.markdown("### AI-Powered Business Insights")
        st.write("Automatically analyze your dataset to discover trends, anomalies, and recommendations.")
        
        if st.button("Generate Insights"):
            insights = generate_automated_insights(df)
            if insights:
                st.markdown(insights)

    with tab1:
        st.markdown("### Chat with your Dataset")
        st.write("Ask natural language questions about your data (e.g., 'What is the average revenue by region?').")

        # Initialize chat history
        if "messages" not in st.session_state:
            st.session_state.messages = []

        # Display chat messages from history on app rerun
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        # Accept user input
        if prompt := st.chat_input("Ask a question about your data..."):
            # Display user message in chat message container
            st.chat_message("user").markdown(prompt)
            # Add user message to chat history
            st.session_state.messages.append({"role": "user", "content": prompt})

            with st.chat_message("assistant"):
                try:
                    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=api_key, temperature=0)
                    agent = create_pandas_dataframe_agent(
                        llm, 
                        df, 
                        verbose=True, 
                        allow_dangerous_code=True # Required for pandas agent in newer langchain versions
                    )
                    
                    with st.spinner("Thinking..."):
                        response = agent.invoke(prompt)
                        output = response.get("output", "Sorry, I couldn't process that.")
                        st.markdown(output)
                        st.session_state.messages.append({"role": "assistant", "content": output})
                except Exception as e:
                    st.error(f"Error: {e}")
                    st.session_state.messages.append({"role": "assistant", "content": f"Error: {e}"})

