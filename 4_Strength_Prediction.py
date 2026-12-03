import streamlit as st
import pandas as pd
import numpy as np
from app_core import load_data, partitions, FEATURES, BINDER, MODELS, load_model, predict
st.set_page_config(page_title='Strength Prediction',layout='wide')
st.title('Concrete strength prediction')
@st.cache_data
def development(): return partitions(load_data())[0].drop_duplicates()
@st.cache_resource
def fitted(name): return load_model(name)
dev=development(); name=st.selectbox('Prediction model',list(MODELS),index=2)
st.write('Enter mix proportions and curing conditions. Defaults are from one complete development observation. The saved pipeline performs feature engineering and preprocessing automatically.')
example=dev[FEATURES].dropna().iloc[0]
with st.form('mix'):
    columns=st.columns(3); values={}
    for i,f in enumerate(FEATURES):
        with columns[i%3]:
            values[f]=st.number_input(f,min_value=None if f == 'Curing Temperature (°C)' else 0.0,value=float(example[f]),format='%.4f',help=f'Development range: {dev[f].min():.3g} to {dev[f].max():.3g}')
    submitted=st.form_submit_button('Predict strength')
if submitted:
    if sum(values[f] for f in BINDER)<=0 or any(values[f]<=0 for f in ['Age (day)','Aspect Ratio','Specimen Volume (mm3)']) or values['Curing Humidity (%)']>100:
        st.error('Use positive binder, age, aspect ratio and specimen volume; humidity must be 0–100%.')
    else:
        outside=[f for f in FEATURES if not dev[f].min()<=values[f]<=dev[f].max()]
        if outside: st.warning('Outside observed development range: '+', '.join(outside))
        try:
            result=float(predict(fitted(name),pd.DataFrame([values]))[0])
            if not np.isfinite(result): raise ValueError('Non-finite prediction')
        except (ValueError, OverflowError) as exc:
            st.error(f'Prediction could not be calculated: {exc}')
            st.stop()
        st.metric('Estimated compressive strength',f'{result:.2f} MPa')
        if result<0: st.warning('Negative estimate is physically implausible; do not use it.')
        st.download_button('Download estimate',pd.DataFrame([{**values,'Model':name,'Predicted MPa':result}]).to_csv(index=False),'prediction.csv','text/csv')
st.warning('Research estimate only; not a validated mix design or safety certification. Test RMSE is not an individual prediction interval.')
