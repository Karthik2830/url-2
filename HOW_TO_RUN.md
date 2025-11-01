# 🚀 How to Run the Application

## ❌ Error You Saw
```
'streamlit' is not recognized as an internal or external command
```

**Solution:** Use `python.exe -m streamlit` instead of just `streamlit`

---

## ✅ Correct Commands

### Option 1: Quick Start (If Models Already Trained)

```powershell
python.exe -m streamlit run app.py
```

### Option 2: Install & Run (First Time)

**Step 1:** Install all dependencies
```powershell
python.exe -m pip install -r requirements.txt
```

**Step 2:** Train models (downloads dataset automatically)
```powershell
python.exe train_models.py
```

**Step 3:** Run the app
```powershell
python.exe -m streamlit run app.py
```

---

## 🎯 Use Batch Scripts (Easiest!)

### For First Time Setup:
Double-click: **`run_app.bat`**

This will:
1. ✅ Install dependencies
2. ✅ Download dataset & train models
3. ✅ Launch the app

### For Subsequent Runs:
Double-click: **`start_app.bat`**

This will:
1. ✅ Just launch the app (if models exist)

---

## 🔍 Why Use `python.exe -m streamlit`?

On Windows, when you install packages with pip, they might not be added to your PATH automatically. Using `python.exe -m streamlit` tells Python to run the streamlit module directly, which always works.

---

## 📝 Quick Reference

```powershell
# Install packages
python.exe -m pip install -r requirements.txt

# Train models
python.exe train_models.py

# Run app
python.exe -m streamlit run app.py
```

---

## ⚠️ Before Running the App

Make sure models are trained! Check if this file exists:
- `models/cnn_model.h5`

If it doesn't exist, run:
```powershell
python.exe train_models.py
```

---

## 🎉 Once Running

The app will:
- Open automatically in your browser
- Show at: `http://localhost:8501`
- Allow you to enter URLs and get threat predictions!

---

**Next Step:** Run `python.exe -m streamlit run app.py` (or double-click `start_app.bat`)

