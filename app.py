import streamlit as st
from app_core import metadata
st.set_page_config(page_title='Concrete Strength Lab',page_icon='🧱',layout='wide')
st.title('Concrete Strength Lab')
st.markdown('### Predicting compressive strength of blended cement concrete')
st.write('Explore experimental concrete mixtures and estimate compressive strength (MPa) using supervised regression. The project uses published experimental records and study-grouped validation.')
a,b,c=st.columns(3)
a.metric('Raw observations','8,979'); b.metric('Source DOIs','260'); c.metric('Raw predictors','15')
st.subheader('Selected model: HistGradientBoosting')
a,b,c=st.columns(3); a.metric('Test RMSE','13.40 MPa'); b.metric('Test MAE','9.87 MPa'); c.metric('Test R²','0.7196')
st.write('The model was selected by five-fold grouped cross-validation before evaluating the held-out studies. Use the sidebar to explore the data, preprocessing, evaluation and prediction.')
st.warning('Research demonstration only. Predictions are not a substitute for laboratory tests or structural engineering approval.')
