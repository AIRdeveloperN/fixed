import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from app_core import ROOT, MODELS, TARGET
st.set_page_config(page_title='Model Evaluation',layout='wide')
st.title('Model training and evaluation')
cv=pd.read_csv(ROOT/'models/cv_comparison.csv'); test=pd.read_csv(ROOT/'outputs/test_metrics.csv'); pred=pd.read_csv(ROOT/'outputs/app_test_predictions.csv')
st.write('Three pipelines were tuned with five-fold group-aware cross-validation. Lowest mean CV RMSE determined model selection before the holdout was opened.')
st.dataframe(cv[['model','CV_RMSE','CV_RMSE_SD','CV_MAE','CV_R2','best_params']].round(4),hide_index=True)
st.caption('Saved training results; no retraining is performed by the app.')
st.dataframe(test[['model','test_RMSE_MPa','test_MAE_MPa','test_R2']].round(4),hide_index=True)
metric=st.selectbox('Compare test metric',['test_RMSE_MPa','test_MAE_MPa','test_R2']); st.bar_chart(test.set_index('model')[metric])
name=st.selectbox('Inspect model',list(MODELS),index=2)
p=pred[name]; y=pred['actual']; r=y-p
fig,ax=plt.subplots(figsize=(6,4)); ax.scatter(y,p,alpha=.35,s=12); low=min(y.min(),p.min()); high=max(y.max(),p.max()); ax.plot([low,high],[low,high],'--',color='black'); ax.set(xlabel='Actual (MPa)',ylabel='Predicted (MPa)'); st.pyplot(fig); plt.close(fig)
fig,ax=plt.subplots(figsize=(6,3)); ax.scatter(p,r,alpha=.35,s=12); ax.axhline(0,color='black',linestyle='--'); ax.set(xlabel='Predicted (MPa)',ylabel='Actual − predicted (MPa)'); st.pyplot(fig); plt.close(fig)
st.write('RMSE penalises large errors; MAE gives average absolute error in MPa; R² compares performance with a mean-only reference. Negative R² indicates worse performance than that reference.')

st.subheader('Limitations')
st.write('Held-out studies may differ in materials and laboratory protocols. Unmeasured factors and incomplete inputs can affect accuracy. RMSE is a population-level error measure, not an individual prediction interval. Predictions require independent laboratory validation before engineering use.')
