import streamlit as st
import pandas as pd
from app_core import load_data, partitions, FEATURES, TARGET, engineer_features, load_model
st.set_page_config(page_title='Preprocessing',layout='wide')
st.title('Preprocessing and leakage prevention')
@st.cache_data
def data(): return partitions(load_data())
dev,test=data(); clean=dev.drop_duplicates()
a,b,c=st.columns(3); a.metric('Development before cleaning',len(dev)); b.metric('Training after cleaning',len(clean)); c.metric('Held-out test',len(test))
st.write('Exact duplicate records are removed only from development data. Plausible extreme observations are retained. DOI is grouping metadata, not a predictor. The holdout uses random_state=42; five-fold CV also links studies sharing exact predictor patterns.')
st.dataframe(pd.DataFrame({'Before cleaning':dev[FEATURES].isna().sum(),'After cleaning':clean[FEATURES].isna().sum()}))
name=st.selectbox('Inspect fitted preprocessing',['Ridge','Random Forest','HistGradientBoosting'])
model=load_model(name)
st.write('Median imputation with missingness indicators; scaling is applied for Ridge only. All fitted preprocessing uses training data.')
st.code(str(model.named_steps['preprocess']))
st.markdown('**Engineered variables:** water-to-binder ratio and noncement binder fraction. Undefined ratios remain missing until imputation.')
st.dataframe(engineer_features(clean.head(10))[['Water_to_binder','Noncement_binder_fraction']])
st.caption('Inspection only: switching model does not refit or alter the verified experiment.')
