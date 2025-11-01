"""
Streamlit application for URL Threat Detection System
Real-time URL analysis with explainable AI
"""
import streamlit as st
import pandas as pd
import numpy as np
import sys
from pathlib import Path
import logging
import warnings
warnings.filterwarnings('ignore')

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.data_processor import URLDataProcessor
from src.feature_engineer import FeatureEngineer
from src.model_builder import ModelBuilder
from src.ensemble_model import EnsembleModel
from src.explainer import Explainer
from src.config import (
    MODEL_CNN, MODEL_LSTM, MODEL_CNN_LSTM,
    MODEL_RF, MODEL_XGB, MODEL_SVM, MODEL_ENSEMBLE,
    FEATURE_SCALER, CHAR_TOKENIZER, HANDCRAFTED_FEATURES
)

# Configure logging
logging.basicConfig(level=logging.ERROR)

# Page configuration
st.set_page_config(
    page_title="URL Threat Detector",
    page_icon="🛡️",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .prediction-box {
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    .threat {
        background-color: #ffebee;
        border-left: 5px solid #f44336;
    }
    .safe {
        background-color: #e8f5e9;
        border-left: 5px solid #4caf50;
    }
    .stProgress > div > div > div {
        background-color: #1f77b4;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'models_loaded' not in st.session_state:
    st.session_state.models_loaded = False
if 'models' not in st.session_state:
    st.session_state.models = {}


@st.cache_resource
def load_models():
    """Load all trained models"""
    try:
        models = {}
        engineer = FeatureEngineer()
        builder = ModelBuilder()
        
        # Load feature engineer components
        try:
            engineer.load_scaler()
        except ValueError as e:
            # Scaler not found or not fitted - this means models weren't trained
            raise ValueError(
                f"Models not trained. Please run 'python train_models.py' first. "
                f"Error: {str(e)}"
            )
        engineer.load_tokenizer()
        
        # Load ML models
        if MODEL_RF.exists():
            models['rf'] = builder.load_ml_model(MODEL_RF)
        if MODEL_XGB.exists():
            models['xgb'] = builder.load_ml_model(MODEL_XGB)
        if MODEL_SVM.exists():
            models['svm'] = builder.load_ml_model(MODEL_SVM)
        
        # Load DL models
        if MODEL_CNN.exists():
            models['cnn'] = builder.load_dl_model(MODEL_CNN)
        if MODEL_LSTM.exists():
            models['lstm'] = builder.load_dl_model(MODEL_LSTM)
        if MODEL_CNN_LSTM.exists():
            models['cnn_lstm'] = builder.load_dl_model(MODEL_CNN_LSTM)
        
        # Load ensemble
        if MODEL_ENSEMBLE.exists():
            ensemble = EnsembleModel()
            ensemble.load()
            # Add base models to ensemble
            for name, model in models.items():
                if name in ['cnn', 'lstm', 'cnn_lstm']:
                    ensemble.add_base_model(name, model)
                elif name in ['rf', 'xgb', 'svm']:
                    ensemble.add_base_model(name, model)
            models['ensemble'] = ensemble
        
        models['engineer'] = engineer
        models['builder'] = builder
        
        return models
    except Exception as e:
        st.error(f"Error loading models: {str(e)}")
        return None


def predict_url(url: str, models: dict):
    """Predict threat level for a URL"""
    engineer = models['engineer']
    
    # Extract features
    features_df = engineer.extract_handcrafted_features(pd.Series([url]))
    features_scaled = engineer.transform_features(features_df)
    
    # Create character sequence
    sequence = engineer.create_char_sequences(pd.Series([url]))
    
    # Get predictions from all models
    predictions = {}
    
    # ML models
    if 'rf' in models:
        predictions['Random Forest'] = models['rf'].predict_proba(features_scaled)[0, 1]
    if 'xgb' in models:
        predictions['XGBoost'] = models['xgb'].predict_proba(features_scaled)[0, 1]
    if 'svm' in models:
        predictions['SVM'] = models['svm'].predict_proba(features_scaled)[0, 1]
    
    # DL models
    if 'cnn' in models:
        predictions['CNN'] = models['cnn'].predict(sequence, verbose=0)[0, 0]
    if 'lstm' in models:
        predictions['LSTM'] = models['lstm'].predict(sequence, verbose=0)[0, 0]
    if 'cnn_lstm' in models:
        predictions['CNN-LSTM'] = models['cnn_lstm'].predict(sequence, verbose=0)[0, 0]
    
    # Ensemble prediction
    if 'ensemble' in models:
        ensemble = models['ensemble']
        predictions['Ensemble'] = ensemble.predict_proba(sequence, features_scaled)[0]
    
    return predictions, features_scaled, sequence


def main():
    """Main Streamlit application"""
    
    # Header
    st.markdown('<div class="main-header">🛡️ URL Threat Detection System</div>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Load models
    with st.spinner("Loading models..."):
        models = load_models()
    
    if models is None or len(models) == 1:  # Only engineer loaded
        st.error("⚠️ Models not found! Please train models first by running: `python train_models.py`")
        st.info("Make sure you have:")
        st.write("1. A dataset at `data/url_dataset.csv` with 'url' and 'label' columns")
        st.write("2. Run `python train_models.py` to train all models")
        return
    
    st.session_state.models = models
    st.session_state.models_loaded = True
    
    # Sidebar
    with st.sidebar:
        st.header("🔧 Settings")
        
        # Get available models (excluding helper objects)
        available_models = [k for k in models.keys() if k not in ['engineer', 'builder']]
        
        # Format model names for display
        model_display_names = {
            'cnn': 'CNN',
            'lstm': 'LSTM',
            'cnn_lstm': 'CNN-LSTM',
            'rf': 'Random Forest',
            'xgb': 'XGBoost',
            'svm': 'SVM',
            'ensemble': 'Ensemble'
        }
        
        selected_model = st.selectbox(
            "Primary Model",
            available_models,
            format_func=lambda x: model_display_names.get(x, x.upper()),
            index=len(available_models) - 1 if 'ensemble' in models else 0
        )
        
        show_explanations = st.checkbox("Show Explanations", value=True)
        show_all_predictions = st.checkbox("Show All Model Predictions", value=True)
        
        st.markdown("---")
        st.markdown("### 📊 About")
        st.info("""
        This system uses multiple ML and DL models to detect malicious URLs.
        
        **Features:**
        - Real-time URL analysis
        - Explainable AI (SHAP & LIME)
        - Ensemble predictions
        - Confidence scores
        """)
    
    # Main content
    st.header("🔍 URL Analysis")
    
    # URL input
    url_input = st.text_input(
        "Enter URL to analyze",
        placeholder="https://example.com/path",
        help="Enter a URL to check for threats"
    )
    
    if url_input:
        try:
            # Predict
            with st.spinner("Analyzing URL..."):
                predictions, features, sequence = predict_url(url_input, models)
            
            # Map model keys to prediction keys
            model_to_prediction = {
                'cnn': 'CNN',
                'lstm': 'LSTM',
                'cnn_lstm': 'CNN-LSTM',
                'rf': 'Random Forest',
                'xgb': 'XGBoost',
                'svm': 'SVM',
                'ensemble': 'Ensemble'
            }
            
            # Get the prediction key for the selected model
            prediction_key = model_to_prediction.get(selected_model, selected_model)
            
            # Get primary prediction
            if prediction_key in predictions:
                primary_prob = predictions[prediction_key]
                is_threat = primary_prob > 0.5
                confidence = primary_prob if is_threat else (1 - primary_prob)
                
                # Display result
                st.markdown("### 📊 Prediction Result")
                
                if is_threat:
                    st.markdown(
                        f"""
                        <div class="prediction-box threat">
                            <h2>⚠️ MALICIOUS URL</h2>
                            <p><strong>Confidence:</strong> {confidence:.2%}</p>
                            <p><strong>Threat Probability:</strong> {primary_prob:.2%}</p>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )
                else:
                    st.markdown(
                        f"""
                        <div class="prediction-box safe">
                            <h2>✅ SAFE URL</h2>
                            <p><strong>Confidence:</strong> {confidence:.2%}</p>
                            <p><strong>Threat Probability:</strong> {primary_prob:.2%}</p>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )
                
                # Progress bar
                st.progress(primary_prob)
                
                # All model predictions
                if show_all_predictions:
                    st.markdown("### 📈 All Model Predictions")
                    pred_df = pd.DataFrame([
                        {'Model': k, 'Threat Probability': v, 'Prediction': 'Malicious' if v > 0.5 else 'Safe'}
                        for k, v in predictions.items()
                    ])
                    st.dataframe(pred_df, use_container_width=True)
                    
                    # Bar chart
                    st.bar_chart(pred_df.set_index('Model')['Threat Probability'])
                
                # Explanations
                if show_explanations:
                    st.markdown("### 🔍 Explainable AI")
                    
                    explainer = Explainer()
                    
                    tab1, tab2 = st.tabs(["SHAP Explanation", "LIME Explanation"])
                    
                    with tab1:
                        st.markdown("#### SHAP Feature Importance")
                        
                        # Select ML model for SHAP
                        shap_model_name = st.selectbox(
                            "Model for SHAP",
                            ['rf', 'xgb', 'svm'],
                            format_func=lambda x: {'rf': 'Random Forest', 'xgb': 'XGBoost', 'svm': 'SVM'}[x]
                        )
                        
                        if shap_model_name in models:
                            try:
                                shap_exp = explainer.explain_with_shap(
                                    models[shap_model_name],
                                    features,
                                    feature_names=HANDCRAFTED_FEATURES
                                )
                                
                                importance_df = explainer.get_feature_importance_shap(shap_exp)
                                
                                st.dataframe(importance_df, use_container_width=True)
                                st.bar_chart(importance_df.set_index('feature')['importance'])
                                
                            except Exception as e:
                                st.warning(f"SHAP explanation unavailable: {str(e)}")
                                st.info("Install SHAP: `pip install shap`")
                    
                    with tab2:
                        st.markdown("#### LIME Explanation")
                        
                        # Select DL model for LIME
                        lime_model_name = st.selectbox(
                            "Model for LIME",
                            ['cnn', 'lstm', 'cnn_lstm'],
                            format_func=lambda x: x.upper()
                        )
                        
                        if lime_model_name in models:
                            try:
                                lime_exp = explainer.explain_with_lime(
                                    models[lime_model_name],
                                    url_input,
                                    sequence
                                )
                                
                                st.text(lime_exp.get('lime_formatted', 'Explanation not available'))
                                
                            except Exception as e:
                                st.warning(f"LIME explanation unavailable: {str(e)}")
                                st.info("Install LIME: `pip install lime`")
                
                # Feature details
                with st.expander("📋 Feature Details"):
                    feature_dict = dict(zip(HANDCRAFTED_FEATURES, features[0]))
                    feature_df = pd.DataFrame([
                        {'Feature': k, 'Value': v} for k, v in feature_dict.items()
                    ])
                    st.dataframe(feature_df, use_container_width=True)
            
            else:
                st.warning(f"Selected model '{selected_model}' not available")
        
        except Exception as e:
            st.error(f"Error analyzing URL: {str(e)}")
            st.exception(e)
    
    else:
        st.info("👆 Enter a URL above to begin analysis")
        
        # Example section
        with st.expander("💡 Example URLs"):
            st.code("""
            # Safe URLs
            https://www.google.com
            https://github.com/microsoft
            https://stackoverflow.com/questions
            
            # Suspicious URLs (examples - be cautious!)
            http://192.168.1.1/admin
            https://bit.ly/suspicious-link
            http://malware.example.com/download
            """)


if __name__ == "__main__":
    main()

