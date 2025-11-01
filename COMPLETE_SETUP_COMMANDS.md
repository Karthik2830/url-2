# 🚀 Complete Setup Commands - From Scratch to Running

## 📋 Step-by-Step Commands (Copy & Paste Ready)

---

## ✅ Step 1: Verify Python Installation

```powershell
python.exe --version
```

**Expected output:** `Python 3.11.x` or `Python 3.12.x`

**If this fails:**
- Install Python from https://www.python.org/downloads/
- Make sure to check "Add Python to PATH" during installation
- Restart your terminal

---

## ✅ Step 2: Navigate to Project Directory

```powershell
cd C:\Users\Nellu\url_project
```

**Verify you're in the right place:**
```powershell
dir
```

**You should see:** `app.py`, `train_models.py`, `requirements.txt`, `src/` folder, etc.

---

## ✅ Step 3: Install All Dependencies

```powershell
python.exe -m pip install --upgrade pip
```

**Then install requirements:**
```powershell
python.exe -m pip install -r requirements.txt
```

**Time:** 5-15 minutes (first time)

**What this installs:**
- pandas, numpy, scikit-learn
- tensorflow, keras
- xgboost
- streamlit
- kagglehub
- shap, lime
- tqdm, urllib3

**Verify installation:**
```powershell
python.exe -m pip list | findstr "streamlit tensorflow pandas"
```

---

## ✅ Step 4: Train Models (Downloads Dataset & Trains)

```powershell
python.exe train_models.py
```

**What happens:**
1. ✅ Downloads Kaggle dataset automatically (`hassaanmustafavi/phishing-urls-dataset`)
2. ✅ Processes and splits data
3. ✅ Extracts features
4. ✅ Trains 6 models (CNN, LSTM, CNN-LSTM, RF, XGBoost, SVM)
5. ✅ Creates ensemble model
6. ✅ Saves all models and scalers
7. ✅ Shows performance results in terminal

**Time:** 30 minutes to 2+ hours (depends on your system)

**You'll see output like:**
```
============================================================
URL Threat Detection System - Training Pipeline
============================================================

[Step 1/7] Loading and processing data...
Local dataset not found. Downloading from Kaggle...
Using Kaggle dataset: hassaanmustafavi/phishing-urls-dataset
Downloading Kaggle dataset: hassaanmustafavi/phishing-urls-dataset
Dataset downloaded to: [path]
Loaded 450000 URLs
Train set: 360000 samples
Test set: 90000 samples

[Step 2/7] Engineering features...
...

[Step 3/7] Training Deep Learning models...
Training CNN model...
Epoch 1/10 ...
...

Model Performance Summary
============================================================
                 accuracy  precision    recall        f1
CNN               0.95+     0.94+      0.92+       0.93+
...
```

**Wait for:** "Training pipeline completed successfully!"

---

## ✅ Step 5: Verify Models Were Created

```powershell
dir models
```

**You should see:**
- `cnn_model.h5`
- `lstm_model.h5`
- `cnn_lstm_model.h5`
- `random_forest.pkl`
- `xgboost.pkl`
- `svm.pkl`
- `ensemble_model.pkl`
- `feature_scaler.pkl` ← **Important!**
- `char_tokenizer.pkl`

**If files are missing:** Training didn't complete. Check for errors and run Step 4 again.

---

## ✅ Step 6: Run the Streamlit Application

```powershell
python.exe -m streamlit run app.py
```

**What happens:**
- Streamlit server starts
- Opens your default browser automatically
- Navigates to `http://localhost:8501`
- Shows the URL Threat Detection interface

**You should see:**
```
You can now view your Streamlit app in your browser.

Local URL: http://localhost:8501
Network URL: http://192.168.x.x:8501
```

**To stop the app:** Press `Ctrl + C` in the terminal

---

## ✅ Step 7: Test the Application

1. **Open browser** (should open automatically)
2. **Enter a URL** in the text box:
   - Safe: `https://www.google.com`
   - Malicious: `http://192.168.1.1/admin`
3. **Click or press Enter**
4. **View results:**
   - Prediction (Safe/Malicious)
   - Confidence score
   - All model predictions
   - SHAP explanations
   - LIME explanations
   - Feature details

---

## 🔄 Subsequent Runs (After First Setup)

### If Models Already Trained:

