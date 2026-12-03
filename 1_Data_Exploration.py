import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
from app_core import load_data, partitions, FEATURES, TARGET
st.set_page_config(page_title='Data Exploration',layout='wide')
st.title('Data exploration')
@st.cache_data
def data():
    return partitions(load_data())[0]
df=data()
st.caption('Development partition only, before deduplication; held-out studies excluded.')
a,b,c=st.columns(3); a.metric('Rows',len(df)); b.metric('Studies',df.DOI.nunique()); c.metric('Missing cells',int(df.isna().sum().sum()))
study=st.multiselect('Filter source studies (DOI)', sorted(df.DOI.unique()))
if study: df=df[df.DOI.isin(study)]
min_age = float(df['Age (day)'].min())
max_age = float(df['Age (day)'].max())

if min_age < max_age:
    age = st.slider(
        'Curing age range (days)',
        min_value=min_age,
        max_value=max_age,
        value=(min_age, max_age)
    )
    df = df[df['Age (day)'].between(*age)]
st.caption(f'{len(df):,} matching observations')
if df.empty:
    st.info('No observations match the filters. Adjust your selection.')
    st.stop()
st.dataframe(df.describe().T.round(3),use_container_width=True)
feature=st.selectbox('Explore variable',FEATURES+[TARGET],index=len(FEATURES))
fig,ax=plt.subplots(figsize=(8,3)); ax.hist(df[feature].dropna(),bins=35,edgecolor='white'); ax.set_xlabel(feature); ax.set_ylabel('Frequency'); st.pyplot(fig); plt.close(fig)
x=st.selectbox('Compare with strength',FEATURES,index=10)
fig,ax=plt.subplots(figsize=(8,3)); ax.scatter(df[x],df[TARGET],alpha=.25,s=9); ax.set(xlabel=x,ylabel=TARGET); st.pyplot(fig); plt.close(fig)
if st.checkbox('Show correlation matrix'):
    fig,ax=plt.subplots(figsize=(11,9)); sns.heatmap(df[FEATURES+[TARGET]].corr(),cmap='vlag',center=0,ax=ax); fig.tight_layout(); st.pyplot(fig); plt.close(fig)
with st.expander('Development data preview'):
    st.dataframe(df.head(100))
