"""
Training script for URL Threat Detection System
Trains all models and creates ensemble
"""
import sys
import os
import numpy as np
import pandas as pd
import logging
from tqdm import tqdm
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.data_processor import URLDataProcessor
from src.feature_engineer import FeatureEngineer
from src.model_builder import ModelBuilder
from src.ensemble_model import EnsembleModel
from src.config import (
    DATA_FILE, MODELS_DIR, TRAIN_FILE, TEST_FILE, KAGGLE_DATASET,
    MODEL_CNN, MODEL_LSTM, MODEL_CNN_LSTM,
    MODEL_RF, MODEL_XGB, MODEL_SVM, MODEL_ENSEMBLE
)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def train_all_models():
    """Train all models and create ensemble"""
    
    logger.info("=" * 60)
    logger.info("URL Threat Detection System - Training Pipeline")
    logger.info("=" * 60)
    
    # Step 1: Load and process data
    logger.info("\n[Step 1/7] Loading and processing data...")
    processor = URLDataProcessor()
    
    try:
        # Check if train/test files exist, otherwise load from main file or Kaggle
        if TRAIN_FILE.exists() and TEST_FILE.exists():
            logger.info("Loading existing train/test splits...")
            train_df = pd.read_csv(TRAIN_FILE)
            test_df = pd.read_csv(TEST_FILE)
        else:
            # Try to load from local file first, then Kaggle
            if DATA_FILE.exists():
                logger.info(f"Loading dataset from local file: {DATA_FILE}")
                train_df, test_df = processor.get_processed_data()
            else:
                logger.info("Local dataset not found. Downloading from Kaggle...")
                logger.info(f"Using Kaggle dataset: {KAGGLE_DATASET}")
                train_df, test_df = processor.get_processed_data(use_kaggle=True)
        
        logger.info(f"Train set: {len(train_df)} samples")
        logger.info(f"Test set: {len(test_df)} samples")
        
    except FileNotFoundError as e:
        logger.error(f"Data file not found: {e}")
        logger.error("Please ensure the dataset exists with 'url' and 'label' columns")
        logger.error("Or install kagglehub and ensure Kaggle API is configured")
        return
    except ImportError as e:
        logger.error(f"Kaggle integration error: {e}")
        logger.error("To use Kaggle dataset, install kagglehub: pip install kagglehub")
        logger.error("And configure Kaggle API credentials")
        return
    except Exception as e:
        logger.error(f"Error loading data: {str(e)}")
        raise
    
    # Step 2: Feature engineering
    logger.info("\n[Step 2/7] Engineering features...")
    engineer = FeatureEngineer()
    
    # Handcrafted features
    logger.info("Extracting handcrafted features...")
    train_features = engineer.extract_handcrafted_features(train_df['url'])
    test_features = engineer.extract_handcrafted_features(test_df['url'])
    
    # Fit scaler on training data
    engineer.fit_scaler(train_features)
    engineer.save_scaler()
    engineer.save_tokenizer()
    
    # Scale features
    X_train_features = engineer.transform_features(train_features)
    X_test_features = engineer.transform_features(test_features)
    
    # Character sequences for DL models
    logger.info("Creating character sequences...")
    X_train_seq = engineer.create_char_sequences(train_df['url'])
    X_test_seq = engineer.create_char_sequences(test_df['url'])
    
    # Labels
    y_train = train_df['label'].values
    y_test = test_df['label'].values
    
    logger.info(f"Feature shapes - Train: {X_train_features.shape}, Test: {X_test_features.shape}")
    logger.info(f"Sequence shapes - Train: {X_train_seq.shape}, Test: {X_test_seq.shape}")
    
    # Step 3: Build and train DL models
    logger.info("\n[Step 3/7] Training Deep Learning models...")
    builder = ModelBuilder()
    
    dl_models = {}
    
    # CNN Model
    logger.info("\nTraining CNN model...")
    cnn_model = builder.build_cnn_model(
        vocab_size=len(engineer.char_to_idx),
        max_length=X_train_seq.shape[1]
    )
    cnn_model = builder.train_dl_model(
        cnn_model, X_train_seq, y_train, X_test_seq, y_test,
        model_path=MODEL_CNN
    )
    dl_models['cnn'] = cnn_model
    
    # LSTM Model
    logger.info("\nTraining LSTM model...")
    lstm_model = builder.build_lstm_model(
        vocab_size=len(engineer.char_to_idx),
        max_length=X_train_seq.shape[1]
    )
    lstm_model = builder.train_dl_model(
        lstm_model, X_train_seq, y_train, X_test_seq, y_test,
        model_path=MODEL_LSTM
    )
    dl_models['lstm'] = lstm_model
    
    # CNN-LSTM Model
    logger.info("\nTraining CNN-LSTM hybrid model...")
    cnn_lstm_model = builder.build_cnn_lstm_model(
        vocab_size=len(engineer.char_to_idx),
        max_length=X_train_seq.shape[1]
    )
    cnn_lstm_model = builder.train_dl_model(
        cnn_lstm_model, X_train_seq, y_train, X_test_seq, y_test,
        model_path=MODEL_CNN_LSTM
    )
    dl_models['cnn_lstm'] = cnn_lstm_model
    
    # Step 4: Train ML models
    logger.info("\n[Step 4/7] Training Machine Learning models...")
    
    # Random Forest
    logger.info("\nTraining Random Forest...")
    rf_model = builder.build_random_forest()
    rf_model = builder.train_ml_model(
        rf_model, X_train_features, y_train, model_path=MODEL_RF
    )
    
    # XGBoost
    logger.info("\nTraining XGBoost...")
    xgb_model = builder.build_xgboost()
    xgb_model = builder.train_ml_model(
        xgb_model, X_train_features, y_train, model_path=MODEL_XGB
    )
    
    # SVM
    logger.info("\nTraining SVM...")
    svm_model = builder.build_svm()
    svm_model = builder.train_ml_model(
        svm_model, X_train_features, y_train, model_path=MODEL_SVM
    )
    
    # Step 5: Create ensemble
    logger.info("\n[Step 5/7] Creating ensemble model...")
    ensemble = EnsembleModel()
    
    # Get predictions from all models for meta-learner training
    logger.info("Collecting base model predictions...")
    
    # DL model predictions
    cnn_preds = cnn_model.predict(X_train_seq, verbose=0).flatten()
    lstm_preds = lstm_model.predict(X_train_seq, verbose=0).flatten()
    cnn_lstm_preds = cnn_lstm_model.predict(X_train_seq, verbose=0).flatten()
    
    # ML model predictions
    rf_preds = rf_model.predict_proba(X_train_features)[:, 1]
    xgb_preds = xgb_model.predict_proba(X_train_features)[:, 1]
    svm_preds = svm_model.predict_proba(X_train_features)[:, 1]
    
    # Add base models to ensemble
    ensemble.add_base_model('cnn', cnn_model)
    ensemble.add_base_model('lstm', lstm_model)
    ensemble.add_base_model('cnn_lstm', cnn_lstm_model)
    ensemble.add_base_model('rf', rf_model)
    ensemble.add_base_model('xgb', xgb_model)
    ensemble.add_base_model('svm', svm_model)
    
    # Prepare meta-learner training data
    base_predictions = {
        'cnn': cnn_preds,
        'lstm': lstm_preds,
        'cnn_lstm': cnn_lstm_preds,
        'rf': rf_preds,
        'xgb': xgb_preds,
        'svm': svm_preds
    }
    
    # Fit meta-learner
    ensemble.fit_meta_learner(base_predictions, y_train)
    ensemble.save()
    
    # Step 6: Evaluate models
    logger.info("\n[Step 6/7] Evaluating models...")
    
    from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
    
    def evaluate_model(y_true, y_pred, model_name):
        acc = accuracy_score(y_true, y_pred)
        prec = precision_score(y_true, y_pred)
        rec = recall_score(y_true, y_pred)
        f1 = f1_score(y_true, y_pred)
        logger.info(f"{model_name} - Acc: {acc:.4f}, Prec: {prec:.4f}, Rec: {rec:.4f}, F1: {f1:.4f}")
        return {'accuracy': acc, 'precision': prec, 'recall': rec, 'f1': f1}
    
    # Evaluate individual models
    results = {}
    
    results['CNN'] = evaluate_model(
        y_test, (cnn_model.predict(X_test_seq, verbose=0) > 0.5).astype(int).flatten(), 'CNN'
    )
    results['LSTM'] = evaluate_model(
        y_test, (lstm_model.predict(X_test_seq, verbose=0) > 0.5).astype(int).flatten(), 'LSTM'
    )
    results['CNN-LSTM'] = evaluate_model(
        y_test, (cnn_lstm_model.predict(X_test_seq, verbose=0) > 0.5).astype(int).flatten(), 'CNN-LSTM'
    )
    results['Random Forest'] = evaluate_model(
        y_test, rf_model.predict(X_test_features), 'Random Forest'
    )
    results['XGBoost'] = evaluate_model(
        y_test, xgb_model.predict(X_test_features), 'XGBoost'
    )
    results['SVM'] = evaluate_model(
        y_test, svm_model.predict(X_test_features), 'SVM'
    )
    
    # Evaluate ensemble
    ensemble_preds = ensemble.predict(X_test_seq, X_test_features, return_probabilities=False)
    results['Ensemble'] = evaluate_model(y_test, ensemble_preds, 'Ensemble')
    
    # Step 7: Summary
    logger.info("\n[Step 7/7] Training completed!")
    logger.info("\n" + "=" * 60)
    logger.info("Model Performance Summary")
    logger.info("=" * 60)
    
    summary_df = pd.DataFrame(results).T
    logger.info("\n" + str(summary_df))
    
    logger.info(f"\nModels saved to: {MODELS_DIR}")
    logger.info("\nTraining pipeline completed successfully!")


if __name__ == "__main__":
    try:
        train_all_models()
    except KeyboardInterrupt:
        logger.info("\nTraining interrupted by user")
    except Exception as e:
        logger.error(f"Error during training: {str(e)}", exc_info=True)
        raise

