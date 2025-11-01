# 🛡️ URL Threat Detection System with Explainable AI

A production-ready machine learning system for detecting malicious URLs using ensemble methods and explainable AI techniques.

## 📋 Features

- **Multiple Model Architectures**:
  - Deep Learning: 1D-CNN, LSTM, CNN-LSTM Hybrid
  - Machine Learning: Random Forest, XGBoost, SVM
  - Ensemble: Stacking classifier combining all models

- **Feature Engineering**:
  - Handcrafted features (length, counts, security indicators, domain features)
  - Character-level encoding for deep learning models

- **Explainable AI**:
  - SHAP explanations for ML models
  - LIME explanations for DL models
  - Feature importance visualization

- **User Interface**:
  - Streamlit web application
  - Real-time URL analysis
  - Interactive visualizations
  - Model comparison

## 📁 Project Structure

```
url_threat_detector/
├── src/
│   ├── __init__.py
│   ├── config.py              # Configuration and hyperparameters
│   ├── data_processor.py      # Data loading and preprocessing
│   ├── feature_engineer.py     # Feature extraction
│   ├── model_builder.py       # Model architecture definitions
│   ├── ensemble_model.py      # Ensemble stacking
│   └── explainer.py           # SHAP and LIME explanations
├── models/                     # Saved trained models (auto-created)
├── data/                       # Dataset directory
│   └── url_dataset.csv        # Input dataset (required)
├── app.py                      # Streamlit application
├── train_models.py            # Training script
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or download the project
cd url_project

# Install dependencies
pip install -r requirements.txt
```

### 2. Prepare Dataset

You have two options for the dataset:

**Option A: Use Kaggle Dataset (Recommended)**
The system automatically downloads the Kaggle dataset `hassaanmustafavi/phishing-urls-dataset` when you run training. No manual setup needed!

**Option B: Use Local Dataset**
Place your dataset in `data/url_dataset.csv` with the following columns:
- `url`: The URL string
- `label`: Binary label (0 = benign, 1 = malicious)

Example:
```csv
url,label
https://example.com,0
http://192.168.1.1/admin,1
https://bit.ly/suspicious,1
```

**Note**: The system will automatically:
- Try to load from local file first (if exists)
- Fall back to Kaggle dataset if local file not found
- Auto-detect column names (supports various naming conventions)
- Normalize labels to binary (0/1) format

**Optional**: Download dataset manually:
```bash
python download_dataset.py
```

### 3. Train Models

```bash
python train_models.py
```

This will:
- Load and split the data
- Extract features
- Train all models (CNN, LSTM, CNN-LSTM, RF, XGBoost, SVM)
- Create ensemble model
- Save all models to `models/` directory
- Display evaluation metrics

**Note**: Training may take some time depending on your dataset size and hardware.

### 4. Run Application

```bash
streamlit run app.py
```

The application will open in your browser. Enter a URL to get:
- Threat prediction (Malicious/Safe)
- Confidence score
- Predictions from all models
- SHAP feature importance
- LIME explanations
- Detailed feature values

## 📊 Model Architecture Details

### Deep Learning Models

1. **1D-CNN**:
   - Embedding layer → Conv1D(64) → Conv1D(32) → GlobalMaxPooling → Dense(32) → Output

2. **LSTM**:
   - Embedding layer → LSTM(64) → Dense(32) → Output

3. **CNN-LSTM Hybrid**:
   - Embedding layer → Conv1D → MaxPooling → LSTM(64) → Dense(32) → Output

### Machine Learning Models

- **Random Forest**: 100 estimators, max_depth=20
- **XGBoost**: 100 estimators, max_depth=6
- **SVM**: RBF kernel, probability=True

### Ensemble

- Stacking classifier using logistic regression or dense neural network as meta-learner
- Combines predictions from all base models

## 🔍 Feature Engineering

### Handcrafted Features

- **Length Features**: URL length, domain length, path length
- **Count Features**: Special characters, digits, query parameters
- **Security Features**: IP address detection, suspicious keywords, shortened URL detection
- **Domain Features**: TLD length, subdomain count, entropy

### Deep Learning Features

