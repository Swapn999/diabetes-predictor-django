import os
import pickle
import numpy as np

BASE_DIR = os.path.dirname(__file__)
MODEL_PATH = os.path.join(BASE_DIR, 'diabetes_model.pkl')
SCALER_PATH = os.path.join(BASE_DIR, 'scaler.pkl')

def load_model():
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(f"Model file not found at {MODEL_PATH}. Place diabetes_model.pkl there.")
    with open(MODEL_PATH, 'rb') as f:
        model = pickle.load(f)

    scaler = None
    if os.path.exists(SCALER_PATH):
        with open(SCALER_PATH, 'rb') as f:
            scaler = pickle.load(f)

    return model, scaler

def preprocess_input(cleaned_data, scaler=None):
    # Ensure feature order matches training
    order = [
        'pregnancies',
        'glucose',
        'blood_pressure',
        'skin_thickness',
        'insulin',
        'bmi',
        'dpf',
        'age'
    ]
    arr = np.array([[float(cleaned_data[name]) for name in order]])
    if scaler is not None:
        arr = scaler.transform(arr)
    return arr
