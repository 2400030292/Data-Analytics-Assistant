import streamlit as st
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.metrics import mean_squared_error, r2_score, accuracy_score, classification_report
from sklearn.preprocessing import LabelEncoder
import joblib
import os

def render_ml_page():
    st.markdown("<h2 class='sub-header'>4. Machine Learning & Predictive Analytics</h2>", unsafe_allow_html=True)
    
    if 'current_df' not in st.session_state:
        st.warning("Please upload and clean a dataset first.")
        return

    df = st.session_state['current_df'].copy()

    st.write("Train a machine learning model to predict a target variable.")

    # Select target and features
    all_cols = df.columns.tolist()
    target_col = st.selectbox("Select Target Variable (Y)", all_cols)
    
    feature_cols = [c for c in all_cols if c != target_col]
    selected_features = st.multiselect("Select Feature Variables (X)", feature_cols, default=feature_cols)

    if not selected_features:
        st.warning("Please select at least one feature variable.")
        return

    # Determine task type based on target variable
    target_type = str(df[target_col].dtype)
    if 'object' in target_type or 'category' in target_type:
        task_type = 'Classification'
        models = ["Logistic Regression", "Random Forest Classifier"]
    else:
        # Check unique values to guess if it's classification despite numeric
        if df[target_col].nunique() < 10:
             task_type = st.radio("Auto-detected task type might be ambiguous. Please confirm:", ["Classification", "Regression"])
             if task_type == "Classification":
                 models = ["Logistic Regression", "Random Forest Classifier"]
             else:
                 models = ["Linear Regression", "Random Forest Regressor"]
        else:
            task_type = 'Regression'
            models = ["Linear Regression", "Random Forest Regressor"]

    st.write(f"**Detected Task Type:** {task_type}")
    
    model_choice = st.selectbox("Select Model", models)
    
    # Advanced Settings
    with st.expander("Advanced Settings"):
        test_size = st.slider("Test Set Size (%)", 10, 50, 20) / 100.0
        random_state = st.number_input("Random State", value=42)

    if st.button("Train Model"):
        with st.spinner("Training model..."):
            try:
                # Preprocessing for ML
                X = df[selected_features].copy()
                y = df[target_col].copy()

                # Encode categorical features
                label_encoders = {}
                for col in X.select_dtypes(include=['object', 'category']).columns:
                    le = LabelEncoder()
                    # Handle missing values as string for encoding
                    X[col] = X[col].astype(str)
                    X[col] = le.fit_transform(X[col])
                    label_encoders[col] = le

                if task_type == 'Classification':
                    # Encode target if categorical
                    if y.dtype == 'object' or str(y.dtype) == 'category':
                        y_le = LabelEncoder()
                        y = y_le.fit_transform(y.astype(str))
                    else:
                        y_le = None

                # Train Test Split
                X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=random_state)

                # Initialize Model
                if model_choice == "Linear Regression":
                    model = LinearRegression()
                elif model_choice == "Logistic Regression":
                    model = LogisticRegression(max_iter=1000)
                elif model_choice == "Random Forest Regressor":
                    model = RandomForestRegressor(random_state=random_state)
                elif model_choice == "Random Forest Classifier":
                    model = RandomForestClassifier(random_state=random_state)

                # Train
                model.fit(X_train, y_train)
                y_pred = model.predict(X_test)

                # Evaluation
                st.success("Model trained successfully!")
                st.markdown("### Model Evaluation Metrics")
                
                if task_type == 'Regression':
                    mse = mean_squared_error(y_test, y_pred)
                    r2 = r2_score(y_test, y_pred)
                    col1, col2 = st.columns(2)
                    col1.metric("Mean Squared Error (MSE)", round(mse, 4))
                    col2.metric("R² Score", round(r2, 4))
                else:
                    acc = accuracy_score(y_test, y_pred)
                    st.metric("Accuracy", f"{round(acc * 100, 2)}%")
                    st.text("Classification Report:")
                    st.code(classification_report(y_test, y_pred))

                # Save model logic (simplified)
                os.makedirs("models", exist_ok=True)
                joblib.dump(model, "models/trained_model.pkl")
                st.info("Model saved to models/trained_model.pkl")

            except Exception as e:
                st.error(f"An error occurred during training: {e}")
