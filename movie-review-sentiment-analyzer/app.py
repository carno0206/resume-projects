from model import train_model, predict

if __name__ == "__main__":
    model = train_model()
    print("Movie Review Sentiment Analyzer (type /quit to exit)")
    while True:
        try:
            review = input("Review: ").strip()
            if review == "/quit":
                break
            label, score = predict(model, review)
            print(f"Prediction: {label} | Model score: {score:.1%}")
        except ValueError as exc:
            print(exc)
        except (EOFError, KeyboardInterrupt):
            break
