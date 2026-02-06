# Small NLP Demo

This is a tiny offline NLP program with four tasks:
- Fake news detection (heuristic cues)
- Movie review sentiment
- Sarcasm detection
- Tweet/text summarizer

## Setup
Python 3.9+ recommended. No external dependencies.

## Usage
From the project root:

```bash
python3 main.py fake-news "Breaking!!! You won't believe this secret miracle"
python3 main.py movie-sentiment "The movie was fantastic, a brilliant cast and great pacing."
python3 main.py sarcasm "Oh sure, that totally worked... great job!"
python3 main.py summarize "Tweets are short. Summarizers should be fast. This one is simple and offline."
python3 main.py chatbot
python3 fake_news_simple.py
python3 movie_sentiment_simple.py
python3 sarcasm_simple.py
python3 text_summarizer_simple.py
```

## Notes
- These are lightweight heuristics for learning/demo use, not production models.
- You can extend the word lists inside `nlp_tools.py`.
