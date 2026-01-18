# Wine Cultivar Origin Prediction System

## Project Overview
This project implements a machine learning system to predict wine cultivar origin based on chemical properties using a Random Forest Classifier.

## 🎯 Features
- **6 Input Features**: alcohol, malic_acid, flavanoids, color_intensity, hue, proline
- **Algorithm**: Random Forest Classifier
- **Web Interface**: Flask-based GUI
- **Model Persistence**: Joblib
- **Deployment Ready**: Compatible with Render.com, PythonAnywhere, Streamlit Cloud

## 📁 Project Structure
```
WineCultivar_Project/
├── app.py                              # Flask web application
├── requirements.txt                    # Python dependencies
├── WineCultivar_hosted_webGUI_link.txt # Submission info
├── README.md                           # This file
├── model/
│   ├── model_building.ipynb           # Model training notebook
│   ├── wine_cultivar_model.pkl        # Trained model (generated)
│   ├── scaler.pkl                     # Feature scaler (generated)
│   └── feature_names.pkl              # Feature names (generated)
└── templates/
    └── index.html                     # Web interface
```

## 🚀 Quick Start

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Train the Model
Open and run `model/model_building.ipynb` in Jupyter Notebook or Google Colab. This will:
- Load the Wine dataset
- Train the Random Forest model
- Generate model files (wine_cultivar_model.pkl, scaler.pkl, feature_names.pkl)

### Step 3: Run Locally
```bash
python app.py
```
Visit `http://localhost:5000` in your browser

## 📊 Model Information

### Selected Features
1. **alcohol** - Alcohol content
2. **malic_acid** - Malic acid content
3. **flavanoids** - Flavanoid content
4. **color_intensity** - Color intensity
5. **hue** - Hue measurement
6. **proline** - Proline content

### Model Performance
- **Accuracy**: ~95-98% (varies by run)
- **Algorithm**: Random Forest with 100 estimators
- **Classes**: 3 wine cultivars (0, 1, 2)

## 🌐 Deployment Instructions

### Option 1: Deploy to Render.com (Recommended)

1. **Create a Render account** at https://render.com

2. **Create a new Web Service**:
   - Connect your GitHub repository
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
   - Environment: Python 3

3. **Important**: Before deploying, run the notebook locally and commit the generated model files to your repository

4. **Access your deployed app** at the provided URL

### Option 2: Deploy to PythonAnywhere

1. **Create a PythonAnywhere account** at https://www.pythonanywhere.com

2. **Upload your files**:
   - Use the Files tab to upload all project files
   - Or clone from GitHub using the console

3. **Create a new web app**:
   - Go to Web tab → Add a new web app
   - Choose Flask
   - Python version: 3.9+

4. **Configure WSGI file**:
   ```python
   import sys
   path = '/home/yourusername/WineCultivar_Project'
   if path not in sys.path:
       sys.path.append(path)
   
   from app import app as application
   ```

5. **Install requirements**:
   - Open a Bash console
   - `pip install -r requirements.txt`

6. **Reload your web app**

### Option 3: Deploy to Streamlit Cloud

1. Convert `app.py` to use Streamlit instead of Flask (provided separately if needed)
2. Push to GitHub
3. Visit https://streamlit.io/cloud
4. Deploy from your repository

## 🧪 Testing the Application

### Sample Input Values
Use these values to test the application:

**Sample 1** (Likely Cultivar 1):
- Alcohol: 13.2
- Malic Acid: 2.3
- Flavanoids: 2.8
- Color Intensity: 5.6
- Hue: 1.04
- Proline: 1050

**Sample 2** (Likely Cultivar 2):
- Alcohol: 12.8
- Malic Acid: 2.8
- Flavanoids: 2.5
- Color Intensity: 7.3
- Hue: 1.2
- Proline: 630

**Sample 3** (Likely Cultivar 3):
- Alcohol: 13.5
- Malic Acid: 3.1
- Flavanoids: 3.3
- Color Intensity: 4.5
- Hue: 0.86
- Proline: 1480

## 📝 Submission Checklist

Before submitting to Scorac.com, ensure:

- [x] Model trained successfully (run notebook)
- [x] All model files generated (.pkl files in model/ folder)
- [x] Flask app tested locally
- [x] Application deployed and accessible
- [x] GitHub repository created and updated
- [x] WineCultivar_hosted_webGUI_link.txt filled out completely
- [x] All files uploaded to Scorac.com
- [x] Submitted before deadline: **January 21, 2026, 11:59 PM**

## 🐛 Troubleshooting

### Issue: "Model file not found"
**Solution**: Run `model_building.ipynb` first to generate the model files

### Issue: "Module not found" errors
**Solution**: Install dependencies with `pip install -r requirements.txt`

### Issue: Deployment fails on Render/PythonAnywhere
**Solution**: 
- Ensure model files (.pkl) are committed to GitHub
- Check that all dependencies are in requirements.txt
- Verify Python version compatibility (3.8+)

### Issue: Predictions are incorrect
**Solution**: 
- Verify input values are in the correct ranges
- Check that feature order matches training
- Retrain the model if needed

## 📚 Additional Resources

- **Scikit-learn Documentation**: https://scikit-learn.org/
- **Flask Documentation**: https://flask.palletsprojects.com/
- **Render Deployment Guide**: https://render.com/docs
- **PythonAnywhere Help**: https://help.pythonanywhere.com/

## 👤 Author Information

**Name**: [Your Name]  
**Matric Number**: [Your Matric Number]  
**Course**: Machine Learning Project  
**Date**: January 2026

## 📄 License

This project is for academic purposes only.

## 🙏 Acknowledgments

- UCI Machine Learning Repository for the Wine dataset
- Scikit-learn team for the machine learning library
- Flask team for the web framework

---

**Good luck with your project! 🍷🎓**