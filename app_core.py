from pathlib import Path
import json
import joblib
import pandas as pd
import numpy as np
from sklearn.model_selection import GroupShuffleSplit
from concrete_features import FEATURES, BINDER, engineer_features
from threadpoolctl import threadpool_limits
ROOT = Path(__file__).resolve().parent
TARGET = 'Compressive Strength (MPa)'
MODELS = {'Ridge':'ridge.joblib','Random Forest':'random_forest.joblib','HistGradientBoosting':'histgradientboosting.joblib'}
def load_data():
    return pd.read_csv(ROOT/'data/raw/blended_cement_concrete_database.csv')
def partitions(df):
    groups = df.DOI.str.strip().str.lower()
    tr, te = next(GroupShuffleSplit(n_splits=1,test_size=.2,random_state=42).split(df[FEATURES],df[TARGET],groups))
    assert not set(groups.iloc[tr]) & set(groups.iloc[te])
    dev = df.iloc[tr].copy(); dev['DOI'] = groups.iloc[tr].to_numpy()
    return dev, df.iloc[te].copy()
def load_model(name):
    return joblib.load(ROOT/'models'/MODELS[name])
def predict(model, frame):
    with threadpool_limits(limits=1):
        return model.predict(frame[FEATURES])
def metadata():
    return json.loads((ROOT/'models/metadata.json').read_text())
