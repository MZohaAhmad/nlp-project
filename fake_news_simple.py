fake_words = ["shocking", "breaking", "unbelievable", "click here", "secret"]


def fake_news_detector(text):
    text = text.lower()
    score = 0

    for word in fake_words:
        if word in text:
            score += 1

    if score >= 2:
        return "Fake News"
    return "Likely Real News"


def main():
    news = input("Enter news text: ")
    print(fake_news_detector(news))


if __name__ == "__main__":
    main()
