import streamlit as st
import pandas as pd
import numpy as np
from sklearn.svm import SVC
import pickle
import os

# Page configuration
st.set_page_config(
    page_title="Breast Cancer Predictor",
    page_icon="🏥",
    layout="wide"
)

# Title and description
st.title("🏥 Breast Cancer Diagnosis Predictor")
st.markdown("""
This application uses a Support Vector Machine (SVM) model to predict whether a breast mass is **Benign** or **Malignant** 
based on various cell characteristics.
""")

# Load or train model
@st.cache_resource
def load_model():
    if os.path.exists('breast_cancer_model.pkl'):
        with open('breast_cancer_model.pkl', 'rb') as f:
            return pickle.load(f)
    else:
        # If model doesn't exist, we'll show a message
        return None

def scale(X, mean, std):
    """Scale input features"""
    # Ensure X is a numpy array
    if hasattr(X, 'values'):
        X = X.values
    # Ensure mean and std are numpy arrays
    mean = np.array(mean)
    std = np.array(std)
    return (X - mean) / std

# Feature names (based on correlation analysis in notebook)
feature_names = [
    'radius_mean', 'texture_mean', 'perimeter_mean', 'area_mean', 
    'smoothness_mean', 'compactness_mean', 'concavity_mean', 
    'concave points_mean', 'symmetry_mean', 'radius_se', 'perimeter_se', 
    'area_se', 'compactness_se', 'concavity_se', 'concave points_se', 
    'radius_worst', 'texture_worst', 'perimeter_worst', 'area_worst', 
    'smoothness_worst', 'compactness_worst', 'concavity_worst', 
    'concave points_worst', 'symmetry_worst', 'fractal_dimension_worst'
]

# Load model
model_data = load_model()

if model_data is None:
    st.warning("⚠️ Model not found. Please run the training script first.")
    st.info("Run `python train_model.py` to train and save the model.")
else:
    model = model_data['model']
    feature_mean = model_data['feature_mean']
    feature_std = model_data['feature_std']
    
    # Sidebar for input method selection
    st.sidebar.header("Input Method")
    input_method = st.sidebar.radio(
        "Choose how to input data:",
        ["Manual Input", "Upload CSV"]
    )
    
    if input_method == "Manual Input":
        st.header("Enter Cell Characteristics")
        
        # Create three columns for better layout
        col1, col2, col3 = st.columns(3)
        
        # Organize features into categories
        mean_features = [f for f in feature_names if f.endswith('_mean')]
        se_features = [f for f in feature_names if f.endswith('_se')]
        worst_features = [f for f in feature_names if f.endswith('_worst')]
        
        user_input = {}
        
        with col1:
            st.subheader("Mean Values")
            for feature in mean_features:
                user_input[feature] = st.number_input(
                    feature.replace('_', ' ').title(),
                    value=0.0,
                    format="%.4f",
                    key=feature
                )
        
        with col2:
            st.subheader("Standard Error")
            for feature in se_features:
                user_input[feature] = st.number_input(
                    feature.replace('_', ' ').title(),
                    value=0.0,
                    format="%.4f",
                    key=feature
                )
        
        with col3:
            st.subheader("Worst Values")
            for feature in worst_features:
                user_input[feature] = st.number_input(
                    feature.replace('_', ' ').title(),
                    value=0.0,
                    format="%.4f",
                    key=feature
                )
        
        if st.button("🔍 Predict", type="primary"):
            # Prepare input data in correct feature order
            input_df = pd.DataFrame([user_input], columns=feature_names)
            input_scaled = scale(input_df, feature_mean, feature_std)
            
            # Make prediction
            prediction = model.predict(input_scaled)[0]
            prediction_proba = model.decision_function(input_scaled)[0]
            
            # Display result
            st.markdown("---")
            st.header("Prediction Result")
            
            if prediction == 1:
                st.error("### ⚠️ Malignant (Cancerous)")
                st.warning("This prediction suggests the mass may be malignant. Please consult with a healthcare professional immediately.")
            else:
                st.success("### ✅ Benign (Non-cancerous)")
                st.info("This prediction suggests the mass is likely benign. However, always consult with a healthcare professional for proper diagnosis.")
            
            # Confidence indicator
            confidence = abs(prediction_proba)
            st.metric("Decision Function Score", f"{prediction_proba:.4f}")
            st.caption("Higher absolute values indicate higher model confidence")
    
    else:  # Upload CSV
        st.header("Upload Patient Data")
        st.markdown("Upload a CSV file with the same features as the training data.")
        
        uploaded_file = st.file_uploader("Choose a CSV file", type="csv")
        
        if uploaded_file is not None:
            df = pd.read_csv(uploaded_file)
            
            # Check if all required features are present
            missing_features = [f for f in feature_names if f not in df.columns]
            
            if missing_features:
                st.error(f"Missing features: {', '.join(missing_features)}")
            else:
                st.success("✅ All required features found!")
                
                # Show preview
                st.subheader("Data Preview")
                st.dataframe(df.head())
                
                if st.button("🔍 Predict All", type="primary"):
                    # Prepare and scale data
                    X = df[feature_names]
                    X_scaled = scale(X, feature_mean, feature_std)
                    
                    # Make predictions
                    predictions = model.predict(X_scaled)
                    decision_scores = model.decision_function(X_scaled)
                    
                    # Add predictions to dataframe
                    results_df = df.copy()
                    results_df['Prediction'] = ['Malignant' if p == 1 else 'Benign' for p in predictions]
                    results_df['Decision_Score'] = decision_scores
                    
                    # Display results
                    st.subheader("Prediction Results")
                    st.dataframe(results_df)
                    
                    # Summary statistics
                    col1, col2 = st.columns(2)
                    with col1:
                        st.metric("Total Samples", len(predictions))
                    with col2:
                        malignant_count = sum(predictions)
                        st.metric("Predicted Malignant", malignant_count)
                    
                    # Download results
                    csv = results_df.to_csv(index=False)
                    st.download_button(
                        label="📥 Download Results as CSV",
                        data=csv,
                        file_name="predictions.csv",
                        mime="text/csv"
                    )

# Footer
st.markdown("---")
st.markdown("""
**Disclaimer:** This tool is for educational purposes only and should not be used as a substitute for professional medical advice, 
diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may 
have regarding a medical condition.
""")

# Model info in sidebar
if model_data is not None:
    st.sidebar.markdown("---")
    st.sidebar.header("Model Information")
    st.sidebar.info("""
    **Model:** Support Vector Machine (SVM)  
    **Features:** 25 cell characteristics  
    **Accuracy:** ~97.3%
    """)

