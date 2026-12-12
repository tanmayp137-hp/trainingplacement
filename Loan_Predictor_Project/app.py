import streamlit as st
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OrdinalEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

st.set_page_config(page_title="Bank Loan Predictor", page_icon="🏦", layout="wide")

st.title("🏦 Bank Loan Predictor AI")

# Create two tabs for your web app
tab1, tab2 = st.tabs(["🔮 Make a Prediction", "⚙️ Under the Hood (Model Training)"])

# ==========================================
# TAB 1: THE USER INTERFACE (PREDICTIONS)
# ==========================================
with tab1:
    st.write("Enter the applicant's details below to predict if they will be approved for a loan.")
    
    try:
        # Try to load the pipeline. If it doesn't exist yet, it asks the user to train it first.
        pipeline = joblib.load('loan_pipeline.pkl')
        
        col1, col2 = st.columns(2)

        with col1:
            gender = st.selectbox("Gender", ["Male", "Female"])
            married = st.selectbox("Married", ["Yes", "No"])
            dependents = st.selectbox("Dependents", ["0", "1", "2", "3+"])
            education = st.selectbox("Education", ["Graduate", "Not Graduate"])
            self_employed = st.selectbox("Self Employed", ["No", "Yes"])
            credit_history = st.selectbox("Credit History", [1.0, 0.0])

        with col2:
            app_income = st.number_input("Applicant Income (Monthly)", value=5000)
            coapp_income = st.number_input("Co-applicant Income", value=0)
            loan_amt = st.number_input("Loan Amount", value=150)
            loan_term = st.number_input("Loan Term (Days)", value=360)
            property_area = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])

        if st.button("Predict Loan Status", type="primary"):
            user_data = pd.DataFrame([[
                gender, married, dependents, education, self_employed, 
                app_income, coapp_income, loan_amt, loan_term, credit_history, property_area
            ]], columns=['Gender', 'Married', 'Dependents', 'Education', 'Self_Employed', 
                         'ApplicantIncome', 'CoapplicantIncome', 'LoanAmount', 
                         'Loan_Amount_Term', 'Credit_History', 'Property_Area'])
            
            prediction = pipeline.predict(user_data)
            
            st.markdown("---")
            if prediction[0] == 1:
                st.success("✅ **Result: Loan APPROVED**")
                st.balloons()
            else:
                st.error("❌ **Result: Loan REJECTED**")
                
    except FileNotFoundError:
        st.warning("⚠️ No trained model found! Please go to the 'Under the Hood' tab to train the model first.")

# ==========================================
# TAB 2: PROJECT SHOWCASE (LIVE TRAINING)
# ==========================================
with tab2:
    st.header("Machine Learning Pipeline & Evaluation")
    st.write("This section demonstrates the ETL process and live model training.")
    
    # 1. Load and show raw data
    st.subheader("1. Extract: Raw Data Preview")
    try:
        # IMPORTANT: Ensure this matches the exact name of your dataset
        df = pd.read_csv('train.csv') 
        st.dataframe(df.head(5))  # Shows the first 5 rows of your dataset
        
        st.write(f"**Total records in dataset:** {df.shape[0]}")
        
        # Train Button
        if st.button("🚀 Train ML Pipeline Live"):
            with st.spinner("Executing ETL and Training Model..."):
                
                # Drop rows where target is missing
                df.dropna(subset=['Loan_Status'], inplace=True)
                X = df.drop(columns=['Loan_ID', 'Loan_Status'])
                Y = df['Loan_Status'].apply(lambda x: 1 if x == 'Y' else 0)

                # Split Data
                X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, random_state=42)

                # Define Transformations (ETL)
                numeric_features = ['ApplicantIncome', 'CoapplicantIncome', 'LoanAmount', 'Loan_Amount_Term', 'Credit_History']
                numeric_transformer = SimpleImputer(strategy='median')

                categorical_features = ['Gender', 'Married', 'Dependents', 'Education', 'Self_Employed', 'Property_Area']
                categorical_transformer = Pipeline(steps=[
                    ('imputer', SimpleImputer(strategy='most_frequent')),
                    ('encoder', OrdinalEncoder(handle_unknown='use_encoded_value', unknown_value=-1))
                ])

                preprocessor = ColumnTransformer(transformers=[
                    ('num', numeric_transformer, numeric_features),
                    ('cat', categorical_transformer, categorical_features)
                ])

                # Build & Train Pipeline
                pipeline = Pipeline(steps=[
                    ('preprocessor', preprocessor),
                    ('classifier', RandomForestClassifier(n_estimators=100, random_state=42))
                ])
                
                pipeline.fit(X_train, Y_train)
                
                # Save the model
                joblib.dump(pipeline, 'loan_pipeline.pkl')
                
                # Make Predictions for Evaluation Matrix
                predictions = pipeline.predict(X_test)
                accuracy = accuracy_score(Y_test, predictions)
                
            st.success("✅ Pipeline trained and saved successfully!")
            
            # Display Evaluation Matrices beautifully
            st.subheader("2. Evaluation Matrices")
            
            # Show Accuracy prominently
            st.metric(label="Model Accuracy", value=f"{accuracy * 100:.2f}%")
            
            col_a, col_b = st.columns(2)
            
            with col_a:
                st.markdown("**Confusion Matrix**")
                # Using a dataframe to make the matrix look like a clean table
                cm = confusion_matrix(Y_test, predictions)
                cm_df = pd.DataFrame(cm, columns=["Predicted Reject (0)", "Predicted Approve (1)"], 
                                     index=["Actual Reject (0)", "Actual Approve (1)"])
                st.dataframe(cm_df)
                
            with col_b:
                st.markdown("**Classification Report**")
                # Showing the text report in a clean code block
                report = classification_report(Y_test, predictions)
                st.code(report)
                
    except FileNotFoundError:
        st.error("⚠️ Dataset not found. Make sure 'train.csv' is in your project folder!")