# Movie Review Sentiment Analyzer
A binary text classifier using TF-IDF features and logistic regression. The model learns from 32 original example reviews. The score is a model probability, not a validated confidence measure.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
python -m unittest
```

Try `I loved the brilliant acting` or `The movie was boring and awful`. The dataset is intentionally small; sarcasm, negation and unseen phrases can be misclassified. Do not report benchmark accuracy from these smoke tests.
