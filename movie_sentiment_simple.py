positive_words = ["good", "excellent", "amazing", "nice", "awesome"]
negative_words = ["bad", "worst", "boring", "poor", "awful"]


def sentiment_analysis(review):
    review = review.lower().split()
    pos = neg = 0

    for word in review:
        if word in positive_words:
            pos += 1
        elif word in negative_words:
            neg += 1

    if pos > neg:
        return "Positive Review"
    if neg > pos:
        return "Negative Review"
    return "Neutral Review"


def main():
    review = input("Enter movie review: ")
    print(sentiment_analysis(review))


if __name__ == "__main__":
    main()
