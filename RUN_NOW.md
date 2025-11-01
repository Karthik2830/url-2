# 🚀 Run Application Now - Step by Step

## Current Status
✅ Python 3.12.7 is installed  
⏳ Dependencies need to be installed  
⏳ Models need to be trained  

---

## Step-by-Step Commands

### Step 1: Install Dependencies

Open PowerShell in this folder and run:

```powershell
python.exe -m pip install -r requirements.txt
```

**Expected time:** 5-15 minutes  
**What it installs:**
- Core: pandas, numpy, scikit-learn
- Deep Learning: tensorflow, keras  
- ML: xgboost
- Explainable AI: shap, lime
- Web: streamlit
- Dataset: kagglehub

**If you see errors:**
- Make sure you have internet connection
- Try: `python.exe -m pip install --upgrade pip` first
- Some packages (like TensorFlow) are large and take time

---

### Step 2: Download Dataset & Train Models

```powershell
python.exe train_models.py
```

**Expected time:** 30 minutes to 2+ hours (depends on your system)

**What happens:**
1. Downloads Kaggle dataset (450k+ URLs) - automatic!
2. Processes and splits data
3. Extracts features
4. Trains 6 models:
   - CNN (Deep Learning)
   - LSTM (Deep Learning)
   - CNN-LSTM (Deep Learning)
   - Random Forest (ML)
   - XGBoost (ML)
   - SVM (ML)
5. Creates ensemble model
6. Saves all models to `models/` folder

**Progress indicators:**
- You'll see logging output showing progress
- Models are saved as they complete
- Final performance metrics displayed

**Note:** You can stop training with Ctrl+C and resume later - it saves progress

---

### Step 3: Run the Application

Once training completes, run:

```powershell
streamlit run app.py
```

**What happens:**
- Opens your default browser
- Navigates to `http://localhost:8501`
- Shows the URL Threat Detection interface

**To use:**
1. Enter a URL in the text box
2. Click or press Enter
3. See prediction (Malicious/Safe)
4. View confidence scores
5. Check SHAP/LIME explanations
6. Compare all model predictions

---

## Quick Commands (Copy & Paste)

```powershell
# Install everything
python.exe -m pip install -r requirements.txt

# Train models (downloads dataset automatically)
python.exe train_models.py

# Run app
streamlit run app.py
```

---

## Alternative: Use the Batch Script

Double-click `run_app.bat` - it does everything automatically!

---

## ⚠️ Important Notes

1. **First run takes time**: Downloading dataset + training = 1-2 hours
2. **Subsequent runs are fast**: Models are saved, just run `streamlit run app.py`
3. **Internet required**: For initial dataset download
4. **Disk space**: Need ~5GB free for dataset and models

---

## 🎯 What You'll See

### During Training:
```
============================================================
URL Threat Detection System - Training Pipeline
============================================================

[Step 1/7] Loading and processing data...
Downloading Kaggle dataset: hassaanmustafavi/phishing-urls-dataset
Dataset downloaded to: ...
Loaded 450000 URLs
Train set: 360000 samples
Test set: 90000 samples

[Step 2/7] Engineering features...
...

[Step 3/7] Training Deep Learning models...
Training CNN model...
Epoch 1/10 ...
...
```

### In the App:
- Clean web interface
- Real-time URL analysis
- Visualizations
- Model explanations
- Feature details

---

## 🆘 Troubleshooting

**"ModuleNotFoundError"**
→ Run Step 1 again (install dependencies)

**"Models not found" in app**
→ Complete Step 2 (train models)

**Training too slow?**
→ Reduce `EPOCHS` in `src/config.py` (change `EPOCHS = 5`)

**Out of memory?**
→ Reduce `BATCH_SIZE` in `src/config.py` (change `BATCH_SIZE = 64`)

**Kaggle download fails?**
→ Check internet connection
→ Verify: `pip install kagglehub`

---

**Ready? Start with Step 1!** 🚀

