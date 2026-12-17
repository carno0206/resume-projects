from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Original illustrative examples; replace with a larger labeled dataset for real use.
POSITIVE = [
    "I loved this movie and the wonderful acting", "A brilliant film with an amazing story",
    "Excellent performances and beautiful cinematography", "A fantastic movie I enjoyed every minute",
    "The plot was engaging and the ending was satisfying", "Great acting and a memorable soundtrack",
    "An entertaining film with a heartwarming story", "A wonderful experience highly recommended",
    "The direction was excellent and the cast was great", "A delightful and funny movie worth watching",
    "Beautiful visuals and a compelling story", "A superb movie with fantastic characters",
    "I enjoyed the exciting plot and great performances", "The movie was touching and inspiring",
    "An outstanding film with brilliant acting", "The story was interesting and I loved the ending",
]
NEGATIVE = [
    "I hated this boring movie and terrible acting", "A dreadful film with an awful story",
    "Poor performances and bad cinematography", "A disappointing movie and a waste of time",
    "The plot was confusing and the ending was unsatisfying", "Bad acting and an annoying soundtrack",
    "A dull film with a predictable story", "A terrible experience not recommended",
    "The direction was poor and the cast was awful", "An unfunny movie not worth watching",
    "Ugly visuals and a boring story", "A horrible movie with annoying characters",
    "I disliked the slow plot and bad performances", "The movie was tedious and frustrating",
    "An awful film with terrible acting", "The story was weak and I hated the ending",
]

def train_model():
    return make_pipeline(TfidfVectorizer(ngram_range=(1, 2)), LogisticRegression(random_state=42)).fit(
        POSITIVE + NEGATIVE, ["positive"] * len(POSITIVE) + ["negative"] * len(NEGATIVE)
    )

def predict(model, review):
    if not review.strip():
        raise ValueError("Enter a non-empty review.")
    label = model.predict([review])[0]
    return str(label), float(max(model.predict_proba([review])[0]))
