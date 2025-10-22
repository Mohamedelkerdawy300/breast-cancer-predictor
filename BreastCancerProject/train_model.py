"""
Training script to prepare and save the breast cancer classification model
"""
import pandas as pd
import numpy as np
from sklearn.svm import SVC
import pickle

def scale(X):
    """Scale features using mean and standard deviation"""
    mean = np.mean(X, axis=0)
    std = np.std(X, axis=0)
    X_scaled = (X - mean) / std
    return X_scaled, mean, std

def train_test_split(X, y, test_size=0.2, random_state=42):
    """Custom train-test split function"""
    n_samples = X.shape[0]
    np.random.seed(random_state)
    shuffle_indices = np.random.permutation(np.arange(n_samples))
    test_size = int(n_samples * test_size)
    
    test_indices = shuffle_indices[:test_size]
    train_indices = shuffle_indices[test_size:]
    
    X_train = X.iloc[train_indices]
    X_test = X.iloc[test_indices]
    y_train = y.iloc[train_indices]
    y_test = y.iloc[test_indices]
    
    return X_train, X_test, y_train, y_test

def main():
    print("Loading data...")
    df = pd.read_csv('BreastCancer.csv')
    
    print("Preprocessing data...")
    # Drop id column
    df.drop('id', axis=1, inplace=True)
    
    # Convert diagnosis to binary (M=1, B=0)
    df['diagnosis'] = (df['diagnosis'] == 'M').astype(int)
    
    # Get correlation with diagnosis
    corr = df.corr()
    cor_target = abs(corr['diagnosis'])
    relevant_features = cor_target[cor_target > 0.2]
    
    # Get feature names (excluding diagnosis)
    feature_names = [index for index, value in relevant_features.items()]
    feature_names.remove('diagnosis')
    
    print(f"Selected {len(feature_names)} features based on correlation > 0.2")
    
    # Prepare features and target
    X = df[feature_names]
    y = df['diagnosis']
    
    # Scale features
    X_scaled, mean, std = scale(X)
    X_scaled = pd.DataFrame(X_scaled, columns=feature_names, index=X.index)
    
    # Split data
    print("Splitting data...")
    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=0.2, random_state=42
    )
    
    # Train model
    print("Training SVM model...")
    model = SVC()
    model.fit(X_train, y_train)
    
    # Evaluate
    train_score = model.score(X_train, y_train)
    test_score = model.score(X_test, y_test)
    
    print(f"Training accuracy: {train_score:.4f}")
    print(f"Testing accuracy: {test_score:.4f}")
    
    # Save model and preprocessing parameters
    print("Saving model...")
    model_data = {
        'model': model,
        'feature_names': feature_names,
        'feature_mean': mean,
        'feature_std': std
    }
    
    with open('breast_cancer_model.pkl', 'wb') as f:
        pickle.dump(model_data, f)
    
    print("Model saved successfully as 'breast_cancer_model.pkl'")
    print(f"\nModel performance:")
    print(f"  - Features: {len(feature_names)}")
    print(f"  - Training samples: {len(X_train)}")
    print(f"  - Testing samples: {len(X_test)}")
    print(f"  - Test accuracy: {test_score:.2%}")

if __name__ == "__main__":
    main()

