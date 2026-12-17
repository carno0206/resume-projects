# Movie Review Sentiment Analyzer
TF-IDF (unigrams and bigrams) and logistic regression, with optional IMDb benchmark training, custom CSV training, held-out evaluation (precision, recall, F1 and accuracy), and a low-score warning.

```bash
pip install -r requirements.txt
python app.py
python -m unittest
# Optional: download/train on IMDb (25,000 train and 25,000 test reviews)
pip install datasets
python app.py --imdb
# Or supply your own labeled CSV:
python app.py --csv reviews.csv
```

CSV columns: review,sentiment (positive or negative). Use independent, deduplicated reviews. The CSV option uses a stratified 80/20 split. IMDb uses its predefined test split. Default demo mode still uses 32 examples and does not report benchmark accuracy. No benchmark result is claimed until you run it. The score is not calibrated confidence; sarcasm, mixed opinions and domain shifts remain challenging. IMDb download requires internet and sufficient memory. The threshold is illustrative, not validated.
