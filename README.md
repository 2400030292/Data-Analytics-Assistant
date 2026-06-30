# AI-Powered Data Analytics Assistant 📊

An end-to-end data analytics platform built with Python, Streamlit, Pandas, Scikit-learn, and LangChain (Google Gemini API). This project automates data cleaning, visualization, machine learning predictions, and intelligent business reporting.

## Features

- **Data Upload & Preview:** Supports CSV and Excel file formats. Provides an initial overview of data types, missing values, and dataset shape.
- **Data Cleaning:** Interactive UI to handle missing values (drop or impute with mean/median/mode) and remove duplicates.
- **Visualization Dashboard:** Generates dynamic, interactive charts (Bar, Histogram, Scatter, Box, Pie) and correlation matrices using Plotly.
- **Predictive Analytics (ML):** Train regression or classification models (Linear/Logistic Regression, Random Forest) on the fly, complete with performance evaluation metrics.
- **AI Business Insights:** Automatically analyzes your dataset statistics using the Google Gemini API to generate actionable business insights, trends, and anomaly detection.
- **Chat with Data:** Query your dataset using natural language to extract specific figures or insights effortlessly.
- **Report Generation:** Export an automated PDF summary report of your dataset's descriptive statistics.

## Tech Stack

- **Frontend:** Streamlit
- **Data Manipulation:** Pandas, NumPy
- **Machine Learning:** Scikit-learn
- **Visualization:** Plotly Express
- **LLM / AI Engine:** LangChain, Google Gemini API
- **PDF Generation:** ReportLab

## Getting Started

### Prerequisites

- Python 3.9+
- Google Gemini API Key

### Installation

1. Clone the repository and navigate to the project directory:
   ```bash
   cd "D:\Data Science Project"
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Configure your API key:
   - Open the `.env` file and replace `"your_api_key_here"` with your actual Google Gemini API key.

### Running the App

Start the Streamlit development server:

```bash
streamlit run app.py
```

The application will launch in your default web browser at `http://localhost:8501`.

## Deployment

To deploy this application:
1. Push the code to a GitHub repository.
2. Sign in to [Streamlit Community Cloud](https://streamlit.io/cloud).
3. Connect your GitHub account and select this repository.
4. Add your `GOOGLE_API_KEY` in the Streamlit Cloud Secrets management section.
5. Deploy!

## License
MIT License
