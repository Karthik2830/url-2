"""
Script to display model performance results
Run this after training to see formatted results
"""
import sys
from pathlib import Path
import pandas as pd
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import numpy as np

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

try:
    from src.config import TRAIN_FILE, TEST_FILE, MODELS_DIR
    from src.data_processor import URLDataProcessor
    from src.feature_engineer import FeatureEngineer
    from src.model_builder import ModelBuilder
    from src.ensemble_model import EnsembleModel
except ImportError as e:
    print(f"Error importing modules: {e}")
    print("Make sure dependencies are installed: pip install -r requirements.txt")
    sys.exit(1)


def display_results():
    """Display model performance results"""
    
    print("=" * 60)
    print("MODEL PERFORMANCE SUMMARY")
    print("=" * 60)
    print()
    
    # Check if models exist
    model_files = {
        'CNN': MODELS_DIR / "cnn_model.h5",
        'LSTM': MODELS_DIR / "lstm_model.h5",
        'CNN-LSTM': MODELS_DIR / "cnn_lstm_model.h5",
        'Random Forest': MODELS_DIR / "random_forest.pkl",
        'XGBoost': MODELS_DIR / "xgboost.pkl",
        'SVM': MODELS_DIR / "svm.pkl"
    }
    
    missing_models = [name for name, path in model_files.items() if not path.exists()]
    
    if missing_models:
        print("⚠️  Models not found! Please train models first:")
        print("   python.exe train_models.py")
        print()
        print("Missing models:")
        for name in missing_models:
            print(f"   - {name}")
        return
    
    # Check if test data exists
    if not TEST_FILE.exists():
        print("⚠️  Test data not found!")
        print("   Please run training first: python.exe train_models.py")
        return
    
    print("Loading test data and models...")
    print()
    
    try:
        # Load test data
        test_df = pd.read_csv(TEST_FILE)
        processor = URLDataProcessor()
        engineer = FeatureEngineer()
        
        # Load engineer components
        engineer.load_scaler()
        engineer.load_tokenizer()
        
        # Prepare test data
        test_features = engineer.extract_handcrafted_features(test_df['url'])
        X_test_features = engineer.transform_features(test_features)
        X_test_seq = engineer.create_char_sequences(test_df['url'])
        y_test = test_df['label'].values
        
        builder = ModelBuilder()
        results = {}
        
        print("Evaluating models...")
        print()
        
        # Evaluate DL models
        print("Deep Learning Models:")
        print("-" * 60)
        
        # CNN
        if model_files['CNN'].exists():
            cnn_model = builder.load_dl_model(model_files['CNN'])
            cnn_preds = (cnn_model.predict(X_test_seq, verbose=0) > 0.5).astype(int).flatten()
            results['CNN'] = {
                'accuracy': accuracy_score(y_test, cnn_preds),
                'precision': precision_score(y_test, cnn_preds),
                'recall': recall_score(y_test, cnn_preds),
                'f1': f1_score(y_test, cnn_preds)
            }
            print(f"✓ CNN evaluated")
        
        # LSTM
        if model_files['LSTM'].exists():
            lstm_model = builder.load_dl_model(model_files['LSTM'])
            lstm_preds = (lstm_model.predict(X_test_seq, verbose=0) > 0.5).astype(int).flatten()
            results['LSTM'] = {
                'accuracy': accuracy_score(y_test, lstm_preds),
                'precision': precision_score(y_test, lstm_preds),
                'recall': recall_score(y_test, lstm_preds),
                'f1': f1_score(y_test, lstm_preds)
            }
            print(f"✓ LSTM evaluated")
        
        # CNN-LSTM
        if model_files['CNN-LSTM'].exists():
            cnn_lstm_model = builder.load_dl_model(model_files['CNN-LSTM'])
            cnn_lstm_preds = (cnn_lstm_model.predict(X_test_seq, verbose=0) > 0.5).astype(int).flatten()
            results['CNN-LSTM'] = {
                'accuracy': accuracy_score(y_test, cnn_lstm_preds),
                'precision': precision_score(y_test, cnn_lstm_preds),
                'recall': recall_score(y_test, cnn_lstm_preds),
                'f1': f1_score(y_test, cnn_lstm_preds)
            }
            print(f"✓ CNN-LSTM evaluated")
        
        print()
        print("Machine Learning Models:")
        print("-" * 60)
        
        # Random Forest
        if model_files['Random Forest'].exists():
            rf_model = builder.load_ml_model(model_files['Random Forest'])
            rf_preds = rf_model.predict(X_test_features)
            results['Random Forest'] = {
                'accuracy': accuracy_score(y_test, rf_preds),
                'precision': precision_score(y_test, rf_preds),
                'recall': recall_score(y_test, rf_preds),
                'f1': f1_score(y_test, rf_preds)
            }
            print(f"✓ Random Forest evaluated")
        
        # XGBoost
        if model_files['XGBoost'].exists():
            xgb_model = builder.load_ml_model(model_files['XGBoost'])
            xgb_preds = xgb_model.predict(X_test_features)
            results['XGBoost'] = {
                'accuracy': accuracy_score(y_test, xgb_preds),
                'precision': precision_score(y_test, xgb_preds),
                'recall': recall_score(y_test, xgb_preds),
                'f1': f1_score(y_test, xgb_preds)
            }
            print(f"✓ XGBoost evaluated")
        
        # SVM
        if model_files['SVM'].exists():
            svm_model = builder.load_ml_model(model_files['SVM'])
            svm_preds = svm_model.predict(X_test_features)
            results['SVM'] = {
                'accuracy': accuracy_score(y_test, svm_preds),
                'precision': precision_score(y_test, svm_preds),
                'recall': recall_score(y_test, svm_preds),
                'f1': f1_score(y_test, svm_preds)
            }
            print(f"✓ SVM evaluated")
        
        # Ensemble
        ensemble_file = MODELS_DIR / "ensemble_model.pkl"
        if ensemble_file.exists():
            ensemble = EnsembleModel()
            ensemble.load()
            # Add base models
            if model_files['CNN'].exists():
                ensemble.add_base_model('cnn', builder.load_dl_model(model_files['CNN']))
            if model_files['LSTM'].exists():
                ensemble.add_base_model('lstm', builder.load_dl_model(model_files['LSTM']))
            if model_files['CNN-LSTM'].exists():
                ensemble.add_base_model('cnn_lstm', builder.load_dl_model(model_files['CNN-LSTM']))
            if model_files['Random Forest'].exists():
                ensemble.add_base_model('rf', builder.load_ml_model(model_files['Random Forest']))
            if model_files['XGBoost'].exists():
                ensemble.add_base_model('xgb', builder.load_ml_model(model_files['XGBoost']))
            if model_files['SVM'].exists():
                ensemble.add_base_model('svm', builder.load_ml_model(model_files['SVM']))
            
            ensemble_preds = ensemble.predict(X_test_seq, X_test_features, return_probabilities=False)
            results['Ensemble'] = {
                'accuracy': accuracy_score(y_test, ensemble_preds),
                'precision': precision_score(y_test, ensemble_preds),
                'recall': recall_score(y_test, ensemble_preds),
                'f1': f1_score(y_test, ensemble_preds)
            }
            print(f"✓ Ensemble evaluated")
        
        print()
        print("=" * 60)
        print("MODEL PERFORMANCE SUMMARY")
        print("=" * 60)
        print()
        
        # Create DataFrame and display
        df = pd.DataFrame(results).T
        df = df.round(4)
        
        # Format output nicely
        print(f"{'Model':<20} {'Accuracy':<10} {'Precision':<10} {'Recall':<10} {'F1-Score':<10}")
        print("-" * 60)
        
        for model_name in ['CNN', 'LSTM', 'CNN-LSTM', 'Random Forest', 'XGBoost', 'SVM', 'Ensemble']:
            if model_name in results:
                r = results[model_name]
                print(f"{model_name:<20} {r['accuracy']:<10.4f} {r['precision']:<10.4f} {r['recall']:<10.4f} {r['f1']:<10.4f}")
        
        print()
        print("=" * 60)
        print(f"Total Test Samples: {len(y_test)}")
        print(f"Test Data Location: {TEST_FILE}")
        print("=" * 60)
        
    except Exception as e:
        print(f"❌ Error evaluating models: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    display_results()