- Character-level encoding (vocab_size=100, max_length=200)
- Character vocabulary built from most common characters

## 🧪 Explainable AI

### SHAP (SHapley Additive exPlanations)

- Provides feature importance for ML models
- Shows contribution of each feature to prediction
- Available for: Random Forest, XGBoost, SVM

### LIME (Local Interpretable Model-agnostic Explanations)

- Explains individual predictions for DL models
- Highlights suspicious characters in URLs
- Available for: CNN, LSTM, CNN-LSTM

## ⚙️ Configuration

All hyperparameters and settings can be modified in `src/config.py`:

- Model hyperparameters (layers, units, dropout, etc.)
- Feature engineering settings (vocab_size, max_length, etc.)
- File paths and directories
- Suspicious keywords list

## 📈 Model Performance

After training, the system displays performance metrics:
- Accuracy
- Precision
- Recall
- F1-Score

Example output:
```
Model Performance Summary
============================================================
                 accuracy  precision    recall        f1
CNN               0.9523     0.9456    0.9234    0.9344
LSTM              0.9487     0.9412    0.9187    0.9298
CNN-LSTM          0.9556     0.9512    0.9345    0.9427
Random Forest     0.9678     0.9634    0.9512    0.9572
XGBoost           0.9712     0.9689    0.9567    0.9627
SVM               0.9598     0.9545    0.9432    0.9488
Ensemble          0.9734     0.9712    0.9645    0.9678
```

## 🔧 Troubleshooting

### Models not found error

If you see "Models not found" in the Streamlit app:
1. Ensure `train_models.py` completed successfully
2. Check that `models/` directory contains model files
3. Verify dataset exists at `data/url_dataset.csv` OR Kaggle dataset is accessible

### Kaggle dataset download issues

If Kaggle dataset download fails:
1. Install kagglehub: `pip install kagglehub`
2. Configure Kaggle API credentials (usually automatic)
3. Check internet connection
4. Verify dataset name is correct: `hassaanmustafavi/phishing-urls-dataset`
5. Fall back to local dataset by placing `data/url_dataset.csv`

### SHAP/LIME not available

Install missing packages:
```bash
pip install shap lime
```

### Memory issues with large datasets

- Reduce `MAX_URL_LENGTH` in `config.py`
- Use smaller `BATCH_SIZE`
- Process data in chunks
- Consider using a subset of the dataset for testing

### Training takes too long

- Reduce `EPOCHS` for DL models
- Use fewer `n_estimators` for tree-based models
- Enable GPU for TensorFlow (if available)
- Reduce dataset size for initial testing

## 📝 Example Usage

### Python API

```python
from src.data_processor import URLDataProcessor
from src.feature_engineer import FeatureEngineer
from src.ensemble_model import EnsembleModel
from src.model_builder import ModelBuilder

# Load models
builder = ModelBuilder()
ensemble = EnsembleModel()
ensemble.load()

# Add base models
cnn = builder.load_dl_model("models/cnn_model.h5")
ensemble.add_base_model('cnn', cnn)

# Engineer features
engineer = FeatureEngineer()
engineer.load_scaler()
engineer.load_tokenizer()

# Predict
url = "https://example.com"
features = engineer.extract_handcrafted_features(pd.Series([url]))
features_scaled = engineer.transform_features(features)
sequence = engineer.create_char_sequences(pd.Series([url]))

prediction = ensemble.predict_proba(sequence, features_scaled)
print(f"Threat probability: {prediction[0]:.2%}")
```

## 🤝 Contributing

This is a production-ready template. You can:
- Add new feature extraction methods
- Experiment with different model architectures
- Improve the UI/UX
- Add more explainability methods
- Optimize for production deployment

## 📄 License

This project is provided as-is for educational and research purposes.

## 🙏 Acknowledgments

- TensorFlow/Keras for deep learning
- scikit-learn for machine learning
- SHAP and LIME teams for explainable AI tools
- Streamlit for the web framework

## 📧 Support

For issues or questions:
1. Check the troubleshooting section
2. Review configuration in `src/config.py`
3. Verify dataset format matches requirements
4. Check that all dependencies are installed

---

**Built with ❤️ for URL Threat Detection**

