# Fixing "ModuleNotFoundError: No module named 'joblib'" on Streamlit Cloud

The app code is fine. The error means Streamlit Cloud did not install `requirements.txt`,
so only Streamlit itself was available and the first other import (`joblib` in `app_core.py`) failed.

## What changed in this folder
- `requirements.txt`: Streamlit pinned to the tested version (1.68.0), and `threadpoolctl` added
  because `app_core.py` imports it directly. No code was changed.

## Steps
1. **Replace the files in the GitHub repository** with this folder's contents. `app.py`,
   `requirements.txt`, `app_core.py`, `concrete_features.py` and the `pages/`, `models/`, `data/`
   and `outputs/` folders must all be at the **top level** of the repository.
   Upload folders with GitHub Desktop or git, not by dragging them into the website.
2. **Check that `requirements.txt` has exactly that name**, not `Requirements.txt` or `requirements.txt.txt`.
3. **Remove any other dependency file** from the repository (`uv.lock`, `Pipfile`, `environment.yml`,
   `pyproject.toml`). Streamlit Cloud uses only one dependency file, and these can take priority over `requirements.txt`.
4. **Redeploy with Python 3.13.** In Streamlit Cloud, delete the app, click "Create app", choose the
   repository, branch and main file `app.py`, open **Advanced settings** and select **Python 3.13**.
   The models were trained with Python 3.13.5, and the Python version cannot be changed on an existing app.
5. Wait for the first install to finish. If it still fails, open **Manage app → logs**: the first red line
   after "Installing requirements" shows the cause.

## Tested
With this `requirements.txt` on Python 3.13, every package installs, and `app.py` plus all four pages
run without errors.
