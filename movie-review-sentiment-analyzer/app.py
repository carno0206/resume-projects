import argparse
from model import train_model, predict

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--csv", help="CSV containing review,sentiment columns")
    group.add_argument("--imdb", action="store_true", help="Train on IMDb benchmark")
    args = parser.parse_args()
    if not args.csv and not args.imdb:
        print("Demo mode: only 32 training examples. Use --imdb for benchmark training.")
    model = train_model(args.csv, args.imdb)
    print("Movie Review Sentiment Analyzer (type /quit to exit)")
    while True:
        try:
            review = input("Review: ").strip()
            if review == "/quit":
                break
            label, score = predict(model, review)
            print(f"Prediction: {label} | Model score: {score:.1%}")
            if score < 0.65:
                print("Uncertain prediction: please review manually.")
        except ValueError as exc:
            print(exc)
        except (EOFError, KeyboardInterrupt):
            break
