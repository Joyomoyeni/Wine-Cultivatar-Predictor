# Complete Deployment Guide

## 🎯 Step-by-Step Instructions

### PART 1: Setup Your Local Environment

#### 1.1 Download and Extract Files
1. Download all project files
2. Extract to a folder named: `WineCultivar_Project_YourName_YourMatricNo`
3. Open terminal/command prompt in this folder

#### 1.2 Install Python Dependencies
```bash
# Make sure you have Python 3.8+ installed
python --version

# Install required packages
pip install -r requirements.txt

# Or if you're using pip3
pip3 install -r requirements.txt
```

### PART 2: Train the Model

#### 2.1 Run the Jupyter Notebook
```bash
# Start Jupyter Notebook
jupyter notebook

# OR use Jupyter Lab
jupyter lab
```

#### 2.2 Open and Run model_building.ipynb
1. Navigate to `model/model_building.ipynb`
2. Click "Cell" → "Run All" (or press Shift+Enter on each cell)
3. Wait for all cells to complete
4. Verify that these files were created in the `model/` folder:
   - `wine_cultivar_model.pkl`
   - `scaler.pkl`
   - `feature_names.pkl`

**Alternative: Use Google Colab**
1. Go to https://colab.research.google.com
2. Upload `model_building.ipynb`
3. Run all cells
4. Download the generated .pkl files
5. Place them in your local `model/` folder

### PART 3: Test Locally

#### 3.1 Run the Flask Application
```bash
python app.py
```

You should see output like:
```
Model loaded successfully!
Expected features: ['alcohol', 'malic_acid', 'flavanoids', 'color_intensity', 'hue', 'proline']
 * Running on http://0.0.0.0:5000
```

#### 3.2 Test in Browser
1. Open browser and go to: `http://localhost:5000`
2. Enter sample values (provided in the interface)
3. Click "Predict Cultivar"
4. Verify you get a prediction result

### PART 4: Deploy to Render.com (Recommended)

#### 4.1 Prepare for Deployment
1. **Create GitHub account** (if you don't have one): https://github.com
2. **Install Git** (if you don't have it): https://git-scm.com/downloads

#### 4.2 Push to GitHub
```bash
# Initialize git repository
git init

# Add all files
git add .

# Commit files
git commit -m "Initial commit - Wine Cultivar Prediction System"

# Create a new repository on GitHub (via web interface)
# Name it: WineCultivar_Project

# Add remote and push
git remote add origin https://github.com/YourUsername/WineCultivar_Project.git
git branch -M main
git push -u origin main
```

**IMPORTANT**: Make sure the model files (.pkl) are included in your git repository!

#### 4.3 Deploy on Render.com
1. Go to https://render.com and sign up (you can use your GitHub account)

2. Click **"New +"** → **"Web Service"**

3. Connect your GitHub repository:
   - Click "Connect account" if needed
   - Select your repository: `WineCultivar_Project`

4. Configure the service:
   ```
   Name: wine-cultivar-predictor-yourname
   Environment: Python 3
   Build Command: pip install -r requirements.txt
   Start Command: gunicorn app:app
   ```

5. Click **"Create Web Service"**

6. Wait for deployment (5-10 minutes)

7. Once deployed, you'll get a URL like:
   `https://wine-cultivar-predictor-yourname.onrender.com`

8. Test your deployed application!

### PART 5: Alternative - Deploy to PythonAnywhere

#### 5.1 Create PythonAnywhere Account
1. Go to https://www.pythonanywhere.com
2. Sign up for a free account

#### 5.2 Upload Files
**Option A: Upload via Web Interface**
1. Go to "Files" tab
2. Create directory: `WineCultivar_Project`
3. Upload all files (drag and drop or use upload button)

**Option B: Clone from GitHub**
1. Go to "Consoles" tab
2. Start a new Bash console
3. Run:
   ```bash
   git clone https://github.com/YourUsername/WineCultivar_Project.git
   cd WineCultivar_Project
   ```

#### 5.3 Install Dependencies
```bash
# In the Bash console
pip3 install --user -r requirements.txt
```

#### 5.4 Setup Web App
1. Go to "Web" tab
2. Click "Add a new web app"
3. Choose "Manual configuration"
4. Select Python 3.9 or 3.10

#### 5.5 Configure WSGI File
1. Click on the WSGI configuration file link
2. Replace content with:
   ```python
   import sys
   
   # Add your project directory to the sys.path
   path = '/home/yourusername/WineCultivar_Project'
   if path not in sys.path:
       sys.path.append(path)
   
   from app import app as application
   ```
3. Replace `yourusername` with your PythonAnywhere username

#### 5.6 Reload and Test
1. Click the green "Reload" button
2. Visit your app at: `https://yourusername.pythonanywhere.com`

### PART 6: Complete Submission

#### 6.1 Update Submission File
Edit `WineCultivar_hosted_webGUI_link.txt`:
```
Name: Your Full Name
Matric Number: Your Matric Number
Machine Learning Algorithm Used: Random Forest Classifier
Model Persistence Method: Joblib
Live URL: https://your-deployed-app-url.com
GitHub Repository Link: https://github.com/YourUsername/WineCultivar_Project
```

#### 6.2 Prepare Submission Package
Create folder structure:
```
WineCultivar_Project_YourName_YourMatricNo/
├── app.py
├── requirements.txt
├── WineCultivar_hosted_webGUI_link.txt
├── README.md
├── model/
│   ├── model_building.ipynb
│   ├── wine_cultivar_model.pkl
│   ├── scaler.pkl
│   └── feature_names.pkl
└── templates/
    └── index.html
```

#### 6.3 Submit to Scorac.com
1. Zip the entire folder
2. Upload to Scorac.com
3. **Deadline**: Thursday, January 21, 2026, 11:59 PM

## 🔧 Troubleshooting Common Issues

### Issue 1: "No module named 'sklearn'"
```bash
pip install scikit-learn
```

### Issue 2: "Model file not found"
- Make sure you ran the Jupyter notebook completely
- Check that .pkl files exist in model/ folder
- If deploying, ensure .pkl files are in your GitHub repo

### Issue 3: Render deployment fails
- Check the build logs in Render dashboard
- Ensure requirements.txt has all dependencies
- Make sure gunicorn is in requirements.txt

### Issue 4: PythonAnywhere shows error
- Check error logs in "Error log" under Web tab
- Verify WSGI configuration path is correct
- Ensure dependencies are installed

### Issue 5: Predictions seem wrong
- Verify input values are in correct ranges
- Check that you're using the same 6 features
- Retrain model if necessary

## 📞 Need Help?

If you encounter issues:
1. Check the error message carefully
2. Review the README.md file
3. Check deployment platform documentation
4. Verify all steps were followed in order

## ✅ Final Checklist

- [ ] Python dependencies installed locally
- [ ] Jupyter notebook executed successfully
- [ ] Model files (.pkl) generated
- [ ] Flask app tested locally
- [ ] GitHub repository created
- [ ] All files pushed to GitHub
- [ ] Deployed to Render.com or PythonAnywhere
- [ ] Deployment tested and working
- [ ] WineCultivar_hosted_webGUI_link.txt updated
- [ ] Submission package prepared
- [ ] Submitted to Scorac.com before deadline

**Good luck! 🚀**