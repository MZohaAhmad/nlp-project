def text_summarizer(text):
    sentences = text.split(".")
    word_freq = {}

    for sentence in sentences:
        for word in sentence.lower().split():
            if word.isalpha():
                word_freq[word] = word_freq.get(word, 0) + 1

    summary = []
    for sentence in sentences:
        score = 0
        for word in sentence.lower().split():
            score += word_freq.get(word, 0)
        if score > 5:
            summary.append(sentence)

    return ".".join(summary)


def main():
    text = input("Enter text: ")
    print("Summary:", text_summarizer(text))


if __name__ == "__main__":
    main()
