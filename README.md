# SyllabusFlow AI (Streamlit)

## Run locally

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Create `.env` (do **not** commit it):

```env
GEMINI_API_KEY=YOUR_KEY
YOUTUBE_API_KEY=YOUR_KEY
```

3. Start:

```bash
python -m streamlit run app.py
```

## Deploy on Streamlit Community Cloud

1. Push this project to a GitHub repo (make sure `.env` is **not** committed).
2. Go to Streamlit Community Cloud → **New app** → select your repo → set **Main file path** to `app.py`.
3. In **Advanced settings → Secrets**, add:

```toml
GEMINI_API_KEY = "YOUR_KEY"
YOUTUBE_API_KEY = "YOUR_KEY"
APP_BASE_URL = "https://YOUR-APP.streamlit.app"
ENABLE_LOCAL_SESSION = "0"
```

4. Deploy.

### Share link format

After deploy your app URL will look like:

`https://YOUR-APP.streamlit.app`

To share a prefilled login link:

`https://YOUR-APP.streamlit.app/?user=someone@gmail.com`

