# Activity 11 Deployment

This repo contains the two pieces needed for the assignment:

- `housing-predict.py`: FastAPI backend for house price estimation
- `housing-streamlit-cloud.py`: Streamlit frontend for Streamlit Community Cloud

## Local setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements-vm.txt
```

3. Create the model files:

```bash
python housing-build-model.py
```

4. Start the FastAPI server:

```bash
uvicorn housing-predict:app --host=0.0.0.0 --port=8080
```

5. In a second terminal, start Streamlit locally:

```bash
mkdir -p .streamlit
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
pip install -r requirements.txt
streamlit run housing-streamlit-cloud.py
```

The sample secrets file points to `127.0.0.1`, which is useful for local testing.

## VM deployment

1. Clone this repo to your VM.
2. Create and activate a virtual environment.
3. Run `pip install -r requirements-vm.txt`.
4. Run `python housing-build-model.py`.
5. Start the backend with:

```bash
uvicorn housing-predict:app --host=0.0.0.0 --port=8080
```

Make sure port `8080` is allowed by your VM firewall/security settings.

## Streamlit Community Cloud deployment

1. Push this repo to your GitHub account.
2. In Streamlit Community Cloud, create a new app from your fork/repo.
3. Use `housing-streamlit-cloud.py` as the main file.
4. In Advanced settings, set the secret:

```toml
VM_IP = "YOUR_PUBLIC_VM_IP"
```

5. Change the app URL so it includes your name, as required by the assignment.

## What to submit

Submit a screenshot that shows:

- the deployed Streamlit app URL with your name in it
- an estimated price visible on the page
