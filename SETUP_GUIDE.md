# Setup and Run Guide

## Step 1: Install Python (if not installed)

If Python is not installed or not accessible, you need to install it:

1. **Option A - Microsoft Store (Easiest)**:
   - Open Microsoft Store
   - Search for "Python 3.12" or "Python 3.11"
   - Click Install

2. **Option B - Official Website**:
   - Go to https://www.python.org/downloads/
   - Download Python 3.11 or 3.12
   - During installation, check "Add Python to PATH"

3. **Restart your terminal/IDE after installation**

## Step 2: Verify Python Installation

Open a new terminal/PowerShell and run:
```bash
python --version
# OR
py --version
# OR
python3 --version
```

You should see something like: `Python 3.11.x` or `Python 3.12.x`

## Step 3: Install Dependencies

Once Python is working, install all required packages:

```bash
pip install -r requirements.txt
```

This will install:
- pandas, numpy, scikit-learn
- tensorflow, keras
- xgboost
- shap, lime
- streamlit
- kagglehub
- tqdm, urllib3

**Note**: Installation may take several minutes, especially for TensorFlow.

## Step 4: Download Dataset and Train Models

Run the training script (this will automatically download the Kaggle dataset):

```bash
python train_models.py
```

**Important Notes**:
- This will download the dataset from Kaggle (requires internet connection)
- Training will take time depending on your system (could be 30 minutes to several hours)
- Make sure you have enough disk space (several GB for the dataset and models)

**Alternative - Manual Dataset Download**:
If you want to download the dataset separately first:
```bash
python download_dataset.py
```

## Step 5: Run the Streamlit Application

Once training is complete, run the web application:

```bash
streamlit run app.py
```

The application will open in your browser automatically at `http://localhost:8501`

## Troubleshooting

### Python not found
- Make sure Python is installed and added to PATH
- Try restarting your terminal/IDE
- Use the full path to Python (e.g., `C:\Python311\python.exe`)

### pip not found
- Python should come with pip
- Try: `python -m pip install -r requirements.txt`

### Kaggle download issues
- Ensure internet connection
- Install kagglehub: `pip install kagglehub`
- Kaggle credentials are usually handled automatically

### Memory errors during training
- Reduce batch size in `src/config.py` (change `BATCH_SIZE = 64`)
- Use a smaller dataset subset
- Close other applications to free up memory

### Models not found in app
- Ensure `train_models.py` completed successfully
- Check that `models/` directory contains `.h5` and `.pkl` files

## Quick Start (All Commands)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Train models (downloads dataset automatically)
python train_models.py

# 3. Run application
streamlit run app.py
```

---

**Need Help?** Check the main README.md for more details.

