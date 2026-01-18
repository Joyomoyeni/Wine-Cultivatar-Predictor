"""
Wine Cultivar Origin Prediction System
Flask Web Application - Part B

This application provides a web interface for predicting wine cultivar origin
based on chemical properties using a trained Random Forest model.
"""

from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np
import os

app = Flask(__name__)

# Load the trained model, scaler, and feature names
MODEL_PATH = 'model/wine_cultivar_model.pkl'
SCALER_PATH = 'model/scaler.pkl'
FEATURES_PATH = 'model/feature_names.pkl'

try:
    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
    feature_names = joblib.load(FEATURES_PATH)
    print("Model loaded successfully!")
    print(f"Expected features: {feature_names}")
except Exception as e:
    print(f"Error loading model: {e}")
    print("Please run model_building.ipynb first to generate the model files.")
    model = None
    scaler = None
    feature_names = None

# Wine cultivar names
CULTIVAR_NAMES = {
    0: "Cultivar 1 (Class 0)",
    1: "Cultivar 2 (Class 1)",
    2: "Cultivar 3 (Class 2)"
}

@app.route('/')
def home():
    """Render the home page with input form"""
    return render_template('index.html', features=feature_names if feature_names else [])

@app.route('/predict', methods=['POST'])
def predict():
    """
    Handle prediction requests
    Expects JSON data with chemical properties
    Returns predicted cultivar
    """
    try:
        # Check if model is loaded
        if model is None or scaler is None:
            return jsonify({
                'error': 'Model not loaded. Please run model_building.ipynb first.',
                'success': False
            }), 500
        
        # Get input data from request
        data = request.get_json()
        
        # Extract features in the correct order
        features = []
        for feature_name in feature_names:
            if feature_name not in data:
                return jsonify({
                    'error': f'Missing feature: {feature_name}',
                    'success': False
                }), 400
            features.append(float(data[feature_name]))
        
        # Convert to numpy array and reshape
        input_data = np.array(features).reshape(1, -1)
        
        # Scale the input data
        input_scaled = scaler.transform(input_data)
        
        # Make prediction
        prediction = model.predict(input_scaled)[0]
        prediction_proba = model.predict_proba(input_scaled)[0]
        
        # Prepare response
        result = {
            'success': True,
            'prediction': int(prediction),
            'cultivar_name': CULTIVAR_NAMES[prediction],
            'confidence': {
                'Cultivar 1': float(prediction_proba[0] * 100),
                'Cultivar 2': float(prediction_proba[1] * 100),
                'Cultivar 3': float(prediction_proba[2] * 100)
            },
            'input_values': {feature_names[i]: features[i] for i in range(len(features))}
        }
        
        return jsonify(result)
    
    except ValueError as e:
        return jsonify({
            'error': f'Invalid input value: {str(e)}',
            'success': False
        }), 400
    except Exception as e:
        return jsonify({
            'error': f'Prediction error: {str(e)}',
            'success': False
        }), 500

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None,
        'features': feature_names if feature_names else []
    })

if __name__ == '__main__':
    # Check if model files exist
    if not os.path.exists(MODEL_PATH):
        print("\n" + "="*60)
        print("WARNING: Model file not found!")
        print("="*60)
        print("Please run model_building.ipynb first to generate the model.")
        print("The notebook will create the following files:")
        print(f"  - {MODEL_PATH}")
        print(f"  - {SCALER_PATH}")
        print(f"  - {FEATURES_PATH}")
        print("="*60 + "\n")
    
    # Run the Flask app
    # For local testing, use debug=True
    # For deployment, use debug=False
    app.run(debug=True, host='0.0.0.0', port=5000)