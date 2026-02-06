positive_words = ["great", "awesome", "nice", "amazing"]
negative_context = ["not", "yeah right", "as if"]


def sarcasm_detection(tweet):
    tweet = tweet.lower()

    for p in positive_words:
        for n in negative_context:
            if p in tweet and n in tweet:
                return "Sarcastic Tweet"

    return "Not Sarcastic"


def main():
    tweet = input("Enter tweet: ")
    print(sarcasm_detection(tweet))


if __name__ == "__main__":
    main()