**Just run the app:**
```powershell
python.exe -m streamlit run app.py
```

**Skip training** - models are already saved!

---

## 📝 Complete Command Sequence (Copy All at Once)

```powershell
# Step 1: Verify Python
python.exe --version

# Step 2: Navigate to project
cd C:\Users\Nellu\url_project

# Step 3: Upgrade pip
python.exe -m pip install --upgrade pip

# Step 4: Install dependencies
python.exe -m pip install -r requirements.txt

# Step 5: Train models (downloads dataset automatically)
python.exe train_models.py

# Step 6: Verify models created
dir models

# Step 7: Run application
python.exe -m streamlit run app.py
```

---

## 🛠️ Alternative: Use Batch Script

**Double-click:** `run_app.bat`

This does everything automatically (installation, training, running app).

---

## 🔍 Troubleshooting Commands

### Check Python:
```powershell
python.exe --version
python3 --version
py --version
```

### Check if packages installed:
```powershell
python.exe -m pip list
```

### Check if models exist:
```powershell
Test-Path models\feature_scaler.pkl
Test-Path models\cnn_model.h5
```

### Reinstall a specific package:
```powershell
python.exe -m pip install --force-reinstall streamlit
```

### Clear Streamlit cache:
```powershell
Remove-Item -Recurse -Force .streamlit -ErrorAction SilentlyContinue
```

### Check if port 8501 is in use:
```powershell
netstat -ano | findstr :8501
```

---

## 📊 Expected Output During Training

```
[Step 1/7] Loading and processing data...
Local dataset not found. Downloading from Kaggle...
Using Kaggle dataset: hassaanmustafavi/phishing-urls-dataset
Downloading Kaggle dataset...
Dataset downloaded to: [path]
Loaded 450000 URLs
Benign: 225000, Malicious: 225000
Train set: 360000 samples
Test set: 90000 samples

[Step 2/7] Engineering features...
Extracting handcrafted features...
Creating character sequences...

[Step 3/7] Training Deep Learning models...
Training CNN model...
Epoch 1/10 [==============================] ...
Training LSTM model...
Training CNN-LSTM model...

[Step 4/7] Training Machine Learning models...
Training Random Forest...
Training XGBoost...
Training SVM...

[Step 5/7] Creating ensemble model...
[Step 6/7] Evaluating models...
CNN - Acc: 0.9523, Prec: 0.9456, Rec: 0.9234, F1: 0.9344
LSTM - Acc: 0.9487, Prec: 0.9412, Rec: 0.9187, F1: 0.9298
...
Ensemble - Acc: 0.9734, Prec: 0.9712, Rec: 0.9645, F1: 0.9678

[Step 7/7] Training completed!
Training pipeline completed successfully!
```

---

## ⚠️ Common Issues & Solutions

### Issue: "Python not found"
```powershell
# Try these:
python.exe --version
python3 --version
py --version
# Use whichever works
```

### Issue: "pip not found"
```powershell
python.exe -m pip install -r requirements.txt
```

### Issue: "streamlit not found"
```powershell
python.exe -m streamlit run app.py
# (Don't use just "streamlit")
```

### Issue: "Models not found" error in app
```powershell
# Run training:
python.exe train_models.py
```

### Issue: Training too slow
- Reduce `EPOCHS = 5` in `src/config.py`
- Close other applications
- Be patient - first run takes time!

### Issue: Out of memory
- Reduce `BATCH_SIZE = 64` in `src/config.py`
- Use smaller dataset subset

---

## 🎯 Quick Start (All Commands)

```powershell
cd C:\Users\Nellu\url_project
python.exe -m pip install -r requirements.txt
python.exe train_models.py
python.exe -m streamlit run app.py
```

That's it! 🚀

---

## 📋 Checklist

- [ ] Python 3.11+ installed
- [ ] In project directory
- [ ] Dependencies installed
- [ ] Models trained
- [ ] App running
- [ ] Tested with URLs

---

## 💡 Pro Tips

1. **First time:** Run all steps in order
2. **Later runs:** Just `python.exe -m streamlit run app.py`
3. **Update models:** Run `python.exe train_models.py` again
4. **Change settings:** Edit `src/config.py`
5. **View logs:** Check terminal output during training

---

**Ready? Start with Step 1!** 🎯

