# 🚀 Quick Start Guide

## Run the Application (3 Steps)

### Option 1: Automated Script (Windows)

Simply double-click:
```
run_app.bat
```

This script will:
1. Check Python installation
2. Install dependencies
3. Download dataset & train models (if needed)
4. Launch the Streamlit app

### Option 2: Manual Steps

#### 1️⃣ Install Dependencies

Open PowerShell/Terminal in the project folder and run:

```bash
pip install -r requirements.txt
```

**If `pip` doesn't work, try:**
```bash
python -m pip install -r requirements.txt
```
or
```bash
py -m pip install -r requirements.txt
```

#### 2️⃣ Train Models

```bash
python train_models.py
```

**What happens:**
- Downloads Kaggle dataset automatically (450k+ URLs)
- Extracts features
- Trains 6 models (CNN, LSTM, CNN-LSTM, RF, XGBoost, SVM)
- Creates ensemble model
- Saves all models

**Time:** 30 minutes to 2+ hours (depending on your system)

#### 3️⃣ Run Application

```bash
streamlit run app.py
```

The app opens automatically at: `http://localhost:8501`

---

## ⚡ What You Need

1. **Python 3.8+** (3.11 or 3.12 recommended)
2. **Internet connection** (for downloading dataset and packages)
3. **8GB+ RAM** (recommended for training)
4. **5GB+ free disk space** (for dataset and models)

---

## 🔍 Verify Installation

### Check Python:
```bash
python --version
# Should show: Python 3.11.x or 3.12.x
```

### Check packages:
```bash
pip list | findstr "streamlit tensorflow pandas"
# Should show installed versions
```

---

## 📝 Common Issues

### "Python not found"
- Install Python from python.org
- Check "Add Python to PATH" during installation
- Restart terminal after installation

### "pip not found"
```bash
python -m pip install -r requirements.txt
```

### "Models not found" error in app
Run training first:
```bash
python train_models.py
```

### Training too slow?
- Reduce `EPOCHS` in `src/config.py` (change to 5)
- Use smaller dataset subset
- Close other applications

### Out of memory?
- Reduce `BATCH_SIZE` in `src/config.py` (change to 64)

---

## 🎯 Next Steps

1. **Test the app**: Enter a URL to see threat detection
2. **Try different models**: Select different models in sidebar
3. **View explanations**: Check SHAP and LIME tabs
4. **Customize**: Modify `src/config.py` for different settings

---

**Need more help?** See `SETUP_GUIDE.md` or `README.md`

