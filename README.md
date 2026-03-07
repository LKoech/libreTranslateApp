# LibreTranslate App

A simple English ↔ Japanese translation app built with Streamlit and LibreTranslate.

## Requirements

- Python
- Docker Desktop
- [libretranslatepy](https://github.com/argosopentech/LibreTranslate-py)
- Streamlit

## Setup

### 1. Install dependencies

```bash
pip install libretranslatepy streamlit
```

### 2. Start LibreTranslate via Docker

```bash
docker run -ti --rm -p 5001:5000 libretranslate/libretranslate
```

Wait until you see `Listening` in the terminal before proceeding.

### 3. Run the app

```bash
streamlit run app.py
```

Open your browser to `http://localhost:8501`.

## Usage

- Type text in the left box
- Click **Translate**
- The translation appears in the right box
- Click **⇄** to swap between English → Japanese and Japanese → English

## Testing

Install pytest:

```bash
pip install pytest
```

Run all tests:

```bash
pytest test_app.py -v
```

### What's tested

**Unit Tests**
- Translation returns a non-empty string
- Known English word translates to expected Japanese
- Language swap logic flips direction correctly
- Empty input does not call the API

**Integration Tests**
- App connects to the local LibreTranslate instance on `localhost:5001`
- Known words translate correctly in both directions (en→ja and ja→en)
- Auto-skipped if Docker is not running

**UI Tests**
- Default direction is English → Japanese
- Language labels update correctly after swap
- Empty input shows a warning
- Translate button updates the output with the correct translation

## Notes

- The first Docker startup is slow as it downloads the language models
- The app uses a local LibreTranslate instance — no API key or internet connection required after the Docker image is pulled
