# Concrete Strength Lab — Task 6

Python 3.13.5 recommended (matches training metadata). Run from repository root:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python verify_app.py
python -m streamlit run app.py
```

Use the sidebar to navigate all five pages. Test all three prediction models, invalid inputs, an out-of-range input, chart selectors and prediction CSV download. The app loads only trusted bundled joblib files. No refitting occurs.

## Cloud deployment
Push this folder to your GitHub repository (preserve real commit history). Check the source dataset redistribution licence before making it public. In Streamlit Community Cloud select the repository and branch, entry point `app.py`, and Python 3.13 if available. Deploy and verify all pages in the public URL. Add the actual URL to the report and README. Do not claim deployment before testing. No live URL has been created in Task 6.

## Verification
`verification.txt` records syntax checks, exact dataset hash and split sizes, all three saved models' held-out metrics and sample inference. Streamlit itself was unavailable in the build environment; installation failed because network access was unavailable. Browser/runtime testing remains required. Existing notebook, data, model files and requirements are preserved. Pin the Streamlit version after successful runtime testing and complete dependency locking in the next task.
