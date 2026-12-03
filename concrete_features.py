import pandas as pd
FEATURES = ['Cement (kg/m3)', 'Blast Furnace Slag (kg/m3)', 'Fly Ash (kg/m3)', 'Silica Fume (kg/m3)', 'Calcined Clay (kg/m3)', 'Limestone (kg/m3)', 'Water (kg/m3)', 'Superplasticizer (kg/m3)', 'Coarse Aggregate (kg/m3)', 'Fine Aggregate (kg/m3)', 'Age (day)', 'Curing Temperature (°C)', 'Curing Humidity (%)', 'Aspect Ratio', 'Specimen Volume (mm3)']
BINDER = ['Cement (kg/m3)', 'Blast Furnace Slag (kg/m3)', 'Fly Ash (kg/m3)', 'Silica Fume (kg/m3)', 'Calcined Clay (kg/m3)', 'Limestone (kg/m3)']
ENGINEERED = ['Water_to_binder', 'Noncement_binder_fraction']
ALL_FEATURES = FEATURES + ENGINEERED

def engineer_features(X):
    X = X[FEATURES].copy()
    binder = X[BINDER].sum(axis=1, min_count=len(BINDER))
    denominator = binder.where(binder > 0)
    X[ENGINEERED[0]] = X['Water (kg/m3)'] / denominator
    X[ENGINEERED[1]] = X[BINDER[1:]].sum(axis=1, min_count=len(BINDER)-1) / denominator
    return X

