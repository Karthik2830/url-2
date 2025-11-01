# 📊 Dataset Usage in the Application

## ✅ YES - The Application Uses the Kaggle Dataset!

### Current Configuration:
- **Kaggle Dataset:** `hassaanmustafavi/phishing-urls-dataset`
- **Configured in:** `src/config.py` → `KAGGLE_DATASET = "hassaanmustafavi/phishing-urls-dataset"`

---

## 🔄 How It Works (Priority Order):

### 1️⃣ **First Priority: Existing Train/Test Splits**
If `data/train_data.csv` and `data/test_data.csv` exist:
- ✅ Uses these files directly (skips download)
- ⚡ Fastest option

### 2️⃣ **Second Priority: Local Dataset**
If `data/url_dataset.csv` exists:
- ✅ Uses local file
- 📁 Loads and splits it

### 3️⃣ **Third Priority: Kaggle Dataset** ⭐ **AUTOMATIC**
If no local files exist:
- ✅ **Automatically downloads from Kaggle**
- 📥 Downloads: `hassaanmustafavi/phishing-urls-dataset`
- 🎯 This is what happens when you run training for the first time

---

## 📋 Current Status in Your Project:

```
✅ CONFIGURED to use: hassaanmustafavi/phishing-urls-dataset
⏳ NOT DOWNLOADED YET (no training run yet)
📁 Data folder only has: dataset_template.csv (example file)
```

---

## 🔍 Code Flow:

### In `train_models.py` (lines 45-58):
```python
# Priority 1: Use existing splits
if TRAIN_FILE.exists() and TEST_FILE.exists():
    train_df = pd.read_csv(TRAIN_FILE)
    test_df = pd.read_csv(TEST_FILE)

# Priority 2: Use local file
elif DATA_FILE.exists():
    train_df, test_df = processor.get_processed_data()

# Priority 3: Download from Kaggle ⭐
else:
    logger.info("Local dataset not found. Downloading from Kaggle...")
    logger.info(f"Using Kaggle dataset: {KAGGLE_DATASET}")
    train_df, test_df = processor.get_processed_data(use_kaggle=True)
```

### Dataset Download Process:
1. Calls `download_kaggle_dataset()` from `data_processor.py`
2. Uses `kagglehub.dataset_download("hassaanmustafavi/phishing-urls-dataset")`
3. Automatically finds CSV file in downloaded dataset
4. Loads and processes it
5. Creates train/test splits

---

## ✅ Verification:

### To Confirm Which Dataset Was Used:

**Check the training output:**
```powershell
python.exe train_models.py
```

You'll see one of these messages:
- `"Loading existing train/test splits..."` (using existing)
- `"Loading dataset from local file: ..."` (using local)
- `"Local dataset not found. Downloading from Kaggle..."` ⭐ (using Kaggle)
- `"Using Kaggle dataset: hassaanmustafavi/phishing-urls-dataset"` ⭐

### Check Downloaded Files:
After training, check if Kaggle dataset was downloaded:
```powershell
# Look for Kaggle cache (usually in user's .cache or similar)
# Or check the logs for download location
```

---

## 🎯 Summary:

| Question | Answer |
|----------|--------|
| **Is it configured to use Kaggle dataset?** | ✅ YES |
| **Dataset name?** | `hassaanmustafavi/phishing-urls-dataset` |
| **Has it been downloaded yet?** | ❌ NO (no training run yet) |
| **Will it download automatically?** | ✅ YES (when training runs) |
| **Where is it configured?** | `src/config.py` line 23 |

---

## 🚀 When You Run Training:

```powershell
python.exe train_models.py
```

**You will see:**
```
[Step 1/7] Loading and processing data...
Local dataset not found. Downloading from Kaggle...
Using Kaggle dataset: hassaanmustafavi/phishing-urls-dataset
Downloading Kaggle dataset: hassaanmustafavi/phishing-urls-dataset
Dataset downloaded to: [path]
Found dataset file: [csv_file]
Loaded 450000 URLs
Benign: [count], Malicious: [count]
```

This confirms it's using the **Kaggle dataset**! ✅

---

## 📝 Notes:

1. **First time:** Downloads Kaggle dataset automatically
2. **Subsequent times:** Uses saved train/test splits (faster)
3. **Manual override:** Place `data/url_dataset.csv` to use your own dataset
4. **Kaggle dataset size:** ~450,000 URLs (estimated)

---

**Conclusion: YES, the application is configured and ready to use the Kaggle dataset `hassaanmustafavi/phishing-urls-dataset`! It will download it automatically when you run training.** ✅

