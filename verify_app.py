import hashlib
import numpy as np
import pandas as pd
from sklearn.metrics import mean_squared_error,mean_absolute_error,r2_score
from app_core import *
from pathlib import Path
import py_compile
for path in [ROOT/'app.py', ROOT/'app_core.py', * (ROOT/'pages').glob('*.py')]: py_compile.compile(str(path),doraise=True)
df=load_data(); assert len(df)==8979
assert hashlib.md5((ROOT/'data/raw/blended_cement_concrete_database.csv').read_bytes()).hexdigest()=='62de44f8a0f6612d32bb54a676b41c28'
dev,test=partitions(df); assert (len(dev),len(dev.drop_duplicates()),len(test))==(7123,7063,1856)
y=test[TARGET]; saved=pd.read_csv(ROOT/'outputs/test_metrics.csv').set_index('model'); results=pd.DataFrame({'actual':y.to_numpy()})
for name in MODELS:
    m=load_model(name); p=predict(m,test); assert np.isfinite(p).all(); results[name]=p
    metrics=[mean_squared_error(y,p)**.5,mean_absolute_error(y,p),r2_score(y,p)]
    np.testing.assert_allclose(metrics,saved.loc[name,['test_RMSE_MPa','test_MAE_MPa','test_R2']].astype(float),rtol=1e-10)
    sample=dev[FEATURES].dropna().iloc[[0]]; assert np.isfinite(predict(m,sample)).all()
    print(name,metrics,'PASS')
results.to_csv(ROOT/'outputs/app_test_predictions.csv',index=False)
print('All core checks and syntax checks passed; Streamlit runtime requires separate testing.')
