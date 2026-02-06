import argparse
import json
from chatbot import run_chatbot
from nlp_tools import (
    detect_fake_news,
    detect_sarcasm,
    movie_sentiment,
    summarize_text,
)


def _print_json(payload):
    print(json.dumps(payload, indent=2, ensure_ascii=False))


def build_parser():
    parser = argparse.ArgumentParser(
        description="Small NLP demo: fake news, movie sentiment, sarcasm, tweet summary."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    fake_parser = subparsers.add_parser("fake-news", help="Detect fake news likelihood.")
    fake_parser.add_argument("text", help="News text to analyze.")

    movie_parser = subparsers.add_parser(
        "movie-sentiment", help="Detect sentiment for a movie review."
    )
    movie_parser.add_argument("text", help="Movie review text.")

    sarcasm_parser = subparsers.add_parser(
        "sarcasm", help="Detect sarcasm likelihood."
    )
    sarcasm_parser.add_argument("text", help="Text to analyze.")

    summary_parser = subparsers.add_parser(
        "summarize", help="Summarize tweet or short text."
    )
    summary_parser.add_argument("text", help="Text to summarize.")
    summary_parser.add_argument(
        "--sentences", "-s", type=int, default=2, help="Number of sentences in summary."
    )

    subparsers.add_parser("chatbot", help="Start the simple interactive chatbot.")

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "fake-news":
        result = detect_fake_news(args.text)
    elif args.command == "movie-sentiment":
        result = movie_sentiment(args.text)
    elif args.command == "sarcasm":
        result = detect_sarcasm(args.text)
    elif args.command == "summarize":
        result = summarize_text(args.text, max_sentences=args.sentences)
    elif args.command == "chatbot":
        run_chatbot()
        return
    else:
        raise ValueError(f"Unknown command: {args.command}")

    _print_json(result)


if __name__ == "__main__":
    main()
