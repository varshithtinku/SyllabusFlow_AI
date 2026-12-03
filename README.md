# SyllabusFlow

A video-first, AI-first learning platform. Upload a syllabus and get an ordered learning path, ranked
video lessons, AI-generated notes, quizzes, flashcards, an AI tutor and real progress analytics.

## Run it

```bash
pip install -r requirements.txt
cp .env.example .env        # then add your keys (Windows: copy .env.example .env)
python -m streamlit run app.py
```

Tests: `pip install -r requirements-dev.txt && python -m pytest tests -q`

## Configuration

| Setting | Where | Purpose |
|---|---|---|
| `GEMINI_API_KEY` | `.env` or Streamlit secrets | roadmap, notes, tutor, scanned-PDF reading |
| `YOUTUBE_API_KEY` | `.env` or Streamlit secrets | video discovery (YouTube Data API v3, ~100 quota units per topic lookup) |
| `ENABLE_LOCAL_SESSION=1` | `.env` (local only) | stay signed in on your own computer |
| `APP_BASE_URL` | secrets | used for the optional sign-in link |

`.streamlit/config.toml` sets the dark theme; keep it next to `app.py`.

**Deploying (Streamlit Community Cloud):** add the keys under *Secrets*, leave `ENABLE_LOCAL_SESSION`
unset, and note that the SQLite file lives on the app's disk, which Community Cloud resets on redeploys.
For real multi-user hosting use a persistent disk or move `db.py` to a hosted database.

## Structure

```
app.py                 entrypoint: theme, sign-in gate, page router
config.py  state.py    constants/secrets · session state, plan persistence, navigation
db.py  auth.py         SQLite (users, plans, events, tutor history) · PIN hashing
study.py               study-material generation + validation
services/              ai (Gemini adapter, roadmap, OCR, tutor) · pdf · youtube · progress · calendar
ui/                    components (cards, hero, quiz, flashcards...) · navigation · auth_page · tutor
ui/pages/              home · learning · videos · practice · tutor · progress · syllabus · settings · lesson · search
style.css              one tokenised design system
tests/                 unit tests + end-to-end app flows
```

## How the data works

Progress is computed only from stored activity (`events` table): lesson opens, video watched, notes
opened, quiz attempts, flashcard ratings, topic completion. Mastery = latest quiz result, blended 80/20
with flashcard self-ratings. Nothing is shown unless the underlying activity exists. Times are UTC.

## Security notes

PINs are PBKDF2-hashed with a per-user salt; 5 wrong attempts lock an account for 10 minutes. Syllabus
text is treated as untrusted (delimited, length-capped, model output validated before it is stored);
all model/YouTube text is HTML-escaped before display; all SQL is parameterised. Never commit `.env`
or the `.db` file, and rotate any key that has been shared outside your machine.
