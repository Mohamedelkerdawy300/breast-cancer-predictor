# Breast Cancer Diagnosis Predictor

A machine learning web application that predicts whether a breast mass is benign or malignant based on cell characteristics using a Support Vector Machine (SVM) model.

## Features

- **Interactive Web Interface**: User-friendly Streamlit interface
- **Manual Input**: Enter individual patient data manually
- **Batch Prediction**: Upload CSV files for batch predictions
- **High Accuracy**: ~97.3% accuracy on test data
- **Downloadable Results**: Export predictions as CSV

## Installation

1. **Clone or download this repository**

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Train the model**:
```bash
python train_model.py
```

This will:
- Load the breast cancer dataset
- Perform feature selection based on correlation
- Train an SVM model
- Save the trained model as `breast_cancer_model.pkl`

## Usage

### Running the Web Application

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

### Manual Input Mode

1. Select "Manual Input" in the sidebar
2. Enter the cell characteristics in the three columns:
   - Mean Values
   - Standard Error
   - Worst Values
3. Click "🔍 Predict" to get the diagnosis prediction

### CSV Upload Mode

1. Select "Upload CSV" in the sidebar
2. Upload a CSV file with the required features
3. Click "🔍 Predict All" to process all rows
4. Download the results with predictions

## Required Features

The model uses 25 features selected based on correlation with diagnosis:

**Mean Values:**
- radius_mean
- texture_mean
- perimeter_mean
- area_mean
- smoothness_mean
- compactness_mean
- concavity_mean
- concave points_mean
- symmetry_mean

**Standard Error:**
- radius_se
- perimeter_se
- area_se
- compactness_se
- concavity_se
- concave points_se

**Worst Values:**
- radius_worst
- texture_worst
- perimeter_worst
- area_worst
- smoothness_worst
- compactness_worst
- concavity_worst
- concave points_worst
- symmetry_worst
- fractal_dimension_worst

## Model Performance

- **Algorithm**: Support Vector Machine (SVM)
- **Accuracy**: ~97.3%
- **Training/Test Split**: 80/20
- **Feature Selection**: Correlation threshold > 0.2

## Deployment Options

### Local Deployment
Already covered above - just run `streamlit run app.py`

### Cloud Deployment

#### Option 1: Streamlit Community Cloud (Free)
1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Sign in with GitHub
4. Deploy your app

#### Option 2: Heroku
```bash
# Create Procfile
echo "web: streamlit run app.py --server.port=$PORT" > Procfile

# Deploy
heroku create your-app-name
git push heroku main
```

#### Option 3: Docker
```bash
# Build image
docker build -t breast-cancer-app .

# Run container
docker run -p 8501:8501 breast-cancer-app
```

## Files

- `app.py` - Streamlit web application
- `train_model.py` - Model training script
- `requirements.txt` - Python dependencies
- `BreastCancer.csv` - Dataset
- `BreastCancer.ipynb` - Jupyter notebook with analysis
- `breast_cancer_model.pkl` - Trained model (generated after training)

## Disclaimer

This tool is for **educational purposes only** and should not be used as a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or other qualified health provider with any questions you may have regarding a medical condition.

## License

This project is provided as-is for educational purposes.

