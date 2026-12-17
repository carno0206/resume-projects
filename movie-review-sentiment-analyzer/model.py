import csv
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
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

def make_model():
    return make_pipeline(TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True,
                                         max_features=100000),
                         LogisticRegression(random_state=42, max_iter=1000))

def load_reviews(path):
    with open(path, encoding="utf-8-sig", newline="") as source:
        rows = list(csv.DictReader(source))
    reviews, labels = [], []
    for row in rows:
        text = row.get("review", "").strip()
        label = row.get("sentiment", "").strip().lower()
        if not text or label not in {"positive", "negative"}:
            raise ValueError("CSV requires nonempty review and positive/negative sentiment.")
        reviews.append(text)
        labels.append(label)
    if min(labels.count("positive"), labels.count("negative")) < 5:
        raise ValueError("Provide at least five reviews of each class.")
    return reviews, labels

def train_model(dataset=None, imdb=False):
    if imdb:
        from datasets import load_dataset
        data = load_dataset("stanfordnlp/imdb")
        train, test = data["train"], data["test"]
        # IMDB labels: 0=negative, 1=positive. Keep string labels for the interface.
        labels = ["positive" if y == 1 else "negative" for y in train["label"]]
        model = make_model().fit(train["text"], labels)
        expected = ["positive" if y == 1 else "negative" for y in test["label"]]
        print(classification_report(expected, model.predict(test["text"]), zero_division=0))
        return model
    if dataset:
        reviews, labels = load_reviews(dataset)
        x_train, x_test, y_train, y_test = train_test_split(
            reviews, labels, test_size=0.2, random_state=42, stratify=labels)
        model = make_model().fit(x_train, y_train)
        print(classification_report(y_test, model.predict(x_test), zero_division=0))
        return model
    return make_model().fit(POSITIVE + NEGATIVE,
                            ["positive"] * len(POSITIVE) + ["negative"] * len(NEGATIVE))

def predict(model, review):
    if not review.strip():
        raise ValueError("Enter a non-empty review.")
    label = model.predict([review])[0]
    return str(label), float(max(model.predict_proba([review])[0]))
