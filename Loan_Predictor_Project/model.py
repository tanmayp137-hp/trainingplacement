import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OrdinalEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import joblib

# Phase 1: ETL - Extract
print("Loading data...")
df = pd.read_csv('train.csv')

# Drop rows where the target variable is missing
df.dropna(subset=['Loan_Status'], inplace=True)

# Phase 1: ETL - Load (Split Features and Target)
X = df.drop(columns=['Loan_ID', 'Loan_Status'])
# Convert 'Y'/'N' to 1/0 for the ML algorithm
Y = df['Loan_Status'].apply(lambda x: 1 if x == 'Y' else 0)

X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, random_state=42)

# Phase 2: ETL - Transform (Define Pipeline Rules)
print("Building ETL transformations...")
# Fill missing numbers with the median
numeric_features = ['ApplicantIncome', 'CoapplicantIncome', 'LoanAmount', 'Loan_Amount_Term', 'Credit_History']
numeric_transformer = SimpleImputer(strategy='median')

# Fill missing text with the most frequent category, then convert text to numbers
categorical_features = ['Gender', 'Married', 'Dependents', 'Education', 'Self_Employed', 'Property_Area']
categorical_transformer = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='most_frequent')),
    ('encoder', OrdinalEncoder(handle_unknown='use_encoded_value', unknown_value=-1))
])

# Combine transformation rules
preprocessor = ColumnTransformer(
    transformers=[
        ('num', numeric_transformer, numeric_features),
        ('cat', categorical_transformer, categorical_features)
    ])

# Phase 3: Build & Train ML Pipeline
print("Training the Pipeline...")
pipeline = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('classifier', RandomForestClassifier(n_estimators=100, random_state=42))
])

# Train the entire pipeline at once
pipeline.fit(X_train, Y_train)

# Phase 4: Evaluation Matrix
print("Evaluating the model...")
predictions = pipeline.predict(X_test)

print("\n--- EVALUATION MATRICES ---")
print(f"Accuracy: {accuracy_score(Y_test, predictions) * 100:.2f}%")
print("\nConfusion Matrix:")
print(confusion_matrix(Y_test, predictions))
print("\nClassification Report:")
print(classification_report(Y_test, predictions))

# Export the trained pipeline for the web app
joblib.dump(pipeline, 'loan_pipeline.pkl')
print("\nPipeline successfully saved as loan_pipeline.pkl")